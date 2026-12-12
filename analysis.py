from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
df = pd.read_csv(ROOT / "data" / "ecommerce_orders_sample.csv", parse_dates=["order_date"])
out = ROOT / "output"
out.mkdir(exist_ok=True)
delivered = df[df["order_status"] == "Delivered"]

orders = df["order_id"].nunique()
delivered_orders = delivered["order_id"].nunique()
net_sales = delivered["net_sales"].sum()
kpis = pd.DataFrame({
    "Metric": ["Total Orders", "Delivered Orders", "Net Sales", "Average Order Value",
               "Return Rate (%)", "Cancellation Rate (%)"],
    "Value": [orders, delivered_orders, round(net_sales, 2),
              round(net_sales / delivered_orders, 2) if delivered_orders else 0,
              round((df.order_status == "Returned").mean()*100, 2),
              round((df.order_status == "Cancelled").mean()*100, 2)]
})
print(kpis.to_string(index=False))
kpis.to_csv(out / "kpi_summary.csv", index=False)

monthly = delivered.set_index("order_date").resample("MS")["net_sales"].sum()
plt.figure(figsize=(10,5)); monthly.plot(marker="o")
plt.title("Monthly Net Sales"); plt.xlabel("Month"); plt.ylabel("Net Sales")
plt.tight_layout(); plt.savefig(out / "monthly_net_sales.png", dpi=150); plt.close()

cat = delivered.groupby("category")["net_sales"].sum().sort_values()
plt.figure(figsize=(8,5)); cat.plot(kind="barh")
plt.title("Net Sales by Category"); plt.xlabel("Net Sales")
plt.tight_layout(); plt.savefig(out / "sales_by_category.png", dpi=150); plt.close()

df.order_status.value_counts().plot(kind="pie", autopct="%1.1f%%", ylabel="")
plt.title("Order Status Distribution"); plt.tight_layout()
plt.savefig(out / "order_status.png", dpi=150); plt.close()
print(f"Charts and KPI summary saved in {out}")
