import pandas as pd

# Sample data: Nov = current, Oct = prior
orders_current = pd.DataFrame([
    {"order_id": 1, "customer_id": "C01", "amount": 2400},
    {"order_id": 2, "customer_id": "C02", "amount": 1800},
    {"order_id": 3, "customer_id": "C01", "amount": 3200},
    {"order_id": 4, "customer_id": "C03", "amount": 2100},
    {"order_id": 5, "customer_id": "C04", "amount": 2500},
    {"order_id": 6, "customer_id": "C05", "amount": 1900},
])

orders_prior = pd.DataFrame([
    {"order_id": 11, "customer_id": "C01", "amount": 2200},
    {"order_id": 12, "customer_id": "C02", "amount": 2000},
    {"order_id": 13, "customer_id": "C06", "amount": 2300},
    {"order_id": 14, "customer_id": "C07", "amount": 2100},
    {"order_id": 15, "customer_id": "C03", "amount": 1900},
])

# Revenue = jumla ya pesa
rev_now = orders_current["amount"].sum()
rev_prior = orders_prior["amount"].sum()

# Avg Order Value = pesa / idadi ya orders
aov_now = orders_current["amount"].mean()
aov_prior = orders_prior["amount"].mean()

# Growth Rate = (sasa - zamani) / zamani * 100
growth = (rev_now - rev_prior) / rev_prior * 100

# Churn Rate = waliotoka / waliokuwepo mwanzoni * 100
# Nov: tulianza na 100, 5 wakatoka. Oct: tulianza na 95, 4 wakatoka
churn_now = 5 / 100 * 100
churn_prior = 4 / 95 * 100

print("Revenue Now:", rev_now)
print("Revenue Prior:", rev_prior)
print("Growth:", round(growth, 1), "%")
print("Churn Now:", round(churn_now, 1), "%")
print("Churn Prior:", round(churn_prior, 1), "%")
print("AOV Now:", round(aov_now, 0))
print("AOV Prior:", round(aov_prior, 0))

print("\n--- KPI TABLE ---")

def pct_change(now, prior):
    return (now - prior) / prior * 100

kpi_df = pd.DataFrame([
    {"KPI": "Monthly Revenue (KES)", "Current": rev_now, "Prior": rev_prior,
     "Change": rev_now - rev_prior, "pct_change": pct_change(rev_now, rev_prior)},
    {"KPI": "Growth Rate (%)", "Current": round(growth, 1), "Prior": 10.2,
     "Change": round(growth - 10.2, 1), "pct_change": pct_change(growth, 10.2)},
    {"KPI": "Churn Rate (%)", "Current": round(churn_now, 1), "Prior": round(churn_prior, 1),
     "Change": round(churn_now - churn_prior, 1), "pct_change": pct_change(churn_now, churn_prior)},
    {"KPI": "Avg Order Value (KES)", "Current": round(aov_now, 0), "Prior": round(aov_prior, 0),
     "Change": round(aov_now - aov_prior, 0), "pct_change": pct_change(aov_now, aov_prior)},
])

print(kpi_df.to_string(index=False))

# STEP 4: Color coding
# Kumbuka: Churn ikipanda ni MBAYA, so tunaflip logic yake

def color_change(row):
    # Tunarudisha style kwa kila column, lakini tunacolour Change na pct_change tu
    out = [""] * len(row)
    is_churn = "Churn" in row["KPI"]
    for i, col in enumerate(kpi_df.columns):
        if col in ["Change", "pct_change"]:
            val = row[col]
            good = (val < 0) if is_churn else (val > 0)
            bad = (val > 0) if is_churn else (val < 0)
            if good:
                out[i] = "color: green; font-weight: bold"
            elif bad:
                out[i] = "color: red; font-weight: bold"
    return out

styled = kpi_df.style.apply(color_change, axis=1)
styled.format({"Current": "{:,.0f}", "Prior": "{:,.0f}", "Change": "{:+,.0f}", "pct_change": "{:+.1f}%"})
styled.to_html("kpi_summary.html")
print("\nSaved: kpi_summary.html - fungua kwa browser uone green/red")

print("\nPLAIN-LANGUAGE SUMMARY FOR CLIENT:")
print(f"Revenue grew {growth:.1f}% this month, from KES {rev_prior:,.0f} to KES {rev_now:,.0f}.")
print(f"Churn rose slightly to {churn_now:.1f}%, worth watching but not alarming yet.")
print(f"Average order value is up KES {aov_now - aov_prior:,.0f}, likely because customers are buying more per visit.")