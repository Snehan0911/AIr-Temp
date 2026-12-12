🌡️ Air Temperature Forecasting Using Time Series Analysis
📌 Business Case
The objective of this project is to develop a time-series forecasting model that predicts future monthly mean surface air temperatures using historical temperature records.

Surface air temperature refers to the temperature of the air near the Earth's surface. In this project, historical monthly mean temperature data from Changi Climate Station, Singapore is analyzed to understand its trend and seasonal behavior and forecast future values.
🎯 Project Objectives
- 📥 Load and understand historical monthly temperature data.
- 📊 Explore temperature trends and seasonal patterns.
- 🔍 Perform time-series analysis and check stationarity.
- 🧹 Prepare the data for forecasting.
- 🤖 Build and compare baseline and statistical forecasting models.
- ⚙️ Tune model parameters using validation data.
- 📏 Evaluate the selected model using unseen test data.
- 🔮 Forecast the next 12 months of mean air temperature.
📂 Dataset Details
The dataset is published by the National Environment Agency (NEA), Singapore.
Dataset Information	Details
Dataset	Monthly Mean Surface Air Temperature
Location	Changi Climate Station, Singapore
Total records	462
Total columns	2
Time period	January 1982 – June 2020
Target variable	mean_temp
Unit	Degrees Celsius (°C)


🧾 Dataset Features
Feature	Description
month	Month of observation in YYYY-MM format
mean_temp	Monthly mean air temperature in °C


The dataset CSV and its metadata file are available in the Data/ folder.
🛠️ Python Implementation
The project is implemented using Python and Jupyter Notebook.
1. 📥 Load Data and Understand the Basics
- Load the monthly temperature dataset using Pandas.
- Convert the month column into datetime format.
- Check the dataset shape, columns, data types, and missing values.
- Review descriptive statistics to understand the temperature values.
2. 📊 Exploratory Data Analysis (EDA)
- Visualize the historical monthly mean temperature.
- Explore long-term temperature trends.
- Analyze monthly and yearly seasonal patterns.
- Use time-series decomposition to study trend, seasonal, and residual components.
Observation:
- The historical temperature series contains recurring seasonal patterns.
- Time-series decomposition helps separate the trend, seasonal component, and residual variation.
3. 🔍 Time-Series Analysis
- Apply the Augmented Dickey-Fuller (ADF) test to check stationarity.
- Plot ACF (Autocorrelation Function) and PACF (Partial Autocorrelation Function).
- Use the analysis to understand temporal dependencies and guide model selection.
4. 🧹 Data Preprocessing
- Convert and sort the monthly observations chronologically.
- Prepare separate training, validation, and test datasets.
- Preserve chronological order while splitting the time series to avoid using future observations during model training.
5. 🤖 Model Creation
The following forecasting approaches are implemented and compared:
Model	Description
Naive Forecast	Uses the previous month's temperature as the next prediction.
Seasonal Naive Forecast	Uses the corresponding month from the previous year.
ARIMA	Models temporal relationships using autoregression, differencing, and moving averages.
SARIMA	Extends ARIMA by considering recurring seasonal patterns.


For monthly observations, the SARIMA seasonal period is set to 12, representing a yearly cycle.
6. ⚙️ Model Comparison and Tuning
- Compare model predictions using validation data.
- Evaluate candidate configurations using MAE and RMSE.
- Select the best-performing model based on validation RMSE.
Selected model: SARIMA

Selected parameters:
- ARIMA order: (1, 1, 0)
- Seasonal order: (1, 0, 1, 12)
7. 📏 Model Evaluation
The selected model is evaluated using the following metrics:
- MAE (Mean Absolute Error): Measures the average absolute difference between actual and predicted temperatures.
- RMSE (Root Mean Squared Error): Measures the square root of the average squared prediction errors.
Validation results:
Metric	Value
Validation MAE	0.3334
Validation RMSE	0.4322


Final test results:
Metric	Value
Test MAE	0.5157
Test RMSE	0.6291


Note: Values are rounded to four decimal places and are taken from the executed project notebook.
8. 🔮 Future Temperature Prediction
- Retrain the selected model using the available historical observations.
- Generate a forecast for the next 12 months.
- Include predicted mean temperature values and confidence interval bounds.
- Save the forecast results in future_temperature_forecast.csv.
The forecast output contains:
Column	Description
month	Forecast month
predicted_mean_temp	Predicted monthly mean temperature
lower_bound	Lower confidence interval
upper_bound	Upper confidence interval


📁 Project Structure
AIr-Temp/
│
├── Data/
│   ├── Copy of metadata-surface-air-temperature-monthly-mean.txt
│   └── surface-air-temperature-monthly-mean.csv
│
├── notebooks/
│   ├── 01_Data_Understanding.ipynb
│   └── 02_Data_Preprocessing.ipynb
│
├── outputs/
│   ├── final_model_evaluation.csv
│   ├── future_temperature_forecast.csv
│   ├── model_comparison.csv
│   └── model_tuning_results.csv
│
├── AirsurfTemp.ipynb
├── Loss.png
├── air_tempreture.h5
├── app.py
├── future_temperature_forecast.csv
├── requirements.txt
└── README.md
⚙️ Installation and Execution
1. Clone the repository
git clone https://github.com/Snehan0911/AIr-Temp.git
2. Open the project folder
cd AIr-Temp
3. Create a virtual environment (optional)
python -m venv venv
Windows:
venv\Scripts\activate
4. Install the required libraries
python -m pip install -r requirements.txt
5. Run the notebook
Open AirsurfTemp.ipynb using Jupyter Notebook or Visual Studio Code and run the cells in sequence.
⚠️ Challenges
- Understanding the business problem and time-series forecasting workflow.
- Identifying trend and seasonal patterns in historical temperature data.
- Preparing chronological training, validation, and test datasets.
- Selecting suitable ARIMA and SARIMA model parameters.
- Comparing forecasting models and evaluating their prediction errors.
🎓 Learning Outcomes
- Learned how to work with monthly time-series data.
- Understood trend, seasonality, stationarity, ACF, and PACF.
- Gained practical experience with ARIMA and SARIMA models.
- Learned model comparison, parameter tuning, and evaluation using MAE and RMSE.
- Practiced generating and saving future temperature forecasts.
🙏 Acknowledgements
The dataset used in this project is provided by the National Environment Agency (NEA), Singapore.
👩‍💻 Author
Sneha Nuchha

B.E. – Artificial Intelligence and Machine Learning
- 💻 GitHub: Snehan0911
- 📂 Project Repository: AIr-Temp
⭐ If you find this project useful, feel free to explore the notebooks and forecasting outputs.
