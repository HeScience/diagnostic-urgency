"""Run a fictional diagnostic-urgency research example."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from diagnostic_urgency import aggregate_score, urgency_components


def main() -> None:
    components = urgency_components(
        outcome_probabilities=(0.50, 0.35, 0.15),
        outcome_severities=(1.0, 4.0, 9.0),
        irreversibility_probability=0.20,
        irreversibility_impact=7.0,
        untreated_probabilities=(0.45, 0.35, 0.20),
        treated_probabilities=(0.60, 0.30, 0.10),
        treatment_outcome_severities=(1.0, 4.0, 9.0),
        time_horizon=4.0,
    )
    score = aggregate_score(components, reference_maxima=(9.0, 9.0, 9.0, 1.0))

    print("Fictional research example")
    print(f"Expected severity: {components.expected_severity:.3f}")
    print(f"Irreversibility risk: {components.irreversibility_risk:.3f}")
    print(f"Preventable severity benefit: {components.preventable_severity_benefit:.3f}")
    print(f"Time sensitivity: {components.time_sensitivity:.3f}")
    print(f"Exploratory normalized score: {score:.3f}")


if __name__ == "__main__":
    main()
