import os

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.model_selection import TimeSeriesSplit

data = pd.read_csv("/Users/ara/Downloads/sales_va_monthly.csv")
print(data.shape)
print(data.columns.tolist())
print(data.info())

data = data.sort_values(["Year", "Month"]).copy()
data["Month_Index"] = np.arange(len(data))

data = data.sort_values(["Year", "Month"]).copy()
data["Month_Index"] = np.arange(len(data))

features = ["Month_Index",
            "Month",
            "RESIDENTIAL_Sales_Megawatthours",
            ]
target = "COMMERCIAL_Sales_Megawatthours"
data = data.dropna(subset=features + [target])

train = data[data["Year"] < 2019].copy()
test = data[(data["Year"] >= 2020) & (data["Year"] < 2025)].copy()

if train.empty or test.empty:
    raise ValueError("Train or test set is empty. Please check the data.")

X_train = train[features]
y_train = train[target]
X_test = test[features]
y_test = test[target]

model = RandomForestRegressor(
    n_estimators=100,
    max_features=2,
    min_samples_split=2,
    random_state=42)

model.fit(X_train, y_train)

predictions = model.predict(X_test)
rmse = np.sqrt(mean_squared_error(y_test, predictions))
r2 = r2_score(y_test, predictions)
mean_gap= (y_test - predictions).mean()

print("\nRandom Forest regression:")
print(f"Training observations: {len(X_train)}")
print(f"Test observations: {len(X_test)}")
print(f"Training years: 2010-2019")
print(f"Test years: 2020-2025")
print(f"RMSE: {rmse:,.2f} MWh")
print(f"R²: {r2:.4f}")
print(f"Average actual-predicted gap: {mean_gap:,.2f} MWh")

importance = pd.DataFrame({
    "Feature": features,
    "Importance": model.feature_importances_
}).sort_values(by="Importance", ascending=False)

print("\nFeature importance:")
print(importance.to_string(index=False))

results = test[["Year", "Month"]].copy()
results["Actual_Sales_Megawatthours"] = y_test.to_numpy()
results["Predicted_Sales_Megawatthours"] = predictions
results["Actual_Minus_Predicted_MWh"] = (
    results["Actual_Sales_Megawatthours"] - results["Predicted_Sales_Megawatthours"]
)

print("\nActual vs Predicted Sales (first 12 months):")
print(results.head(12).to_string(index=False))

output_file = os.path.dirname(os.path.abspath(__file__))

results_path = os.path.join(output_file, "random_forest_predictions.csv")
importance_path = os.path.join(output_file, "random_forest_feature_importance.csv")
importance_plot_path = os.path.join(output_file, "random_forest_feature_importance.png")
comparison_plot_path = os.path.join(output_file, "random_forest_feature_importance_bar.png")

results.to_csv(results_path, index=False)
importance.to_csv(importance_path, index=False)

plt.figure(figsize=(8, 5))
plt.bar(importance["Feature"], importance["Importance"])
plt.title("Random Forest Feature Importance")
plt.xlabel("Predictor")
plt.ylabel("Importance")
plt.xticks(rotation=20, ha="right")
plt.tight_layout()
plt.savefig(importance_plot_path, dpi=300)
plt.close()

plt.figure(figsize=(10, 5))
plt.plot(results["Actual_Sales_Megawatthours"], label="Actual Sales")
plt.plot(results["Predicted_Sales_Megawatthours"].to_numpy(), label="Random Forest predictions")
plt.title("Actual vs Random Forest Predicted Sales")
plt.xlabel("Test months (2020-2025)")
plt.ylabel("Commercial Sales (MWh)")
plt.legend()
plt.tight_layout()
plt.savefig(comparison_plot_path, dpi=300)
plt.close()

print(f"\nPredictions saved to: {results_path}")
print(f"Feature importance saved to: {importance_path}")
print(f"Feature importance plot saved to: {importance_plot_path}")
print(f"Comparison plot saved to: {comparison_plot_path}")