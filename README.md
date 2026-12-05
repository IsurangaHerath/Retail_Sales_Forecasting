# Retail Sales Forecasting Using Machine Learning

A reproducible time-series forecasting pipeline comparing simple forecasting baselines with a Random Forest regression model. Built for educational and portfolio demonstration purposes.

## Project Goal
Analyze historical retail grocery sales, identify temporal patterns, and produce 14-day daily sales forecasts using chronological validation to prevent future-data leakage.

## Dataset Source
- **Competition:** [Kaggle — Store Sales — Time Series Forecasting](https://www.kaggle.com/competitions/store-sales-time-series-forecasting)
- **Files:** `train.csv`, `test.csv`, `stores.csv`, `transactions.csv`, `oil.csv`, `holidays_events.csv`
- **Target:** `sales`
- **Note:** The raw dataset is excluded from this repository due to Kaggle licensing. Follow the download instructions below to reproduce results.

## Setup (Reproduction Instructions)
1. Clone this repository:
   ```powershell
   git clone https://github.com/IsurangaHerath/Retail_Sales_Forecasting.git
   cd Retail_Sales_Forecasting
   ```
2. Create a virtual environment (recommended):
   ```powershell
   python -m venv venv
   venv\Scripts\Activate.ps1
   ```
3. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
4. Download the dataset from Kaggle (requires account and competition acceptance):
   - Visit: https://www.kaggle.com/competitions/store-sales-time-series-forecasting/data
   - Place downloaded files in `data/raw/` (see `docs/DATASET.md` for details)
5. Verify the dataset is readable:
   ```powershell
   python -m src.data_loader
   ```
6. Create the daily sales table:
   ```powershell
   python -m src.preprocessing
   ```
7. Run the tests:
   ```powershell
   python -m pytest
   ```
8. Open the notebooks in order (`jupyter lab`):
   `01_data_overview` → `02_eda` → `03_baselines` → `04_model`

## Repository Structure
```
Retail_Sales_Forecasting/
    README.md
    LICENSE
    requirements.txt
    data/
        raw/          downloaded Kaggle CSVs (not in git)
        processed/    daily_sales.csv
    notebooks/
        01_data_overview.ipynb
        02_eda.ipynb
        03_baselines.ipynb
        04_model.ipynb
    src/
        data_loader.py     load and check the raw CSVs
        preprocessing.py   build the daily sales table
        features.py        calendar and lag features
        evaluate.py        time split, MAE, RMSE
    tests/
    reports/
        figures/           saved charts
        baseline_results.csv
        model_results.csv
    models/                trained model (not in git)
    docs/
        DATASET.md
```

## Forecasting Approach (Overview)
- **Baselines:** Naive, seasonal-naive (7-day lag), moving average (7-day).
- **Machine Learning:** Random Forest regression with calendar, lag, and rolling-window features.
- **Validation:** Chronological train / validation / test split (no random shuffling).
- **Metrics:** MAE, RMSE.

## Results
Forecast of total daily sales for the last 14 days of the data
(2017-08-02 to 2017-08-15). Validation period: 2017-07-19 to 2017-08-01.

| Model | Validation MAE | Test MAE | Test RMSE |
|---|---|---|---|
| **Random Forest** | **49,839** | **57,895** | **74,062** |
| Seasonal naive (7 days) | 53,272 | 119,419 | 155,118 |
| Moving average (7 days) | 118,100 | 119,738 | 132,057 |
| Naive | 144,826 | 179,761 | 201,650 |

- Random Forest test MAE is about 52% lower than the best baseline.
- Most important feature: sales 14 days ago (`lag_14`), then `lag_28` and promotions.

### Key findings from EDA
- Average daily sales grew every year (about 385k in 2013 to 856k in 2017).
- Weekends are the busiest days; Thursday is the quietest.
- December has the highest sales; February the lowest.
- GROCERY I, BEVERAGES and PRODUCE make up about 64% of all sales.

![Forecast vs actual](reports/figures/forecast_vs_actual.png)
![Sales over time](reports/figures/sales_over_time.png)

## Current Status
- [x] Repository initialized
- [x] Directory structure and `.gitignore` set
- [x] Requirements documented
- [x] Dataset download instructions documented (`docs/DATASET.md`)
- [x] Dataset loading and schema-inspection tooling (`src/data_loader.py`) with tests
- [x] Real dataset downloaded and inspected (`notebooks/01_data_overview.ipynb`)
- [x] Data cleaning and EDA (`src/preprocessing.py`, `notebooks/02_eda.ipynb`)
- [x] Baseline forecasts (`notebooks/03_baselines.ipynb`)
- [x] Feature engineering and leakage tests (`src/features.py`)
- [x] Machine Learning model and evaluation (`notebooks/04_model.ipynb`)
- [x] Final documentation and results

## Limitations and Future Improvements
- The model forecasts total sales only, not each store or product family.
- The test period is only 14 days, so results come from a small sample.
- Oil prices and store transactions are not used yet; they could be added as features.
- Forecast horizon is fixed at 14 days; could be adjusted.
- Optional Streamlit dashboard could be added.

## License
MIT — see [LICENSE](LICENSE).

---
*This project is a learning portfolio piece. All results are based on verified data only; no fabricated metrics are reported.*
