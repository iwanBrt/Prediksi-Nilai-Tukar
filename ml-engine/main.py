from fastapi import FastAPI
import pandas as pd
import numpy as np

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Engine SSA-LSTM Aktif"}

@app.post("/predict")
def predict_exchange_rate(pair: str = "XAUUSD"):
    # Nantinya proses SSA dan prediksi LSTM dipanggil di sini
    # Contoh output dummy
    return {
        "pair": pair,
        "predicted_value": 2350.50, # Nilai dummy
        "status": "success"
    }