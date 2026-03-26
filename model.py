import pandas as pd
from prophet import Prophet
from agmarknet_api import get_crop_data

def forecast_price(state, district, crop):
    records = get_crop_data(state, district, crop)

    if not records:
        return None

    df = pd.DataFrame(records)
    df = df.rename(columns={"arrival_date": "ds", "modal_price": "y"})
    df["ds"] = pd.to_datetime(df["ds"], errors="coerce")
    df["y"] = pd.to_numeric(df["y"], errors="coerce")
    df = df.dropna()

    if df.empty or len(df) < 10:
        return None

    model = Prophet()
    model.fit(df)

    future = model.make_future_dataframe(periods=7)
    forecast = model.predict(future)

    return int(forecast.iloc[-1]["yhat"])









