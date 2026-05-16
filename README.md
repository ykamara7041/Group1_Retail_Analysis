# Group 1 — Sales and Customer Analysis for a Retail Store
### Big Data / Data Science Project

---

## 👥 Group Members

| Name | ID | Role |
|---|---|---|
| Yaya M Kamara | 10876 | **Group Head** |
| Tommy C Carnbe | 7500 | Member |
| Zipporah P Morgan | 9263 | Member |
| Massa D Karngar | 9225 | Member |
| Sunnyboy Sobe | 7441 | Member |
| Fomba B. Bahbay | 5681 | Member |

---

## 📁 Project Structure

```
Group1_Retail_Analysis/
├── data/
│   ├── generate_dataset.py     # Synthetic dataset generator
│   ├── retail_sales.csv        # 10,000 transaction records
│   └── customers.csv           # 500 customer profiles
│
├── notebooks/
│   └── Group1_Analysis_Notebook.ipynb  # Jupyter step-by-step analysis
│
├── reports/
│   ├── Group1_Final_Report.md  # Full written report
│   └── summary_report.json     # Machine-readable summary output
│
├── analysis.py                 # Main analysis script (run this!)
└── README.md                   # This file
```

---

## 🚀 How to Run

### Step 1: Generate the Dataset
```bash
cd data/
python3 generate_dataset.py
```
This creates `retail_sales.csv` and `customers.csv`.

### Step 2: Run the Full Analysis
```bash
python3 analysis.py
```
This runs all 4 tasks and saves `reports/summary_report.json`.

### Step 3: Open the Notebook (Optional)
```bash
jupyter notebook notebooks/Group1_Analysis_Notebook.ipynb
```

---

## 📊 Tasks Covered

| # | Task | Method |
|---|---|---|
| 1 | Exploratory Data Analysis | Summary stats, category/product/demographic breakdowns |
| 2 | Customer Segmentation | RFM Model (Recency, Frequency, Monetary) |
| 3 | Time-Series Forecasting | SMA, Seasonal Index, Linear Trend Forecast |
| 4 | Promotion Effectiveness | ROI analysis by promotion type |

---

## 📌 Key Results

- **Total Revenue (2022–2024):** $5,076,535  
- **Top Product:** Laptop ($1.28M)  
- **Top Segment:** Loyal Customers (189 customers, $2.2M revenue)  
- **Peak Months:** January, May, June, September, October  
- **Best Promotion:** 10% Off (9.0x ROI)

---

## 📚 Data Sources

- Kaggle — Online Retail Dataset  
- UCI Machine Learning Repository — Online Retail Data Set  
- Google Dataset Search — Retail Sales Data

---

*Report prepared by Group 1 — Big Data / Data Science Program*  
*Group Head: Yaya M Kamara (ID: 10876)*
