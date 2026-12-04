import pytest
from testdata.metrics import calculate_metrics

def test_baseline_removed_and_peak():
    m = calculate_metrics([0,1,2,3], [2,2,12,2], baseline_samples=2)
    assert m["baseline_n"] == pytest.approx(2)
    assert m["peak_force_n"] == pytest.approx(10)

def test_non_monotonic_time_rejected():
    with pytest.raises(ValueError):
        calculate_metrics([0,2,1], [1,2,3])
