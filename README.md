# Demand Forecasting System

## **Description**

The Demand Forecasting System predicts product demand using historical sales data. It provides **automatic forecasts**, **stock alerts**, and an **interactive dashboard**, helping businesses optimize inventory, prevent stockouts, and make **data-driven decisions** efficiently.

---

## **Features**

* Automatic demand prediction based on historical sales data.
* Stock alerts when forecast exceeds inventory levels.
* Interactive dashboard with tables and charts.
* Lightweight testing with a small dataset.
* Export predictions to CSV for reporting.

---

## **Technologies Used**

| Category         | Technology/Library         | Purpose                               |
| ---------------- | -------------------------- | ------------------------------------- |
| Backend & Data   | Python, Pandas             | Data loading, cleaning, preprocessing |
| Machine Learning | Scikit-learn, RandomForest | Training models, generating forecasts |
| Dashboard        | Streamlit                  | Interactive web dashboard             |
| Alerts           | Python functions           | Stock alert generation                |
| Deployment       | Docker, Docker Compose     | Containerized deployment              |
| Version Control  | GitHub                     | Source code management                |

---

## **Project Structure**

```
demand-forecast/
├─ app/
│  ├─ __init__.py
│  ├─ main.py          # Main dashboard & workflow
│  ├─ preprocessing.py # Data cleaning & feature engineering
│  ├─ model.py         # ML training & prediction
│  ├─ alerts.py        # Stock alert system
│  └─ utils.py         # Helper functions
├─ data/
│  └─ historical_sales.csv  # Sample dataset
├─ reports/
│  └─ predictions.csv       # Forecast output
├─ Dockerfile
├─ docker-compose.yml
├─ requirements.txt
├─ README.md
└─ .gitignore
```

---

## **Installation**

### **1. Clone the repository**

```bash
git clone https://github.com/yourusername/demand-forecast.git
cd demand-forecast
```

### **2. Using Docker (Recommended)**

Build and run the container:

```bash
docker-compose build
docker-compose up
```

Access the dashboard at [http://localhost:8501](http://localhost:8501)

### **3. Without Docker (Python only)**

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the dashboard:

```bash
streamlit run app/main.py
```

---

## **Usage**

1. Load your dataset (`data/historical_sales.csv`).
2. Click **“Train Model”** to train the Random Forest model.
3. Click **“Generate Forecasts”** to get predictions.
4. Check **stock alerts** and export forecasts to `reports/predictions.csv`.

---

## **How It Works**

1. **Data Preprocessing (`preprocessing.py`)**

   * Cleans missing values.
   * Creates time-based features: day, month, weekday.

2. **Model Training (`model.py`)**

   * Random Forest trained on historical sales features.
   * Predicts product demand for each date.

3. **Alerts (`alerts.py`)**

   * Compares forecast with stock levels.
   * Generates warnings if stock may be insufficient.

4. **Dashboard (`main.py`)**

   * Interactive interface with Streamlit.
   * Displays data, predictions, and alerts.

5. **Export Predictions (`utils.py`)**

   * Saves predictions to CSV for reporting or further analysis.

---

## **Docker Integration**

* Dockerfile builds a container with all dependencies.
* Docker Compose maps ports (`8501`) and mounts `data` and `reports` volumes.
* Makes deployment easy on any system without Python setup.

---

## **Dataset Format**

`historical_sales.csv` example:

| date       | product_id | category | quantity_sold | stock_level |
| ---------- | ---------- | -------- | ------------- | ----------- |
| 2025-01-01 | P001       | Sneakers | 10            | 15          |
| 2025-01-02 | P001       | Sneakers | 8             | 12          |
| 2025-01-01 | P002       | Jacket   | 5             | 8           |

---

## **Future Improvements**

* Add **email or Slack notifications** for stock alerts.
* Integrate **more advanced ML models** (XGBoost, ARIMA).
* Include **multi-product dashboards** with filters.
* Add **historical performance metrics** and visualization.

---

## **License**

MIT License.

---
