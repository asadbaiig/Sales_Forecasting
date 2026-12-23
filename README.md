# Sales Forecasting: 2026 demand by country and product

Monthly sales forecasting for 37 country × SKU series, using nine years of history (2017–2025) to forecast every month of 2026.

## Approach

For each country × SKU series, the notebook fits three models and keeps the one that does best on held-out months:

- **Prophet**: trend and yearly seasonality, with uncertainty intervals
- **SARIMA**: seasonal ARIMA, with orders found by `auto_arima`
- **Holt-Winters (ETS)**: exponential smoothing with trend and seasonality

Models are compared on MAPE and RMSE. Across the 37 series, 15 use SARIMA, 12 use ETS and 10 use Prophet.

## Results

- 2026 forecast for all 37 series, month by month
- Median MAPE of 33.6%. The most stable series come in under 20%, and the sparse, low-volume ones are much harder to forecast.
- Year-over-year growth (2025 vs 2026) and a monthly monitoring template that compares the forecast against actual sales as they arrive
- CSV exports ready to load into Power BI

## Repository

| Path | What it holds |
| --- | --- |
| `2017_2025_Historical_Results/` | Exploratory analysis, model selection and back-testing (`Sales_Forecasting_Model.ipynb`) |
| `2026_Forecast_Results/` | The 2026 forecast, accuracy summary, growth analysis and monitoring template (`Sales_Forecasting_2026.ipynb`) |
| `linkedin_graphs_v2.py`, `linkedin_output/` | Charts for sharing publicly. These redraw the forecast style with **synthetic, anonymised data**, not client figures, and their shaded band is illustrative rather than a computed confidence interval. |

## Stack

Python, Pandas, NumPy, statsmodels, pmdarima, Prophet, scikit-learn, Matplotlib, Seaborn, Jupyter
