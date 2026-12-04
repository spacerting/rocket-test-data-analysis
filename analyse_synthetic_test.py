import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from testdata.metrics import calculate_metrics
t = np.linspace(0, 5, 1001)
force = 4 + 120*np.exp(-((t-2.5)/0.35)**2)  # synthetic signal plus baseline
pd.DataFrame({"time_s": t, "force_n": force}).to_csv("synthetic_test.csv", index=False)
m = calculate_metrics(t, force)
print(m)
plt.plot(t, force); plt.xlabel("Time (s)"); plt.ylabel("Force (N)"); plt.grid(True)
plt.tight_layout(); plt.savefig("synthetic_force_trace.png", dpi=160)
