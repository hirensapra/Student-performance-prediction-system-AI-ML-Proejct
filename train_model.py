"""Analyse the data, train a Random Forest, evaluate and save it."""
import json
import joblib
import matplotlib
matplotlib.use("Agg")  # draw charts without opening a window
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline

df = pd.read_csv("student_performance.csv").drop_duplicates()
print(df.describe().round(2))
print("Missing values:", int(df.isna().sum().sum()))
df = df.dropna(subset=["final_score"])
X, y = df.drop(columns="final_score"), df["final_score"]

plt.figure(figsize=(8, 6))
sns.heatmap(df.corr(), annot=True, fmt=".2f", cmap="Blues")
plt.tight_layout()
plt.savefig("screenshots/correlation.png", dpi=130)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
# The imputer fills any missing input with the training median
model = Pipeline([("imputer", SimpleImputer(strategy="median")),
                  ("forest", RandomForestRegressor(n_estimators=200, min_samples_leaf=2,
                                                   random_state=42))])
model.fit(X_train, y_train)
pred = model.predict(X_test)
metrics = {"MAE": mean_absolute_error(y_test, pred), "MSE": mean_squared_error(y_test, pred),
           "R2": r2_score(y_test, pred), "train": len(X_train), "test": len(X_test)}
print(metrics)
json.dump(metrics, open("metrics.json", "w"), indent=2)
joblib.dump(model, "model.pkl", compress=3)
