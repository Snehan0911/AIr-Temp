<div align="center">🌡️ Air Temperature Forecasting
📈 Time Series Analysis & Machine Learning
<p>
  <b>Explore historical temperature patterns • Compare forecasting models • Predict future monthly temperatures</b>
</p><p>
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Time_Series-Forecasting-6C63FF?style=for-the-badge" alt="Time Series Forecasting">
  <img src="https://img.shields.io/badge/Status-Project-2EA44F?style=for-the-badge" alt="Project">
</p></div>📌 About the Project
This project analyzes historical monthly mean air temperature data from Changi Climate Station, Singapore, and applies time-series forecasting techniques to predict future monthly temperatures.

The complete workflow includes data understanding, exploratory data analysis (EDA), time-series analysis, preprocessing, model development, model comparison, hyperparameter tuning, and future forecasting.

📚 Dataset source: National Environment Agency (NEA), Singapore.
🎯 Project Objectives
<table>
  <tr><td>📥</td><td>Load and understand the historical temperature dataset.</td></tr>
  <tr><td>📊</td><td>Explore temperature trends and monthly seasonal patterns.</td></tr>
  <tr><td>🔍</td><td>Check time-series stationarity and autocorrelation.</td></tr>
  <tr><td>🧹</td><td>Prepare the data for time-series forecasting.</td></tr>
  <tr><td>🧪</td><td>Split observations chronologically into training, validation, and test sets.</td></tr>
  <tr><td>🤖</td><td>Build and compare baseline and statistical forecasting models.</td></tr>
  <tr><td>⚙️</td><td>Tune model parameters using validation performance.</td></tr>
  <tr><td>📏</td><td>Evaluate the selected model on unseen test data.</td></tr>
  <tr><td>🔮</td><td>Generate a 12-month temperature forecast with confidence intervals.</td></tr>
</table>📂 Dataset Details
📋 Item	📝 Description
Dataset	Monthly Mean Surface Air Temperature
Data source	National Environment Agency (NEA), Singapore
Weather station	Changi Climate Station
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

🛠️ Tools & Technologies
<div align="center">Tool / Library	Purpose
🐍 Python	Programming language
📓 Jupyter Notebook	Development environment
🧮 Pandas & NumPy	Data loading and manipulation
📈 Matplotlib	Data visualization
📉 Statsmodels	Time-series analysis and forecasting
📏 Scikit-learn	Forecast evaluation metrics


</div>🔬 Project Workflow
<ol>
  <li><b>📥 Data Loading & Understanding</b> — Load the CSV and inspect columns, data types, and summary statistics.</li>
  <li><b>📊 Exploratory Data Analysis (EDA)</b> — Visualize historical trends, monthly averages, and seasonal decomposition.</li>
  <li><b>🔍 Time-Series Analysis</b> — Apply the Augmented Dickey-Fuller (ADF) test and inspect ACF and PACF plots.</li>
  <li><b>🧹 Preprocessing</b> — Parse dates, sort observations, and create chronological training, validation, and test sets.</li>
  <li><b>📍 Baseline Forecasting</b> — Establish Naive and Seasonal Naive benchmarks.</li>
  <li><b>🤖 Statistical Modeling</b> — Train ARIMA and SARIMA models.</li>
  <li><b>⚙️ Model Comparison & Tuning</b> — Compare validation errors and search candidate model parameters.</li>
  <li><b>📏 Final Evaluation</b> — Retrain the selected configuration on training plus validation data and evaluate it on the held-out test set.</li>
  <li><b>🔮 Future Forecasting</b> — Refit the selected configuration using all available historical observations and forecast the next 12 months.</li>
</ol>🤖 Forecasting Models
Model	Description
📍 Naive Forecast	Uses the previous month's observed temperature as the next prediction.
📅 Seasonal Naive Forecast	Uses the corresponding month from the previous year as the prediction.
📈 ARIMA	AutoRegressive Integrated Moving Average; models temporal relationships in the series.
🌦️ SARIMA	Seasonal ARIMA; extends ARIMA to account for recurring seasonal patterns.


📌 For monthly data, the SARIMA seasonal period is set to 12, representing a yearly cycle.
📏 Evaluation Metrics
The forecasting models are evaluated using the following metrics:
Metric	Full form	What it measures
🎯 MAE	Mean Absolute Error	Average absolute difference between actual and predicted temperatures.
📐 RMSE	Root Mean Squared Error	Square root of the average squared prediction error; larger errors have a greater effect.


🏆 The best candidate is selected using validation RMSE. Its final performance is then measured on the separate test set.
⚠️ Add the actual validation and test metrics from the notebook before publishing. No performance values are assumed in this README.

🔮 Forecast Output
The notebook generates a 12-month forecast after the last month in the historical dataset.
📄 Forecast table fields
Field	Description
month	Forecast month
predicted_mean_temp	Predicted monthly mean temperature
lower_bound	Lower confidence interval
upper_bound	Upper confidence interval


📊 A forecast chart displays historical temperatures, forecast values, and the confidence interval.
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
⚙️ Setup & Run
1️⃣ Clone the repository
Replace the placeholder with your GitHub repository URL:
git clone YOUR_GITHUB_REPOSITORY_URL
2️⃣ Open the project folder
cd "AIr Temp"
3️⃣ Create and activate a virtual environment (optional)
🪟 Windows PowerShell:
python -m venv venv
.\venv\Scripts\Activate.ps1
4️⃣ Install dependencies
python -m pip install -r requirements.txt
If you have not prepared requirements.txt, install the libraries used in the notebook:
python -m pip install pandas numpy matplotlib scikit-learn statsmodels jupyter
5️⃣ Open the main notebook
Open AirsurfTemp.ipynb in VS Code or Jupyter Notebook, select the project virtual environment as the kernel, and run the cells from top to bottom.
📌 Keep the Data/ folder alongside the notebook's project folder so the dataset path used by the notebook can be found.

🏆 Results to Add Before Publishing
Fill in these values using the actual output from AirsurfTemp.ipynb:
Result	Your value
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
<div align="center">Sneha Nuchha
🎓 B.E. – Artificial Intelligence and Machine Learning | 2025 Graduate
<a href="https://www.linkedin.com/in/sneha-nuchha0911/">
  <img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn">
</a>
<a href="https://github.com/Snehan0911">
  <img src="https://img.shields.io/badge/GitHub-Visit-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub">
</a></div>🙏 Acknowledgements
Special thanks to the National Environment Agency (NEA), Singapore, for providing the monthly mean surface air temperature dataset used in this project.
<div align="center">⭐ If you find this project useful, please explore the notebook and its forecasting outputs!
Made with ❤️ using Python
</div>
