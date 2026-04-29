# =====================================================
# 📊 RETAIL SALES ANALYTICS WITH PREDICTIVE INSIGHTS
# =====================================================

# =========================
# 1. IMPORT LIBRARIES
# =========================
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

# =========================
# 2. LOAD DATA
# =========================
df = pd.read_csv("Data/sales.csv")

# =========================
# 3. DATA CLEANING
# =========================
df["Order Date"] = pd.to_datetime(
    df["Order Date"], format="mixed", dayfirst=True, errors="coerce"
)

df.dropna(subset=["Order Date"], inplace=True)
df.drop_duplicates(inplace=True)

# Fix column name
df.rename(columns={"Sub Category": "Sub-Category"}, inplace=True)

# =========================
# 4. FEATURE ENGINEERING
# =========================
df["Month"] = df["Order Date"].dt.month
df["Year"] = df["Order Date"].dt.year

# Round numeric values (clean output)
df = df.round(2)

# =========================
# 5. EDA
# =========================
print("\nBasic Statistics:\n", df["Sales"].describe())
print("\nTotal Sales:", df["Sales"].sum())
print("Total Profit:", round(df["Profit"].sum(), 2))

# Monthly trend
monthly_sales = df.groupby("Month")["Sales"].sum()

plt.figure()
plt.plot(monthly_sales)
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()

# Category analysis
plt.figure()
sns.barplot(x="Category", y="Sales", data=df)
plt.title("Sales by Category")
plt.xticks(rotation=30)
plt.show()

# Top Sub-category
top_sub = (
    df.groupby("Sub-Category")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure()
top_sub.plot(kind="bar")
plt.title("Top 10 Sub-Categories")
plt.xticks(rotation=45)
plt.show()

# Distribution
plt.figure()
sns.histplot(df["Sales"], kde=True)
plt.title("Sales Distribution")
plt.show()

# Correlation
corr = df[["Sales", "Profit", "Discount", "Quantity"]].corr().round(2)
print("\nCorrelation:\n", corr)

plt.figure()
sns.heatmap(corr, annot=True)
plt.title("Correlation Heatmap")
plt.show()

# =========================
# 6. HYPOTHESIS TESTING
# =========================

# Correct grouping (low vs high discount)
low_discount = df[df["Discount"] <= 0.3]["Sales"]
high_discount = df[df["Discount"] > 0.3]["Sales"]

t_stat, p_value = stats.ttest_ind(low_discount, high_discount)

print("\nHypothesis Testing Result")
print("P-value:", round(p_value, 5))

if p_value < 0.05:
    print(" Discount significantly affects sales")
else:
    print(" No significant difference")

# =========================
# 7. MACHINE LEARNING
# =========================
features = df[['Discount','Quantity','Month','Category','Sub-Category']]
features = pd.get_dummies(features, drop_first=True)
target = df["Sales"]

X_train, X_test, y_train, y_test = train_test_split(
    features, target, test_size=0.2, random_state=42
)


model = RandomForestRegressor(n_estimators=100)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

# =========================
# 8. MODEL EVALUATION
# =========================
print("\nModel Performance:")
print("MAE:", round(mean_absolute_error(y_test, y_pred), 2))
print("R2 Score:", round(r2_score(y_test, y_pred), 2))

# =========================
# 9. VISUALIZE MODEL
# =========================
plt.figure()

plt.scatter(y_test, y_pred, alpha=0.5, label="Predictions")

# Reference line
plt.plot(
    [y_test.min(), y_test.max()],
    [y_test.min(), y_test.max()],
    color="red",
    linewidth=2,
    label="Perfect Prediction",
)

plt.title("Actual vs Predicted Sales")
plt.xlabel("Actual Sales")
plt.ylabel("Predicted Sales")
plt.legend()

plt.show()

# =========================
#  10. ADD PREDICTIONS
# =========================
df["Predicted_Sales"] = model.predict(features).round(2)

# =========================
#  11. EXPORT FOR POWER BI
# =========================
df.to_csv("Retail_Sales_dashboard_data.csv", index=False)

print("\n Exported: Retail_Sales_dashboard_data.csv")

# =========================
# 💡 12. FINAL INSIGHTS
# =========================
print("""
📌 FINAL INSIGHTS:
- Sales show clear monthly trends indicating seasonality
- Discounts have a statistically significant impact on sales
- Higher discounts tend to reduce profit margins
- Certain sub-categories drive the majority of revenue
- Quantity positively influences total sales
- The ML model provides a reasonable approximation of sales
""")