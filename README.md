# Rocket Test Data Analysis

A generic test-data workflow for time-series sensor measurements: import CSV, estimate
baseline, compute peak/mean values, integrate a force trace to impulse, and plot channels.
No real test data is included. Example data are synthetic and clearly labelled.

```bash
python -m pip install -e .
python examples/analyse_synthetic_test.py
pytest
```
