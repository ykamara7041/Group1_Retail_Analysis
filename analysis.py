"""
=======================================================================
GROUP 1 — BIG DATA / DATA SCIENCE
Sales and Customer Analysis for a Retail Store
=======================================================================
Group Members:
  Yaya M Kamara   (10876) — Group Head
  Tommy C Carnbe  (7500)  — Member
  Zipporah P Morgan (9263)— Member
  Massa D Karngar (9225)  — Member
  Sunnyboy Sobe   (7441)  — Member
  Fomba B. Bahbay (5681)  — Member

Tasks Covered:
  1. Exploratory Data Analysis (EDA)
  2. Customer Segmentation (RFM Analysis)
  3. Time-Series Sales Forecasting
  4. Promotion Effectiveness Evaluation
=======================================================================
"""

import csv
import math
import os
import json
from datetime import datetime
from collections import defaultdict

# ── ANSI color codes for terminal output ────────────────────────────────────
BOLD  = "\033[1m"
CYAN  = "\033[96m"
GREEN = "\033[92m"
YELLOW= "\033[93m"
RED   = "\033[91m"
RESET = "\033[0m"

def header(title):
    line = "=" * 65
    print(f"\n{CYAN}{BOLD}{line}")
    print(f"  {title}")
    print(f"{line}{RESET}")

def subheader(title):
    print(f"\n{YELLOW}{BOLD}── {title} ──{RESET}")

# ════════════════════════════════════════════════════════════════════════════
# 0.  LOAD DATA
# ════════════════════════════════════════════════════════════════════════════
DATA_DIR = os.path.join(os.path.dirname(__file__), "data")

def load_csv(filename):
    path = os.path.join(DATA_DIR, filename)
    with open(path, newline="") as f:
        return list(csv.DictReader(f))

records   = load_csv("retail_sales.csv")
customers = load_csv("customers.csv")

# Cast numeric fields
for r in records:
    r["quantity"]        = int(r["quantity"])
    r["unit_price"]      = float(r["unit_price"])
    r["discount_pct"]    = float(r["discount_pct"])
    r["discount_amount"] = float(r["discount_amount"])
    r["net_price"]       = float(r["net_price"])
    r["total_amount"]    = float(r["total_amount"])
    r["year"]            = int(r["year"])
    r["month"]           = int(r["month"])
    r["quarter"]         = int(r["quarter"])

print(f"\n{GREEN}✅ Loaded {len(records):,} transactions | {len(customers):,} customers{RESET}")

# ════════════════════════════════════════════════════════════════════════════
# 1.  EXPLORATORY DATA ANALYSIS (EDA)
# ════════════════════════════════════════════════════════════════════════════
header("TASK 1 — EXPLORATORY DATA ANALYSIS (EDA)")

# ── 1a. Basic statistics ─────────────────────────────────────────────────
subheader("1a. Dataset Overview")
total_revenue = sum(r["total_amount"] for r in records)
avg_order     = total_revenue / len(records)
max_order     = max(r["total_amount"] for r in records)
min_order     = min(r["total_amount"] for r in records)
unique_cust   = len(set(r["customer_id"] for r in records))

print(f"  Total Transactions : {len(records):,}")
print(f"  Total Revenue      : ${total_revenue:,.2f}")
print(f"  Average Order Value: ${avg_order:,.2f}")
print(f"  Max Order Value    : ${max_order:,.2f}")
print(f"  Min Order Value    : ${min_order:,.2f}")
print(f"  Unique Customers   : {unique_cust:,}")

# ── 1b. Revenue by Category ──────────────────────────────────────────────
subheader("1b. Revenue by Product Category")
cat_revenue = defaultdict(float)
cat_qty     = defaultdict(int)
for r in records:
    cat_revenue[r["category"]] += r["total_amount"]
    cat_qty[r["category"]]     += r["quantity"]

sorted_cats = sorted(cat_revenue.items(), key=lambda x: x[1], reverse=True)
for cat, rev in sorted_cats:
    bar = "█" * int(rev / total_revenue * 40)
    pct = rev / total_revenue * 100
    print(f"  {cat:<20} ${rev:>10,.2f}  ({pct:.1f}%)  {bar}")

# ── 1c. Revenue by Month ─────────────────────────────────────────────────
subheader("1c. Monthly Revenue Trend (2022–2024)")
month_revenue = defaultdict(float)
for r in records:
    key = f"{r['year']}-{r['month']:02d}"
    month_revenue[key] += r["total_amount"]

months_sorted = sorted(month_revenue.items())
max_monthly   = max(v for _, v in months_sorted)
for ym, rev in months_sorted:
    bar = "█" * int(rev / max_monthly * 35)
    print(f"  {ym}  ${rev:>9,.2f}  {bar}")

# ── 1d. Top Products ─────────────────────────────────────────────────────
subheader("1d. Top 10 Products by Revenue")
prod_revenue = defaultdict(float)
for r in records:
    prod_revenue[r["product_name"]] += r["total_amount"]

top_products = sorted(prod_revenue.items(), key=lambda x: x[1], reverse=True)[:10]
for rank, (prod, rev) in enumerate(top_products, 1):
    print(f"  {rank:2}. {prod:<25} ${rev:,.2f}")

# ── 1e. Customer Demographics ────────────────────────────────────────────
subheader("1e. Sales by Customer Age Group")
age_revenue = defaultdict(float)
for r in records:
    age_revenue[r["age_group"]] += r["total_amount"]

for ag, rev in sorted(age_revenue.items()):
    bar = "█" * int(rev / total_revenue * 40)
    print(f"  Age {ag:<6}  ${rev:>10,.2f}  {bar}")

subheader("1f. Sales by Gender")
gen_rev = defaultdict(float)
for r in records:
    gen_rev[r["gender"]] += r["total_amount"]
for g, rev in gen_rev.items():
    print(f"  {g:<10}  ${rev:,.2f}  ({rev/total_revenue*100:.1f}%)")

# ── 1g. City Performance ─────────────────────────────────────────────────
subheader("1g. Revenue by City")
city_rev = defaultdict(float)
for r in records:
    city_rev[r["city"]] += r["total_amount"]

for city, rev in sorted(city_rev.items(), key=lambda x: x[1], reverse=True):
    print(f"  {city:<20}  ${rev:,.2f}")

# ════════════════════════════════════════════════════════════════════════════
# 2.  CUSTOMER SEGMENTATION — RFM ANALYSIS
# ════════════════════════════════════════════════════════════════════════════
header("TASK 2 — CUSTOMER SEGMENTATION (RFM Analysis)")

ANALYSIS_DATE = datetime(2025, 1, 1)

# Aggregate per customer
cust_data = defaultdict(lambda: {"dates": [], "orders": 0, "spend": 0.0})
for r in records:
    cid = r["customer_id"]
    cust_data[cid]["dates"].append(datetime.strptime(r["date"], "%Y-%m-%d"))
    cust_data[cid]["orders"] += 1
    cust_data[cid]["spend"]  += r["total_amount"]

rfm = []
for cid, d in cust_data.items():
    last_purchase = max(d["dates"])
    recency  = (ANALYSIS_DATE - last_purchase).days
    frequency = d["orders"]
    monetary  = d["spend"]
    rfm.append({"customer_id": cid, "recency": recency, "frequency": frequency, "monetary": monetary})

# Compute percentiles for scoring
def score_metric(val, values, reverse=False):
    """Return score 1-4 based on quartile."""
    sorted_v = sorted(values)
    q1 = sorted_v[len(sorted_v)//4]
    q2 = sorted_v[len(sorted_v)//2]
    q3 = sorted_v[3*len(sorted_v)//4]
    if reverse:
        if val <= q1: return 4
        elif val <= q2: return 3
        elif val <= q3: return 2
        else: return 1
    else:
        if val <= q1: return 1
        elif val <= q2: return 2
        elif val <= q3: return 3
        else: return 4

all_r = [x["recency"]   for x in rfm]
all_f = [x["frequency"] for x in rfm]
all_m = [x["monetary"]  for x in rfm]

for cust in rfm:
    cust["R"] = score_metric(cust["recency"],   all_r, reverse=True)
    cust["F"] = score_metric(cust["frequency"], all_f)
    cust["M"] = score_metric(cust["monetary"],  all_m)
    cust["RFM_score"] = cust["R"] + cust["F"] + cust["M"]

def segment(rfm_score):
    if rfm_score >= 11: return "Champions"
    elif rfm_score >= 8: return "Loyal Customers"
    elif rfm_score >= 6: return "Potential Loyalists"
    elif rfm_score >= 4: return "At-Risk Customers"
    else: return "Lost Customers"

for cust in rfm:
    cust["segment"] = segment(cust["RFM_score"])

# Count segments
seg_counts = defaultdict(int)
seg_revenue = defaultdict(float)
for cust in rfm:
    seg_counts[cust["segment"]]  += 1
    seg_revenue[cust["segment"]] += cust["monetary"]

subheader("Customer Segments")
print(f"  {'Segment':<25} {'Count':>7} {'Avg Spend':>12} {'Total Revenue':>14}")
print("  " + "-"*60)
for seg in ["Champions","Loyal Customers","Potential Loyalists","At-Risk Customers","Lost Customers"]:
    cnt  = seg_counts.get(seg, 0)
    rev  = seg_revenue.get(seg, 0)
    avg  = rev / cnt if cnt else 0
    print(f"  {seg:<25} {cnt:>7,} ${avg:>11,.2f} ${rev:>13,.2f}")

subheader("Top 5 Champions (RFM)")
champions = sorted([c for c in rfm if c["segment"] == "Champions"],
                   key=lambda x: x["monetary"], reverse=True)[:5]
for c in champions:
    print(f"  {c['customer_id']}  Recency={c['recency']}d  "
          f"Freq={c['frequency']}  Spend=${c['monetary']:.2f}")

# Marketing Recommendations
subheader("Marketing Recommendations")
recs = [
    ("Champions",          "Reward with loyalty perks; ask for reviews; offer early access to new products."),
    ("Loyal Customers",    "Up-sell higher-value products; engage with a loyalty programme."),
    ("Potential Loyalists","Send personalised offers; introduce them to related categories."),
    ("At-Risk Customers",  "Re-engagement campaign: win-back emails with a 15% off coupon."),
    ("Lost Customers",     "Survey to understand churn; low-cost re-activation or remove from list."),
]
for seg, rec in recs:
    print(f"\n  {BOLD}{seg}{RESET}")
    print(f"    → {rec}")

# ════════════════════════════════════════════════════════════════════════════
# 3.  TIME-SERIES ANALYSIS & SALES FORECASTING
# ════════════════════════════════════════════════════════════════════════════
header("TASK 3 — TIME-SERIES ANALYSIS & FORECASTING")

# Monthly totals (2022-2024)
monthly = defaultdict(float)
for r in records:
    monthly[(r["year"], r["month"])] += r["total_amount"]

keys   = sorted(monthly.keys())
values = [monthly[k] for k in keys]

# ── Simple Moving Average (3-month) ──────────────────────────────────────
subheader("3a. 3-Month Moving Average")
sma3 = [None, None]
for i in range(2, len(values)):
    sma3.append(round(sum(values[i-2:i+1]) / 3, 2))

print(f"  {'Period':<10} {'Actual':>10} {'SMA-3':>10}")
print("  " + "-"*32)
for i, k in enumerate(keys):
    actual = values[i]
    sma    = sma3[i] if sma3[i] is not None else "—"
    sma_s  = f"${sma:,.2f}" if isinstance(sma, float) else "  —"
    print(f"  {k[0]}-{k[1]:02d}      ${actual:>9,.2f}  {sma_s:>10}")

# ── Growth Rates ─────────────────────────────────────────────────────────
subheader("3b. Year-over-Year Revenue Growth")
year_rev = defaultdict(float)
for r in records:
    year_rev[r["year"]] += r["total_amount"]

years = sorted(year_rev.keys())
for i, yr in enumerate(years):
    if i == 0:
        print(f"  {yr}: ${year_rev[yr]:,.2f}  (base year)")
    else:
        growth = (year_rev[yr] - year_rev[years[i-1]]) / year_rev[years[i-1]] * 100
        arrow  = "▲" if growth >= 0 else "▼"
        print(f"  {yr}: ${year_rev[yr]:,.2f}  {arrow} {abs(growth):.1f}% YoY")

# ── Seasonal Index ───────────────────────────────────────────────────────
subheader("3c. Seasonal Index by Month")
month_totals = defaultdict(list)
for k, v in monthly.items():
    month_totals[k[1]].append(v)

overall_avg = sum(values) / len(values)
month_names = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
print(f"  {'Month':<6}  {'Avg Revenue':>12}  {'Seasonal Index':>15}  {'Signal'}")
print("  " + "-"*55)
for m in range(1, 13):
    avg_m = sum(month_totals[m]) / len(month_totals[m])
    idx   = avg_m / overall_avg
    signal = "🔴 Peak" if idx > 1.2 else ("🟡 Above avg" if idx > 1.0 else "🔵 Below avg")
    bar    = "█" * int(idx * 10)
    print(f"  {month_names[m-1]:<6}  ${avg_m:>11,.2f}  {idx:>14.3f}x  {signal}")

# ── Simple Linear Forecast for 2025 ────────────────────────────────────
subheader("3d. 2025 Forecast (Linear Trend × Seasonal Index)")
# Fit linear trend: y = a + b*t
n  = len(values)
t  = list(range(n))
t_bar = sum(t) / n
y_bar = sum(values) / n
b = sum((t[i]-t_bar)*(values[i]-y_bar) for i in range(n)) / sum((ti-t_bar)**2 for ti in t)
a = y_bar - b * t_bar

season_idx = {}
for m in range(1, 13):
    avg_m = sum(month_totals[m]) / len(month_totals[m])
    season_idx[m] = avg_m / overall_avg

print(f"  Trend: Revenue = {a:.2f} + {b:.2f} × t  (t = month index)")
print(f"\n  {'Month':<10} {'Trend Forecast':>15} {'Seasonal Adj.':>15}")
print("  " + "-"*42)
for i, m in enumerate(range(1, 13)):
    t_future = n + i
    trend_val = a + b * t_future
    adj_val   = trend_val * season_idx[m]
    print(f"  2025-{m:02d}    ${trend_val:>13,.2f}   ${adj_val:>13,.2f}")

# ════════════════════════════════════════════════════════════════════════════
# 4.  PROMOTION EFFECTIVENESS
# ════════════════════════════════════════════════════════════════════════════
header("TASK 4 — PROMOTION EFFECTIVENESS ANALYSIS")

promo_stats = defaultdict(lambda: {"count":0, "revenue":0.0, "qty":0, "discount_total":0.0})
for r in records:
    p = r["promotion"]
    promo_stats[p]["count"]          += 1
    promo_stats[p]["revenue"]        += r["total_amount"]
    promo_stats[p]["qty"]            += r["quantity"]
    promo_stats[p]["discount_total"] += r["discount_amount"] * r["quantity"]

subheader("Promotion Performance Summary")
print(f"  {'Promotion':<20} {'Txns':>7} {'Revenue':>12} {'Avg Order':>10} {'Disc Given':>12}  {'ROI Metric'}")
print("  " + "-"*80)
for promo, s in sorted(promo_stats.items(), key=lambda x: x[1]["revenue"], reverse=True):
    avg_order = s["revenue"] / s["count"]
    roi       = s["revenue"] / (s["discount_total"] + 1)  # +1 to avoid /0
    print(f"  {promo:<20} {s['count']:>7,} ${s['revenue']:>11,.2f} "
          f"${avg_order:>9,.2f} ${s['discount_total']:>11,.2f}  {roi:.1f}x")

subheader("Key Findings")
promo_by_roi = sorted(promo_stats.items(),
                      key=lambda x: x[1]["revenue"]/(x[1]["discount_total"]+1), reverse=True)
best  = promo_by_roi[0]
worst = promo_by_roi[-1]
print(f"  ✅ Most effective promotion (highest ROI) : {best[0]}")
print(f"  ⚠️  Least effective promotion (lowest ROI): {worst[0]}")

subheader("Promotion Recommendations")
recs2 = [
    "Expand 'Buy 1 Get 1' promotions on fast-moving, lower-margin goods to drive volume.",
    "Use '10% Off' coupons for win-back campaigns — strong conversion with moderate cost.",
    "Reserve 'Flash Sales' for clearing slow-moving inventory, not as a regular tactic.",
    "Tie 'Seasonal Sales' to identified peak months (Nov, Dec, Jul, Aug) for maximum impact.",
    "Track promotion cannibalisation: ensure discounts don't erode full-price sales.",
]
for i, rec in enumerate(recs2, 1):
    print(f"  {i}. {rec}")

# ════════════════════════════════════════════════════════════════════════════
# EXPORT SUMMARY REPORT (JSON)
# ════════════════════════════════════════════════════════════════════════════
header("EXPORTING SUMMARY REPORT")

report = {
    "project":    "Sales and Customer Analysis for a Retail Store",
    "group":      "Group 1",
    "generated":  datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "members": [
        {"name": "Yaya M Kamara",     "id": "10876", "role": "Group Head"},
        {"name": "Tommy C Carnbe",    "id": "7500",  "role": "Member"},
        {"name": "Zipporah P Morgan", "id": "9263",  "role": "Member"},
        {"name": "Massa D Karngar",   "id": "9225",  "role": "Member"},
        {"name": "Sunnyboy Sobe",     "id": "7441",  "role": "Member"},
    ],
    "eda": {
        "total_transactions":  len(records),
        "total_revenue":       round(total_revenue, 2),
        "avg_order_value":     round(avg_order, 2),
        "unique_customers":    unique_cust,
        "top_category":        sorted_cats[0][0],
        "top_product":         top_products[0][0],
    },
    "segmentation": {seg: seg_counts.get(seg, 0)
                     for seg in ["Champions","Loyal Customers","Potential Loyalists",
                                 "At-Risk Customers","Lost Customers"]},
    "yoy_growth": {str(yr): round(year_rev[yr], 2) for yr in years},
    "best_promotion":  best[0],
    "worst_promotion": worst[0],
}

report_path = os.path.join(os.path.dirname(__file__), "reports", "summary_report.json")
os.makedirs(os.path.dirname(report_path), exist_ok=True)
with open(report_path, "w") as f:
    json.dump(report, f, indent=2)

print(f"\n  {GREEN}✅ Summary saved → reports/summary_report.json{RESET}")
print(f"\n{CYAN}{BOLD}{'='*65}")
print("  ANALYSIS COMPLETE — GROUP 1")
print(f"{'='*65}{RESET}\n")
