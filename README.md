# 🌡️ AI Project on Surface Air Temperature – Monthly Mean

## 📌 Business Case

Based on the historical monthly mean surface air temperature, analyze past temperature patterns and predict future monthly temperatures using Time Series Analysis.

## 🎯 Project Objectives
- Understand historical temperature data.
- Analyze temperature trends and seasonal patterns.
- Perform data preprocessing.
- Build time-series forecasting models.
- Compare model performance.
- Predict future monthly temperatures.

## 📂 Dataset Information
- Dataset: Monthly Mean Surface Air Temperature
- Source: National Environment Agency (NEA), Singapore
- Location: Changi Climate Station
- Records: 462
- Period: January 1982 – June 2020
- Target Variable: `mean_temp`

## 🛠️ Python Implementation

### 📥 Data Loading
- Load the dataset.
- Check the shape and data types.
- Identify missing values.
- Understand the basic statistics.

### 📊 Exploratory Data Analysis
- Visualize historical temperature trends.
- Analyze seasonal patterns.
- Perform time-series decomposition.
- Identify trend, seasonal, and residual components.

### 🔍 Time-Series Analysis
- Perform the Augmented Dickey-Fuller test.
- Analyze ACF and PACF plots.
- Check stationarity.

### 🧹 Data Preprocessing
- Convert the month column into datetime format.
- Sort the dataset chronologically.
- Split data into training, validation, and testing sets.

## 🤖 Model Creation

Implement and compare the following forecasting models:

1. Naive Forecast
2. Seasonal Naive Forecast
3. ARIMA
4. SARIMA

### ⚙️ Model Training
- Train forecasting models.
- Perform parameter tuning.
- Compare validation performance.
- Select the best-performing model.

### 📈 Model Evaluation
Evaluate models using:
- MAE – Mean Absolute Error
- RMSE – Root Mean Squared Error

### 🔮 Future Prediction
- Generate a 12-month temperature forecast.
- Calculate confidence intervals.
- Visualize historical and predicted temperatures.
- Save forecast results as CSV.

## 📁 Project Structure

```text
AIr-Temp/
├── Data/
├── notebooks/
├── outputs/
├── AirsurfTemp.ipynb
├── app.py
├── requirements.txt
└── README.md
```

## ⚠️ Challenges
- Understanding time-series forecasting.
- Identifying seasonal patterns.
- Selecting suitable forecasting models.
- Tuning model parameters.
- Improving prediction accuracy.

## 🎓 Learning Outcomes
- Learned time-series data analysis.
- Understood ARIMA and SARIMA models.
- Practiced data preprocessing and visualization.
- Learned model evaluation using MAE and RMSE.
- Gained experience in future temperature forecasting.

## 🙏 Acknowledgements

National Environment Agency (NEA), Singapore.

## 👩‍💻 Author

**Sneha Nuchha**

GitHub: https://github.com/Snehan0911

Project: https://github.com/Snehan0911/AIr-Temp

---

⭐ If you find this project useful, explore the repository and its forecasting results.
