from pathlib import Path
from fastapi import FastAPI, Query
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
import os
try:\n    import psycopg\nexcept ImportError:\n    psycopg = None
from .services import load_inventory, load_suppliers, kpis, reorder_recommendations, forecast_sku

ROOT = Path(__file__).resolve().parents[1]
app = FastAPI(title="Supply Chain Intelligence API", version="0.1.0", description="Synthetic-data inventory intelligence demo.")
app.mount("/assets", StaticFiles(directory=ROOT / "frontend"), name="assets")

@app.get("/", include_in_schema=False)
def dashboard():
    return FileResponse(ROOT / "frontend" / "index.html")

@app.get("/api/health")
def health():
    return {"status": "ok", "service": "supply-chain-intelligence", "version": "0.1.0"}

@app.get("/api/kpis")
def get_kpis():
    return kpis(load_inventory())

@app.get("/api/inventory")
def get_inventory(q: str = Query(default="", description="Filter by SKU or product name")):
    rows = load_inventory()
    if q:
        q = q.lower()
        rows = [r for r in rows if q in r["sku"].lower() or q in r["product"].lower() or q in r["category"].lower()]
    return {"count": len(rows), "items": rows}

@app.get("/api/reorder")
def get_reorder():
    return {"items": reorder_recommendations(load_inventory())}

@app.get("/api/suppliers")
def get_suppliers():
    return {"items": load_suppliers()}

@app.get("/api/forecast/{sku}")
def get_forecast(sku: str, days: int = Query(default=14, ge=1, le=90)):
    return forecast_sku(sku, days)
