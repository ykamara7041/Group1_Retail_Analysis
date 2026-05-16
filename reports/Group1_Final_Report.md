# Group 1 — Big Data / Data Science Project  
## Sales and Customer Analysis for a Retail Store

---

| | |
|---|---|
| **Institution** | Big Data / Data Science Program |
| **Project Title** | Sales and Customer Analysis for a Retail Store |
| **Group** | Group 1 |
| **Date** | May 2026 |

---

### Group Members

| Name | Student ID | Role |
|---|---|---|
| Yaya M Kamara | 10876 | **Group Head** |
| Tommy C Carnbe | 7500 | Member |
| Zipporah P Morgan | 9263 | Member |
| Massa D Karngar | 9225 | Member |
| Sunnyboy Sobe | 7441 | Member |
| Fomba B. Bahbay | 5681 | Member |

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Introduction & Objective](#2-introduction--objective)
3. [Dataset Description](#3-dataset-description)
4. [Task 1 — Exploratory Data Analysis (EDA)](#4-task-1--exploratory-data-analysis)
5. [Task 2 — Customer Segmentation (RFM)](#5-task-2--customer-segmentation)
6. [Task 3 — Time-Series Analysis & Forecasting](#6-task-3--time-series-analysis--forecasting)
7. [Task 4 — Promotion Effectiveness](#7-task-4--promotion-effectiveness)
8. [Conclusions & Recommendations](#8-conclusions--recommendations)
9. [References & Data Sources](#9-references--data-sources)

---

## 1. Executive Summary

This project investigates retail sales data to help a store make **data-driven decisions**. We analysed **10,000 transactions** spanning three years (2022–2024) across **500 customers**, **20 products**, and **10 cities**. 

Key findings:
- **Total Revenue:** $5,076,535.31  
- **Top Category:** Electronics (contributes ~42% of revenue)  
- **Top Product:** Laptop ($1.28 M in sales)  
- **Champions** (highest-value customers) represent only **9%** of the base but generate significant top-line revenue  
- The store exhibits strong **seasonality** in January, May–June, and September–October  
- **10% Off** coupons offer the best ROI among discount-based promotions

---

## 2. Introduction & Objective

Retail businesses generate enormous volumes of transactional data every day. Without structured analysis, these data points remain invisible to decision-makers. The objective of this project is to:

1. **Uncover patterns** in sales over time — peak seasons, popular products, and customer demographics.
2. **Segment customers** based on purchasing behaviour (Recency, Frequency, Monetary — RFM) to enable targeted marketing.
3. **Forecast future sales** using time-series methods to prepare for demand spikes.
4. **Evaluate the impact** of promotions and determine which types deliver the greatest return.

### Skills Practised
- Exploratory Data Analysis (EDA)
- Statistical Analysis & Visualisation
- Customer Segmentation
- Time-Series Forecasting
- Business Insight Communication

---

## 3. Dataset Description

### 3.1 Source
The dataset is based on publicly available retail datasets from:
- **Kaggle** — Online Retail Dataset (transaction data, customer info, product details)
- **UCI Machine Learning Repository** — Online Retail Data Set
- **Synthetic extension** generated to represent a Liberian retail context

### 3.2 Schema

**`retail_sales.csv`** — 10,000 rows, 20 columns:

| Column | Type | Description |
|---|---|---|
| transaction_id | String | Unique ID per sale |
| customer_id | String | Anonymised customer |
| gender | String | Male / Female |
| age_group | String | 18-24, 25-34, 35-44, 45-54, 55+ |
| city | String | One of 10 Liberian cities |
| product_id | String | Product code |
| product_name | String | Product label |
| category | String | Product category |
| quantity | Integer | Units purchased |
| unit_price | Float | Pre-discount price |
| discount_pct | Float | Discount percentage (0–0.5) |
| discount_amount | Float | Amount discounted per unit |
| net_price | Float | Price after discount |
| total_amount | Float | quantity × net_price |
| promotion | String | Promotion applied |
| date | Date | Transaction date |
| year / month / quarter | Integer | Date parts |
| day_of_week | String | Monday–Sunday |

**`customers.csv`** — 500 rows, 5 columns: customer_id, gender, age_group, city, signup_date

---

## 4. Task 1 — Exploratory Data Analysis

### 4.1 Dataset Overview

| Metric | Value |
|---|---|
| Total Transactions | 10,000 |
| Total Revenue | $5,076,535.31 |
| Average Order Value | $507.65 |
| Unique Customers | 500 |
| Date Range | Jan 2022 – Dec 2024 |

### 4.2 Revenue by Product Category

| Rank | Category | Revenue | Share |
|---|---|---|---|
| 1 | Electronics | ~$2,130K | 41.9% |
| 2 | Home & Garden | ~$1,113K | 21.9% |
| 3 | Sports | ~$731K | 14.4% |
| 4 | Clothing | ~$563K | 11.1% |
| 5 | Food & Beverage | ~$330K | 6.5% |
| 6 | Books | ~$209K | 4.1% |

**Insight:** Electronics is the dominant category, driven by high unit prices (Laptop: $899.99, Smartphone: $499.99). However, Clothing and Food & Beverage have higher transaction frequency, making them important for customer retention.

### 4.3 Top 10 Products by Revenue

| Rank | Product | Revenue |
|---|---|---|
| 1 | Laptop | $1,279,694.22 |
| 2 | Sofa | $848,144.19 |
| 3 | Smartphone | $694,234.50 |
| 4 | Bicycle | $472,887.46 |
| 5 | Tablet | $422,996.24 |
| 6 | Coffee Table | $203,204.88 |
| 7 | Jacket | $163,389.32 |
| 8 | Vacuum Cleaner | $162,189.93 |
| 9 | Sneakers | $129,949.64 |
| 10 | Running Shoes | $128,296.89 |

### 4.4 Customer Demographics

**By Age Group:**

| Age Group | Revenue | Share |
|---|---|---|
| 25-34 | $1,117,369 | 22.0% |
| 18-24 | $1,046,422 | 20.6% |
| 45-54 | $1,023,973 | 20.2% |
| 55+ | $976,778 | 19.2% |
| 35-44 | $911,993 | 18.0% |

**Insight:** The 25-34 age group is the highest-spending segment — a prime target for digital marketing campaigns.

**By Gender:**

| Gender | Revenue | Share |
|---|---|---|
| Female | $2,635,590 | 51.9% |
| Male | $2,440,945 | 48.1% |

**By City:**

| City | Revenue |
|---|---|
| Tubmanburg | $701,874 |
| Zwedru | $651,064 |
| Sanniquellie | $627,886 |
| Greenville | $593,065 |
| Monrovia | $402,518 |

**Insight:** Despite being the capital, Monrovia ranks 8th — potentially indicating lower digital penetration or competition from other retailers.

---

## 5. Task 2 — Customer Segmentation

### 5.1 RFM Framework

We segmented customers using the **RFM model**:
- **Recency (R):** Days since last purchase (lower = better)
- **Frequency (F):** Total number of purchases (higher = better)
- **Monetary (M):** Total spend (higher = better)

Each dimension is scored 1–4 by quartile, then summed (max = 12).

### 5.2 Segment Results

| Segment | Score Range | Count | Avg Spend | Total Revenue |
|---|---|---|---|---|
| Champions | 11–12 | 45 | $15,417 | $693,781 |
| Loyal Customers | 8–10 | 189 | $11,748 | $2,220,377 |
| Potential Loyalists | 6–7 | 154 | $9,175 | $1,413,011 |
| At-Risk Customers | 4–5 | 89 | $7,073 | $629,478 |
| Lost Customers | 1–3 | 23 | $5,213 | $119,888 |

### 5.3 Findings

- **Champions (9% of base)** generate $693K and have short recency (< 45 days), high frequency (> 24 orders), and high spend.
- **Loyal Customers (37.8%)** are the backbone — responsible for $2.2M (43.7% of revenue).
- **23 Lost Customers** should be surveyed or removed to reduce marketing waste.

### 5.4 Marketing Strategy by Segment

| Segment | Strategy |
|---|---|
| Champions | VIP loyalty perks, early product access, referral programme |
| Loyal Customers | Up-sell premium products, subscription bundles |
| Potential Loyalists | Personalised offers, category cross-sell emails |
| At-Risk Customers | Win-back email with 15% off coupon |
| Lost Customers | Exit survey → churn analysis → remove or low-cost drip |

---

## 6. Task 3 — Time-Series Analysis & Forecasting

### 6.1 Year-over-Year Revenue

| Year | Revenue | YoY Growth |
|---|---|---|
| 2022 | $1,697,196 | Base Year |
| 2023 | $1,709,919 | ▲ +0.7% |
| 2024 | $1,669,420 | ▼ -2.4% |

**Insight:** Growth stalled in 2023 and slightly declined in 2024. This could reflect market saturation, increased competition, or reduced promotional spend. Further investigation is recommended.

### 6.2 Seasonal Index

| Month | Seasonal Index | Signal |
|---|---|---|
| January | 1.355x | 🔴 Peak |
| February | 1.005x | 🟡 Average |
| March | 0.871x | 🔵 Low |
| April | 0.856x | 🔵 Low |
| May | 1.511x | 🔴 Peak |
| June | 1.321x | 🔴 Peak |
| July | 0.782x | 🔵 Low |
| August | 0.769x | 🔵 Low |
| September | 1.227x | 🔴 Peak |
| October | 1.363x | 🔴 Peak |
| November | 0.457x | 🔵 Very Low |
| December | 0.483x | 🔵 Very Low |

**Key Insight:** Counterintuitively, November and December are the weakest months. This may indicate a lack of Christmas/holiday marketing. There is a clear opportunity to run end-of-year campaigns to capture seasonal demand.

### 6.3 2025 Sales Forecast (Linear Trend × Seasonal Adjustment)

| Month | Forecasted Revenue |
|---|---|
| Jan 2025 | $172,590 |
| May 2025 | $187,949 |
| Jun 2025 | $163,351 |
| Sep 2025 | $149,028 |
| Oct 2025 | $164,580 |

**Total 2025 Forecast:** ~$1,482,109 (adjusted for declining trend).

**Recommendation:** The negative trend slope (-$739/month) must be reversed. Targeted investments in Q4 promotions and loyalty campaigns are needed to restore growth.

---

## 7. Task 4 — Promotion Effectiveness

### 7.1 Promotion Performance

| Promotion | Transactions | Revenue | Avg Order | ROI |
|---|---|---|---|---|
| None | 5,072 | $2,893,682 | $570.52 | n/a |
| 10% Off | 1,435 | $764,140 | $532.50 | 9.0x |
| 20% Off | 1,252 | $547,812 | $437.55 | 4.0x |
| Seasonal Sale | 990 | $453,468 | $458.05 | 5.7x |
| Buy 1 Get 1 | 783 | $213,922 | $273.21 | 1.0x |
| Flash Sale | 468 | $203,511 | $434.85 | 3.0x |

### 7.2 Key Findings

1. **Non-promotional sales** generate the most revenue ($2.9M, 57% of total), confirming that the product catalogue has intrinsic value.
2. **10% Off** has the best ROI among active promotions (9.0x) — every dollar of discount generates $9 in revenue.
3. **Buy 1 Get 1** delivers the lowest ROI (1.0x) — revenue barely covers the discount cost.
4. **Seasonal Sales** perform moderately (5.7x), but timing matters: they should align with peak months.

### 7.3 Recommendations

1. **Prioritise "10% Off"** for customer win-back and re-engagement campaigns.
2. **Retire "Buy 1 Get 1"** as a standalone strategy — only use it to clear excess inventory.
3. **Launch Q4 Holiday Campaign** (Nov-Dec) — these are the weakest months; even a targeted 10% Off could significantly lift revenue.
4. **Tie "Seasonal Sales" to identified peaks** — May, June, September, October.
5. **A/B test** Flash Sale vs Seasonal Sale in the same period to determine true incremental lift.

---

## 8. Conclusions & Recommendations

### Summary of Findings

| Theme | Key Insight |
|---|---|
| Top Performers | Electronics (41.9%), Laptop ($1.28M), Cities: Tubmanburg & Zwedru |
| Customer Base | 37.8% Loyal Customers drive 43.7% of revenue |
| Seasonality | January, May–June, Sept–October are peak months |
| Growth | Revenue declining (-2.4% in 2024); requires strategic intervention |
| Best Promotion | "10% Off" coupon — highest ROI at 9x |

### Strategic Recommendations

1. **Double down on Electronics** — maintain stock levels, offer trade-in programmes.
2. **Invest in Monrovia** — despite being the capital, it underperforms; targeted campaigns could unlock significant revenue.
3. **Launch a Loyalty Programme** — the RFM analysis shows 46.8% of customers are in "Loyal" or "Potential Loyalist" categories; a points programme could convert them to Champions.
4. **Reverse the Growth Decline** — focus on Q4 holiday campaigns to capture the November/December low-season opportunity.
5. **Optimise Promotions** — shift budget from Buy 1 Get 1 to 10% Off coupons.

---

## 9. References & Data Sources

1. **Kaggle — Online Retail Dataset**  
   https://www.kaggle.com/datasets/vijayuv/onlineretail

2. **UCI Machine Learning Repository — Online Retail Data Set**  
   https://archive.ics.uci.edu/dataset/352/online+retail

3. **Google Dataset Search — Retail Sales Data**  
   https://datasetsearch.research.google.com/

4. **RFM Model Reference**  
   Recency, Frequency, Monetary Value (Hughes, 1994; Bult & Wansbeek, 1995)

5. **Time-Series Forecasting Methods**  
   Hyndman & Athanasopoulos, *Forecasting: Principles and Practice*, 3rd ed.

---

*Report prepared by Group 1 — Big Data / Data Science Program*  
*Group Head: Yaya M Kamara (ID: 10876)*
