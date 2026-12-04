import numpy as np

def calculate_metrics(time_s, force_n, baseline_samples: int = 10):
    t = np.asarray(time_s, dtype=float)
    f = np.asarray(force_n, dtype=float)
    if t.ndim != 1 or f.ndim != 1 or len(t) != len(f) or len(t) < 2:
        raise ValueError("Time and force must be equal-length 1D arrays.")
    if np.any(np.diff(t) <= 0):
        raise ValueError("Time must be strictly increasing.")
    if baseline_samples < 1 or baseline_samples >= len(f):
        raise ValueError("baseline_samples must be in [1, N-1].")
    corrected = f - np.mean(f[:baseline_samples])
    return {
        "baseline_n": float(np.mean(f[:baseline_samples])),
        "peak_force_n": float(np.max(corrected)),
        "mean_force_n": float(np.mean(corrected)),
        "impulse_ns": float(np.trapezoid(corrected, t)),
        "sample_count": int(len(t))
    }
