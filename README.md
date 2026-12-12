🌡️ Air Temperature Forecasting Using Time Series Analysis
<p align="center">
  <strong>📊 Explore historical temperature patterns · 🤖 Compare forecasting models · 🔮 Predict future monthly temperatures</strong>
</p>📌 Table of Contents
- 🚀 About the Project
- 🎯 Project Objectives
- 📂 Dataset Details
- 🛠️ Tools and Technologies
- 🔬 Project Workflow
- 🤖 Forecasting Models
- 📏 Evaluation Metrics
- 🔮 Forecast Output
- 🗂️ Repository Structure
- ⚙️ Setup and Run
- 🏆 Results
- 🌱 Future Enhancements
- 👩‍💻 Author
- 🙏 Acknowledgements
🚀 About the Project
This project analyzes historical monthly mean air temperature data from Changi Climate Station, Singapore, and uses time-series forecasting techniques to predict future monthly temperatures.

The project workflow includes data understanding, exploratory data analysis (EDA), time-series analysis, preprocessing, model development, model comparison, hyperparameter tuning, and future forecasting.

📚 Dataset source: National Environment Agency (NEA), Singapore.
🎯 Project Objectives
	Objective
📥	Load and understand the historical temperature dataset.
📊	Explore temperature trends and monthly seasonal patterns.
🔍	Check time-series stationarity and autocorrelation.
🧹	Prepare the data for time-series forecasting.
🧪	Split observations chronologically into training, validation, and test sets.
🤖	Build and compare baseline and statistical forecasting models.
⚙️	Tune model parameters using validation performance.
📏	Evaluate the selected model on unseen test data.
🔮	Generate a 12-month temperature forecast with confidence intervals.


📂 Dataset Details
Dataset Information	Description
Dataset	Monthly Mean Surface Air Temperature
Data source	National Environment Agency (NEA), Singapore
Station	Changi Climate Station
Number of records	462
Number of columns	2
Historical period	January 1982 – June 2020
Target variable	mean_temp
Temperature unit	Degrees Celsius (°C)


🧾 Dataset Columns
Column	Description
month	Month of observation in YYYY-MM format
mean_temp	Monthly mean air temperature in °C


💡 The CSV dataset and metadata text file are stored in the Data/ folder.

🛠️ Tools and Technologies
Technology	Purpose
🐍 Python	Programming language
📓 Jupyter Notebook	Development environment
🧮 Pandas and NumPy	Data loading and manipulation
📈 Matplotlib	Data visualization
📉 Statsmodels	Time-series analysis and forecasting
📏 Scikit-learn	Forecast evaluation metrics


🔬 Project Workflow
1. 📥 Data Loading and Understanding – Load the CSV and inspect columns, data types, and summary statistics.
2. 📊 Exploratory Data Analysis (EDA) – Visualize the historical trend, monthly averages, and seasonal decomposition.
3. 🔍 Time-Series Analysis – Apply the Augmented Dickey-Fuller (ADF) test and inspect ACF and PACF plots.
4. 🧹 Preprocessing – Parse dates, sort observations, and create chronological training, validation, and test sets.
5. 📍 Baseline Forecasting – Establish Naive and Seasonal Naive benchmarks.
6. 🤖 Statistical Modeling – Train ARIMA and SARIMA models.
7. ⚙️ Model Comparison and Tuning – Compare validation errors and search candidate model parameters.
8. 📏 Final Evaluation – Retrain the selected configuration on training plus validation data and evaluate it on the held-out test set.
9. 🔮 Future Forecasting – Refit the selected configuration using all available historical observations and forecast the next 12 months.
🤖 Forecasting Models
Model	Description
📍 Naive Forecast	Uses the previous month's observed temperature as the next prediction.
📅 Seasonal Naive Forecast	Uses the corresponding month from the previous year as the prediction.
📈 ARIMA	AutoRegressive Integrated Moving Average; models temporal relationships in the series.
🌦️ SARIMA	Seasonal ARIMA; extends ARIMA to account for recurring seasonal patterns.


📌 For monthly data, the SARIMA seasonal period is set to 12, representing a yearly cycle.
📏 Evaluation Metrics
The models are evaluated using the following metrics:
Metric	Full Form	Description
🎯 MAE	Mean Absolute Error	Average absolute difference between actual and predicted temperatures.
📐 RMSE	Root Mean Squared Error	Square root of the average squared prediction error; larger errors have a greater effect.


🏆 The best candidate is selected using validation RMSE. Its final performance is then measured on the separate test set.
📌 Add your actual validation and test metrics from the notebook before publishing. No performance values are assumed in this README.

🔮 Forecast Output
The notebook generates a 12-month forecast after the last month in the historical dataset.
📄 Forecast Table Fields
Field	Description
month	Forecast month
predicted_mean_temp	Predicted monthly mean temperature
lower_bound	Lower confidence interval
upper_bound	Upper confidence interval


📊 A chart displays historical temperatures, forecast values, and the confidence interval.
🗂️ Repository Structure
AIr Temp/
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
├── venv/                              # Local virtual environment (not for Git)
├── .gitignore
├── air_temperature.h5
├── AirsurfTemp.ipynb                  # Main project notebook
├── app.py                             # Existing app file; optional for notebook workflow
├── future_temperature_forecast.csv    # Forecast output copy
├── Loss.png
├── PRAICP-1003-AirTempTS...            # Project brief (filename abbreviated in folder view)
├── requirements.txt
└── README.md
⚙️ Setup and Run
1️⃣ Clone the Repository
Replace the placeholder with your GitHub repository URL:
git clone YOUR_GITHUB_REPOSITORY_URL
2️⃣ Open the Project Folder
cd "AIr Temp"
3️⃣ Create and Activate a Virtual Environment (Optional)
🪟 Windows PowerShell:
python -m venv venv
.\venv\Scripts\Activate.ps1
4️⃣ Install Dependencies
python -m pip install -r requirements.txt
If you have not prepared requirements.txt, install the libraries used in the notebook:
python -m pip install pandas numpy matplotlib scikit-learn statsmodels jupyter
5️⃣ Open the Main Notebook
Open AirsurfTemp.ipynb in VS Code or Jupyter Notebook, select the project virtual environment as the kernel, and run the cells from top to bottom.
📌 Keep the Data/ folder alongside the notebook's project folder so the dataset path used by the notebook can be found.

🏆 Results to Add Before Publishing
Fill in these values using the actual output from AirsurfTemp.ipynb:
Result	Your Value
🥇 Best model	Add selected model
Validation MAE	Add actual value
Validation RMSE	Add actual value
Test MAE	Add actual value
Test RMSE	Add actual value


🌱 Possible Future Enhancements
- 🔎 Compare additional time-series forecasting methods.
- 🧪 Investigate alternative seasonal model configurations.
- 📆 Evaluate forecast performance over different validation periods.
- 🖥️ Add an interactive interface if required.
👩‍💻 Author
Sneha Nuchha
🎓 B.E. – Artificial Intelligence and Machine Learning | 2025 Graduate
- 💼 LinkedIn: sneha-nuchha0911
- 🐙 GitHub: Snehan0911
🙏 Acknowledgements
Dataset source: National Environment Agency (NEA), Singapore.
<div align="center">⭐ If you find this project useful, feel free to explore the notebook and its forecasting outputs!
</div>
