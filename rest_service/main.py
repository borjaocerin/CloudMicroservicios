# rest_service/main.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, Any
import os, sys
sys.path.append(os.path.abspath(".."))
from model_loader import predict_from_dict, FEATURE_COLUMNS

app = FastAPI(title="Telco Churn Predictor - REST")

class RowInput(BaseModel):
    __root__: Dict[str, Any]

@app.post("/predict")
def predict(payload: RowInput):
    row = payload.__root__
    try:
        result = predict_from_dict(row)
        return {"prediction": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/")
def root():
    return {"status": "ok", "features_expected": FEATURE_COLUMNS, "how_to":"POST JSON to /predict with the feature columns (exclude 'churn')"}
