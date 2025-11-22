# model_loader.py
import glob
import joblib
import pandas as pd
import os
from typing import Dict, Any
import numpy as np
# Lista de columnas que me diste (todas excepto churn)
FEATURE_COLUMNS = [
 "Age",
 "Avg Monthly GB Download",
 "Avg Monthly Long Distance Charges",
 "City",
 "CLTV",
 "Contract",
 "Country",
 "Customer ID",
 "Customer Status",
 "Dependents",
 "Device Protection Plan",
 "Gender",
 "Internet Service",
 "Internet Type",
 "Lat Long",
 "Latitude",
 "Longitude",
 "Married",
 "Monthly Charge",
 "Multiple Lines",
 "Number of Dependents",
 "Number of Referrals",
 "Offer",
 "Online Backup",
 "Online Security",
 "Paperless Billing",
 "Partner",
 "Payment Method",
 "Phone Service",
 "Population",
 "Premium Tech Support",
 "Quarter",
 "Referred a Friend",
 "Satisfaction Score",
 "Senior Citizen",
 "State",
 "Streaming Movies",
 "Streaming Music",
 "Streaming TV",
 "Tenure in Months",
 "Total Charges",
 "Total Extra Data Charges",
 "Total Long Distance Charges",
 "Total Refunds",
 "Total Revenue",
 "Under 30",
 "Unlimited Data",
 "Zip Code"
]

# Cargar archivo .pkl: busca primero uno en la carpeta actual
MODEL_PATHS = glob.glob("telco_churn_model.pkl")
if not MODEL_PATHS:
    raise FileNotFoundError("No se encontró ningún archivo .pkl en la raíz del proyecto. Coloca tu modelo (ej. telco_churn_model.pkl) en la carpeta del proyecto.")
MODEL_FILE = MODEL_PATHS[0]
print("Cargando modelo:", MODEL_FILE)
model = joblib.load(MODEL_FILE)

def _ensure_columns(df: pd.DataFrame) -> pd.DataFrame:
    # Añadir columnas faltantes con NaN para que el pipeline no falle.
    for col in FEATURE_COLUMNS:
        if col not in df.columns:
            df[col] = np.nan
    # reorder to FEATURE_COLUMNS
    return df[FEATURE_COLUMNS]

def predict_from_dict(row: Dict[str, Any]) -> Dict[str, Any]:
    """
    row: dict con todas (o algunas) de las columnas listadas en FEATURE_COLUMNS. 
         Si faltan columnas, se rellenan con NaN.
    Devuelve: {"label": "Churn"/"No Churn", "prob": float|None}
    """
    df = pd.DataFrame([row])
    # eliminar target si se incluye por error
    if 'churn' in df.columns:
        df = df.drop(columns=['churn'])
    df = _ensure_columns(df)
    try:
        # Si el modelo es pipeline y maneja datos categóricos, debe aceptar DataFrame
        if hasattr(model, "predict_proba"):
            probs = model.predict_proba(df)
            # intentar tomar la probabilidad de la clase positiva (índice 1)
            pos_prob = probs[:, 1] if probs.shape[1] > 1 else probs[:, 0]
            pred = model.predict(df)
            label = "Churn" if (pred[0] == 1 or str(pred[0]).lower() in ("yes","true","churn","churned")) else "No Churn"
            return {"label": label, "prob": float(pos_prob[0])}
        else:
            pred = model.predict(df)
            label = "Churn" if (pred[0] == 1 or str(pred[0]).lower() in ("yes","true","churn","churned")) else "No Churn"
            return {"label": label, "prob": None}
    except Exception as e:
        raise RuntimeError(f"Error en la predicción: {e}")
