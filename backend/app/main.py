from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

import pandas as pd

from .models.model_loader import (
    model,
    scaler,
    feature_names,
    default_features
)


app = FastAPI(
    title="House Price Prediction API",
    description="API for predicting house prices using Machine Learning",
    version="1.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # Development only
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():

    return {
        "message": "House Price Prediction API is running"
    }


@app.post("/predict")
def predict_house_price(data: dict):

    # Keep unspecified features at their training-set medians.
    input_data = pd.DataFrame(
        [default_features.values],
        columns=default_features.index
    )

    values_to_update = {

        "OverallQual": data["OverallQual"],

        "YearBuilt": str(data["YearBuilt"]),

        "YearRemodAdd": str(data["YearRemodAdd"]),

        "TotalBsmtSF": data["TotalBsmtSF"],

        "GrLivArea": data["GrLivArea"],

        "1stFlrSF": data["FirstFloorArea"],

        "GarageArea": data["GarageArea"],

        "GarageCars": data["GarageCars"],

        "FullBath": data["FullBath"],

        "HalfBath": data["HalfBath"],

        "BedroomAbvGr": data["BedroomAbvGr"],

        "TotRmsAbvGrd": data["TotRmsAbvGrd"]
    }


    for feature, value in values_to_update.items():

        if feature in input_data.columns:

            input_data[feature] = value


    # Match the order used to train the model.
    input_data = input_data.reindex(
        columns=feature_names,
        fill_value=0
    )


    input_scaled = scaler.transform(input_data)


    prediction = model.predict(input_scaled)[0]


    return {
        "success": True,
        "predicted_price": float(prediction)
    }