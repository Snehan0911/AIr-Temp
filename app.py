import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.tsa.statespace.sarimax import SARIMAX

st.set_page_config(
    page_title="Air Temperature Forecasting",
    page_icon="🌡️",
    layout="wide"
)

st.title("🌡️ Air Temperature Forecasting")
st.write("Monthly Mean Air Temperature Prediction")

# Load dataset
df = pd.read_csv(
    "Data/surface-air-temperature-monthly-mean.csv"
)

df['month'] = pd.to_datetime(df['month'], format='%Y-%m')
df = df.sort_values('month').set_index('month')

ts = df['mean_temp'].astype(float)

# Load selected model configuration
# Replace these values with your actual best_model output.
model_name = "ARIMA"
order = (1, 0, 1)
seasonal_order = (1, 0, 1, 12)

# Train model on available historical data
if model_name == "ARIMA":
    model = ARIMA(ts, order=order)
    fitted_model = model.fit()
else:
    model = SARIMAX(
        ts,
        order=order,
        seasonal_order=seasonal_order,
        enforce_stationarity=False,
        enforce_invertibility=False
    )
    fitted_model = model.fit(disp=False)

st.subheader("Historical Temperature")

st.line_chart(ts)

months = st.slider(
    "Select forecast period (months)",
    min_value=1,
    max_value=24,
    value=12
)

if st.button("Generate Forecast"):
    forecast = fitted_model.get_forecast(steps=months)

    forecast_values = forecast.predicted_mean
    confidence = forecast.conf_int()

    future_dates = pd.date_range(
        start=ts.index[-1] + pd.DateOffset(months=1),
        periods=months,
        freq='MS'
    )

    forecast_df = pd.DataFrame({
        "Month": future_dates,
        "Predicted Temperature (°C)": forecast_values.values,
        "Lower Bound": confidence.iloc[:, 0].values,
        "Upper Bound": confidence.iloc[:, 1].values
    })

    st.subheader("Forecast Results")
    st.dataframe(forecast_df, use_container_width=True)

    fig, ax = plt.subplots(figsize=(12, 5))

    ax.plot(ts.index, ts, label="Historical")
    ax.plot(
        future_dates,
        forecast_values.values,
        marker="o",
        label="Forecast"
    )

    ax.fill_between(
        future_dates,
        confidence.iloc[:, 0].values,
        confidence.iloc[:, 1].values,
        alpha=0.2,
        label="Confidence Interval"
    )

    ax.set_xlabel("Month")
    ax.set_ylabel("Temperature (°C)")
    ax.set_title("Monthly Air Temperature Forecast")
    ax.legend()
    ax.grid(True)

    st.pyplot(fig)

    st.download_button(
        "Download Forecast CSV",
        data=forecast_df.to_csv(index=False),
        file_name="future_temperature_forecast.csv",
        mime="text/csv"
    )