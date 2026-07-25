"""Transparent component calculations for diagnostic-urgency research.

These functions support model exploration only. They do not provide clinical
recommendations, thresholds, or patient-specific decisions.
"""

from __future__ import annotations

from dataclasses import dataclass
from math import isfinite
from typing import Iterable, Sequence


def _finite_nonnegative(value: float, name: str) -> float:
    number = float(value)
    if not isfinite(number) or number < 0:
        raise ValueError(f"{name} must be a finite, non-negative number.")
    return number


def _validated_pairs(
    probabilities: Iterable[float], severities: Iterable[float], label: str
) -> tuple[tuple[float, ...], tuple[float, ...]]:
    probability_values = tuple(
        _finite_nonnegative(value, f"{label} probability") for value in probabilities
    )
    severity_values = tuple(
        _finite_nonnegative(value, f"{label} severity") for value in severities
    )
    if not probability_values:
        raise ValueError(f"{label} probabilities must not be empty.")
    if len(probability_values) != len(severity_values):
        raise ValueError(f"{label} probabilities and severities must have equal length.")
    if sum(probability_values) > 1.0 + 1e-9:
        raise ValueError(f"{label} probabilities must sum to no more than 1.")
    return probability_values, severity_values


def expected_severity(
    probabilities: Iterable[float], severities: Iterable[float]
) -> float:
    """Return probability-weighted expected severity for a set of outcomes."""
    probability_values, severity_values = _validated_pairs(
        probabilities, severities, "outcome"
    )
    return sum(
        probability * severity
        for probability, severity in zip(probability_values, severity_values)
    )


def irreversibility_risk(probability: float, impact: float) -> float:
    """Return irreversibility probability multiplied by its impact."""
    return _finite_nonnegative(probability, "irreversibility probability") * _finite_nonnegative(
        impact, "irreversibility impact"
    )


def preventable_severity_benefit(
    untreated_probabilities: Iterable[float],
    treated_probabilities: Iterable[float],
    severities: Iterable[float],
) -> float:
    """Return the non-negative reduction in expected severity after treatment."""
    severity_values = tuple(severities)
    untreated = expected_severity(untreated_probabilities, severity_values)
    treated = expected_severity(treated_probabilities, severity_values)
    return max(0.0, untreated - treated)


def time_sensitivity(time_horizon: float) -> float:
    """Return inverse time sensitivity, 1 / (1 + time horizon)."""
    horizon = _finite_nonnegative(time_horizon, "time horizon")
    return 1.0 / (1.0 + horizon)


@dataclass(frozen=True)
class UrgencyComponents:
    """Raw components of an exploratory diagnostic-urgency model."""

    expected_severity: float
    irreversibility_risk: float
    preventable_severity_benefit: float
    time_sensitivity: float


def urgency_components(
    *,
    outcome_probabilities: Iterable[float],
    outcome_severities: Iterable[float],
    irreversibility_probability: float,
    irreversibility_impact: float,
    untreated_probabilities: Iterable[float],
    treated_probabilities: Iterable[float],
    treatment_outcome_severities: Iterable[float],
    time_horizon: float,
) -> UrgencyComponents:
    """Calculate the four raw components from explicitly supplied inputs."""
    return UrgencyComponents(
        expected_severity=expected_severity(outcome_probabilities, outcome_severities),
        irreversibility_risk=irreversibility_risk(
            irreversibility_probability, irreversibility_impact
        ),
        preventable_severity_benefit=preventable_severity_benefit(
            untreated_probabilities,
            treated_probabilities,
            treatment_outcome_severities,
        ),
        time_sensitivity=time_sensitivity(time_horizon),
    )


def aggregate_score(
    components: UrgencyComponents,
    reference_maxima: Sequence[float],
) -> float:
    """Return an equal-weight exploratory score after explicit normalization.

    ``reference_maxima`` supplies one positive reference maximum for each raw
    component. Researchers should document and justify those values for each
    study; this function does not infer them from patient data.
    """
    maxima = tuple(_finite_nonnegative(value, "reference maximum") for value in reference_maxima)
    if len(maxima) != 4 or any(value == 0 for value in maxima):
        raise ValueError("reference_maxima must contain four positive values.")
    raw = (
        components.expected_severity,
        components.irreversibility_risk,
        components.preventable_severity_benefit,
        components.time_sensitivity,
    )
    return sum(value / maximum for value, maximum in zip(raw, maxima)) / len(raw)
