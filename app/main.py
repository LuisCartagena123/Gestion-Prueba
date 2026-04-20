from fastapi import FastAPI, Query
from app.db import get_engine, test_connection
import pandas as pd

app = FastAPI(title="API Postulaciones MVP")

@app.get("/")
def read_root():
    return {"message": "API de Postulaciones activa"}

@app.get("/db-health")
def db_health():
    if test_connection():
        return {"status": "conectado", "database": "Supabase"}
    return {"status": "error", "message": "No se pudo conectar a la DB"}

@app.get("/postulaciones-demo")
def get_postulaciones(limit: int = Query(20, gt=0, le=100)):
    engine = get_engine()
    query = f"SELECT * FROM postulaciones_demo LIMIT {limit}"
    df = pd.read_sql(query, engine)
    return df.to_dict(orient="records")

@app.get("/postulaciones-demo/stats")
def get_stats():
    engine = get_engine()
    # Calculamos el total y el promedio directamente en SQL
    query = "SELECT COUNT(*) as total, AVG(puntaje) as promedio FROM postulaciones_demo"
    df = pd.read_sql(query, engine)
    
    return {
        "total_postulaciones": int(df['total'].iloc[0]),
        "puntaje_promedio": round(float(df['promedio'].iloc[0]), 2)
    }