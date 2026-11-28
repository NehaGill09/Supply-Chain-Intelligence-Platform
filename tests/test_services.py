from backend.services import load_inventory, kpis, reorder_recommendations, load_suppliers, forecast_sku

def test_inventory_data_loaded():
    rows = load_inventory()
    assert len(rows) >= 10
    assert all(r["on_hand"] >= 0 for r in rows)

def test_kpis_consistent():
    k = kpis(load_inventory())
    assert k["sku_count"] == 15
    assert k["inventory_value"] > 0
    assert k["low_stock"] >= k["critical_skus"]

def test_reorder_only_positive_quantities():
    recs = reorder_recommendations(load_inventory())
    assert all(r["recommended_qty"] > 0 for r in recs)
    assert recs == sorted(recs, key=lambda x: (0 if x["risk"]=="Critical" else 1 if x["risk"]=="Watch" else 2, -x["recommended_qty"]))

def test_supplier_score_bounded():
    suppliers=load_suppliers()
    assert len(suppliers)==4
    assert all(0 <= s["risk_score"] <= 100 for s in suppliers)

def test_forecast_baseline():
    f=forecast_sku("SKU-1001",5)
    assert len(f["forecast"])==5
    assert f["daily_units"] > 0
