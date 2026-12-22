"""Create 600 synthetic student records (not real students)."""
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)  # fixed seed = same data every run
n = 600
hours = rng.normal(4.5, 1.8, n).clip(0, 12).round(1)
attendance = rng.normal(78, 12, n).clip(40, 100).round(1)
previous = rng.normal(65, 14, n).clip(20, 100).round(1)
assignments = rng.binomial(10, 0.72, n)
sleep = rng.normal(6.8, 1.2, n).clip(3, 11).round(1)
# Invented rule that links habits to marks, plus random noise
final = (2 + 2.8 * hours + 0.18 * attendance + 0.45 * previous + 1.1 * assignments
         - 1.5 * np.abs(sleep - 7.5) + rng.normal(0, 4, n)).clip(0, 100).round(1)
pd.DataFrame({"study_hours": hours, "attendance": attendance, "previous_score": previous,
              "assignments_completed": assignments, "sleep_hours": sleep,
              "final_score": final}).to_csv("student_performance.csv", index=False)
print("Saved", n, "records")
