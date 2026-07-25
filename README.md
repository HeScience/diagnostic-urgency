# Diagnostic Urgency

`diagnostic-urgency` is a small Python implementation for exploring and evaluating diagnostic-urgency models in research and education.

It turns transparent model inputs into four components:

- expected severity;
- irreversibility risk;
- preventable severity benefit from treatment; and
- time sensitivity.

The package uses only the Python standard library and includes fictional examples and tests. It contains no patient-level data.

> **Research use only.** This software is not a clinical decision rule, medical device, or substitute for clinical judgment. It has not been validated for patient care or real-time triage.

## Install

Python 3.10 or later is required. Clone the repository and run the example directly:

```bash
git clone https://github.com/HeScience/diagnostic-urgency.git
cd diagnostic-urgency
python examples/synthetic_demo.py
```

## Use in a script

```python
from diagnostic_urgency import urgency_components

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

print(components)
```

## Model components

Expected severity is calculated as the probability-weighted sum of outcome severities:

`expected severity = sum(probability × severity)`

Irreversibility is calculated as probability multiplied by impact. Treatment benefit is the non-negative difference between untreated and treated expected severity. Time sensitivity decreases with the time horizon:

`time sensitivity = 1 / (1 + time horizon)`

`urgency_components` returns the raw components. `aggregate_score` is available for exploratory, equal-weight aggregation after explicit normalization bounds are supplied by the researcher. The package deliberately does not provide clinical thresholds.

## Reproducibility

Run the tests with:

```bash
python -m unittest discover -s tests -v
```

The examples use fictional values only. To study a real dataset, obtain the necessary approvals and apply appropriate privacy, governance, and validation procedures.

## License

Released under the [MIT License](LICENSE).

## Citation

If you use this software, please cite the repository and the version used. Citation metadata is available in `CITATION.cff`.
