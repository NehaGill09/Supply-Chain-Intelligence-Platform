from pathlib import Path
import csv
from statistics import mean

DATA = Path(__file__).resolve().parents[1] / "data"

def read_csv(filename):
    with (DATA / filename).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def load_inventory():
    rows = read_csv("inventory.csv")
    for r in rows:
        for key in ("on_hand", "reorder_point", "unit_cost", "avg_daily_demand", "lead_time_days"):
            r[key] = float(r[key])
        r["on_hand"] = int(r["on_hand"])
        r["reorder_point"] = int(r["reorder_point"])
        r["lead_time_days"] = int(r["lead_time_days"])
        r["risk"] = "Critical" if r["on_hand"] <= r["reorder_point"] * 0.5 else ("Watch" if r["on_hand"] <= r["reorder_point"] else "Healthy")
    return rows

def load_suppliers():
    rows = read_csv("suppliers.csv")
    for r in rows:
        r["on_time_pct"] = float(r["on_time_pct"])
        r["defect_pct"] = float(r["defect_pct"])
        r["avg_lead_days"] = float(r["avg_lead_days"])
        r["lead_variability"] = float(r["lead_variability"])
        # Transparent 0-100 heuristic: punctuality dominates, quality and variability add penalties.
        r["risk_score"] = round(max(0, min(100, (100-r["on_time_pct"])*0.65 + r["defect_pct"]*5 + r["lead_variability"]*3)), 1)
        r["risk_level"] = "High" if r["risk_score"] >= 45 else ("Medium" if r["risk_score"] >= 25 else "Low")
    return rows

def kpis(rows):
    inventory_value = round(sum(r["on_hand"] * r["unit_cost"] for r in rows), 2)
    low_stock = sum(r["on_hand"] <= r["reorder_point"] for r in rows)
    critical = sum(r["risk"] == "Critical" for r in rows)
    total_units = sum(r["on_hand"] for r in rows)
    return {"sku_count": len(rows), "inventory_value": inventory_value, "total_units": total_units, "low_stock": low_stock, "critical_skus": critical}

def reorder_recommendations(rows):
    recs = []
    for r in rows:
        target = round(r["avg_daily_demand"] * (r["lead_time_days"] + 14))
        qty = max(0, target - r["on_hand"])
        if qty:
            recs.append({"sku": r["sku"], "product": r["product"], "warehouse": r["warehouse"], "supplier": r["supplier"], "on_hand": r["on_hand"], "target_stock": target, "recommended_qty": qty, "estimated_cost": round(qty*r["unit_cost"],2), "risk": r["risk"]})
    return sorted(recs, key=lambda x: (0 if x["risk"]=="Critical" else 1 if x["risk"]=="Watch" else 2, -x["recommended_qty"]))

def forecast_sku(sku, days=14):
    rows = [r for r in read_csv("sales_history.csv") if r["sku"].upper() == sku.upper()]
    if not rows:
        return {"sku": sku.upper(), "method": "7-day moving average baseline", "forecast": [], "message": "SKU not found in sales history"}
    vals = [float(r["units_sold"]) for r in rows]
    baseline = mean(vals[-7:])
    return {"sku": sku.upper(), "method": "7-day moving average baseline", "daily_units": round(baseline,2), "forecast": [{"day": i, "predicted_units": round(baseline,2)} for i in range(1, days+1)]}
