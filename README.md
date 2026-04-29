# 📊 Retail Sales Analytics with Predictive Insights

## 🚀 Project Overview
This project analyzes retail sales data to extract business insights and build a machine learning model for sales prediction. It combines **EDA, statistical analysis, machine learning, and Power BI visualization** to create a complete end-to-end analytics solution.

---

## 🎯 Objectives
- Analyze sales trends and performance
- Identify key drivers of revenue and profit
- Validate business assumptions using statistics
- Build a predictive model for sales forecasting
- Create an interactive Power BI dashboard

---

## 🛠️ Tech Stack
- **Python**: Pandas, NumPy, Matplotlib, Seaborn  
- **Statistics**: SciPy (T-test)  
- **Machine Learning**: Scikit-learn (Random Forest)  
- **Visualization**: Power BI  

---

## 📂 Project Structure
```
Retail-Sales-Analytics/
│
├── Data/
│   └── sales.csv
│
├── Python/
│   └── Retail_Sales_Analytics_with_Predictive_Insights.py
│
├── Power BI/
│   └── Retail Sales Dashboard.pbix
│   └── Retail_Sales_dashboard_data.csv
│
└── README.md
```

---

## 📊 Exploratory Data Analysis (EDA)
- Analyzed **monthly sales trends** to identify seasonality  
- Compared **sales across categories**  
- Identified **top-performing sub-categories**  
- Visualized **sales distribution**  
- Created **correlation heatmap**  

---

## 📈 Statistical Analysis
Performed **T-test** to compare:
- Low Discount vs High Discount Sales  

**Result:**  
Discount has a **statistically significant impact** on sales.

---

## 🤖 Machine Learning Model
- **Model Used:** Random Forest Regressor  
- **Target Variable:** Sales  

### Features Used:
- Discount  
- Quantity  
- Month  
- Category (encoded)  
- Sub-Category (encoded)  

### 📌 Model Performance
- **MAE:** ( 374.93)  
- **R² Score:** (0.31)  

---

## 📊 Power BI Dashboard

### 🟦 Overview Page
- KPIs: Total Sales, Profit, Orders  
- Monthly Sales Trend  

### 🟩 Sales Analysis Page
- Top 10 Sub-Categories  
- Category-wise Sales  
- Revenue Contribution  

### 🟨 Profit Analysis Page
- Discount vs Profit (Scatter Plot)  
- Profit Trends  

### 🟥 Prediction Page
- Actual vs Predicted Sales  
- Model Performance (R², MAE)  

---

## 💡 Key Insights
- Sales show **seasonal trends**  
- Discounts significantly affect sales  
- Higher discounts may reduce profit margins  
- Few sub-categories drive most revenue  
- Quantity positively impacts sales  
- ML model provides reasonable predictions  

---

## ⚠️ Limitations
- Limited features affect prediction accuracy  
- Weak relationships between variables  
- No external business factors included  

---

## 🚀 Future Improvements
- Add customer and regional data  
- Use advanced ML models (XGBoost, Gradient Boosting)  
- Implement time-series forecasting  
- Improve dashboard interactivity  

---

## ▶️ How to Run

### Run Python Script
```bash
python Retail_Sales_Analytics_with_Predictive_Insights.py
```

### Open Power BI Dashboard
- Open `.pbix` file  
- Click **Refresh**  

---

## 💬 Conclusion
This project demonstrates a complete data analytics workflow, combining **data cleaning, visualization, statistical testing, and machine learning** to generate actionable insights.

---

## 👤 Author
**Abdul Shaikh**

---

## ⭐ If you found this project useful, give it a star!