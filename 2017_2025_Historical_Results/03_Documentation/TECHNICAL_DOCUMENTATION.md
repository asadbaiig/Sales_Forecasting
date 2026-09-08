# Sales Forecasting Model - Complete Technical Documentation
## Phase I Implementation Guide

**Date Created:** February 28, 2026
**Project:** Country × SKU Level Sales Forecasting (63 Models)
**Data Period:** 2017–2025 (9 years)
**Forecast Horizon:** 12 months (2025)

---

## 📋 Table of Contents
1. Executive Summary
2. Data Specifications
3. Model Architecture
4. Model Parameters & Tuning
5. Training & Validation Strategy
6. Output Specifications
7. Deployment Options
8. Quality Assurance Checklist

---

## 1. Executive Summary

### Objective
Build automated, scalable forecasting models at the Country × SKU level (63 combinations) using 9 years of historical sales data (2017–2025) to predict monthly demand for 2025.

### Approach
**Hybrid Ensemble Strategy:**
- Train 3 independent model types per Country × SKU combination
- Compare Prophet, SARIMA, and Holt-Winters (ETS)
- Select best model for each series based on MAPE (Mean Absolute Percentage Error)
- Handle COVID structural break (2020–2021) intelligently without data deletion
- Generate 12–18 month forecasts with 95% confidence intervals

### Expected Outcomes
- ✅ 63 validated forecasting models
- ✅ MAPE accuracy for each model (target: < 20%)
- ✅ Forecast table ready for Power BI
- ✅ Growth trend analysis (2024 vs 2025)
- ✅ Confidence intervals for risk assessment

---

## 2. Data Specifications

### Input Data
**File:** `Overall_Total_Sales (1).xlsx`
**Format:** Aggregated monthly sales data

| Column | Type | Description |
|--------|------|-------------|
| Calendar[Year] | Integer | 2017–2025 |
| Calendar[MonthNo] | Integer | 1–12 (month of year) |
| Calendar[Quarter] | String | Q1, Q2, Q3, Q4 |
| Calendar[Month] | String | Jan, Feb, ..., Dec |
| Net Qty | Float | Sales quantity (target variable) |
| Country | String | 9 countries (DK, IN, KH, LH, LO, OP, OT, QE, SR) |
| SKU | String | 7 SKUs (Best_39, Met_23, Rest_40, Sit_59, Vish_82, Vouch_34, Young_75) |
| Brand | String | Brand name (derived from SKU) |
| Nuclei | String | Customer segment (Group 1, Group 2) |

### Data Quality
- **Total Records:** 3,394 rows
- **Missing Values:** 121 null Net Qty (removed per requirements)
- **Data After Cleaning:** 3,273 rows
- **Country × SKU Combinations:** 63 (9 countries × 7 SKUs)
- **Date Range:** 2017-01-01 to 2025-12-31
- **Series Length:** Min 24 months, Max 108 months per combination

### Data Preparation Pipeline
1. **Create Date Column:** Combine Year + MonthNo into YYYY-MM-01 format
2. **Remove Nulls:** Delete rows with null Net Qty (no interpolation)
3. **Aggregate:** Group by (Date, Country, SKU) → Sum(Net Qty)
4. **Filter:** Remove series with < 24 months of data
5. **Sort:** By Country, SKU, and Date (ascending)

---

## 3. Model Architecture

### 3.1 Model Overview

| Model | Library | Best For | Complexity | Interpretability |
|-------|---------|----------|-----------|-----------------|
| **Prophet** | `python-prophet` | Trend shifts, holidays, structural breaks | Medium | ⭐⭐⭐⭐⭐ |
| **SARIMA** | `statsmodels` | Strong seasonality, statistical rigor | High | ⭐⭐⭐⭐ |
| **ETS** | `statsmodels.holtwinters` | Stable seasonal patterns | Low | ⭐⭐⭐ |

### 3.2 Why Three Models?

1. **Robustness:** Reduces risk of single-model failure
2. **Benchmarking:** Validates forecast reliability
3. **Flexibility:** Different series respond differently to models
4. **Selection:** Choose best per series based on MAPE

### 3.3 Model Selection Criterion
**Primary Metric:** MAPE (Mean Absolute Percentage Error)
- Lower MAPE = Better model
- Threshold for review: MAPE > 30%
- Final selection: Lowest MAPE per Country × SKU

---

## 4. Model Parameters & Tuning

### 4.1 Prophet Model

**Primary Recommendation** for this project

#### Parameters
```python
Prophet(
    yearly_seasonality=True,           # 12-month seasonality
    seasonality_mode='additive',       # or 'multiplicative' (auto-selected)
    seasonality_prior_scale=10,        # Strength of seasonality
    changepoint_prior_scale=0.1–0.3,   # Trend flexibility (COVID handling)
    interval_width=0.95,               # 95% confidence interval
    daily_seasonality=False,           # No daily patterns
    weekly_seasonality=False           # No weekly patterns
)
```

#### Why Prophet for This Project
✅ **Automatically detects structural breaks** (COVID without manual coding)
✅ **Handles missing values gracefully**
✅ **Interpretable to business stakeholders**
✅ **Robust to trend shifts and level changes**
✅ **No stationarity testing required**
✅ **Built-in confidence intervals**

#### Hyperparameter Tuning Strategy
- `changepoint_prior_scale`: Higher = more flexible trend
  - **Default:** 0.05
  - **For COVID:** 0.1–0.3 (allows bigger shifts)
  - **Conservative:** 0.001
  
- `seasonality_mode`: 
  - **'additive'** if patterns are stable over time
  - **'multiplicative'** if patterns grow with level

#### Output
- `yhat`: Point forecast
- `yhat_lower` / `yhat_upper`: 95% confidence bounds
- `trend`: Underlying growth component
- `seasonal`: Seasonal component

---

### 4.2 SARIMA Model

**For Series with Strong Seasonality**

#### Parameters
```python
SARIMAX(
    order=(p, d, q),              # Non-seasonal (auto-detected)
    seasonal_order=(P, D, Q, 12),  # Seasonal with m=12
    enforce_stationarity=False,    # Allows non-stationary
    enforce_invertibility=False    # Flexibility
)
```

#### Auto-ARIMA Configuration
```python
auto_arima(
    seasonal=True,
    m=12,                    # 12-month seasonality
    max_p=2, max_q=2,       # Non-seasonal limits
    max_P=2, max_Q=2,       # Seasonal limits
    max_d=2, max_D=1,       # Differencing limits
    stepwise=True,          # Fast grid search
    trace=False
)
```

#### Interpretation of (p, d, q) × (P, D, Q, 12)
- **p:** Non-seasonal AR order (past values influence)
- **d:** Non-seasonal differencing (trend removal)
- **q:** Non-seasonal MA order (past errors influence)
- **P, D, Q:** Same but for 12-month seasonality

#### Example
`(1,1,1)×(1,1,1,12)` means:
- 1 previous value + 1 previous error (trend adjusted monthly)
- 1 seasonal lag + 1 seasonal error (adjusted yearly)

---

### 4.3 Holt-Winters (ETS) Model

**Simple, Fast Baseline**

#### Parameters
```python
ExponentialSmoothing(
    trend='add' or 'mul',           # Trend component
    seasonal='add' or 'mul',        # Seasonal component
    seasonal_periods=12,             # 12-month seasonality
    initialization_method='estimated'
)
```

#### Configuration Selection
4 combinations per series:
1. **'add'-'add':** Stable seasonality with additive trend
2. **'add'-'mul':** Growing seasonality with additive trend
3. **'mul'-'add':** Growing trend with additive seasonality
4. **'mul'-'mul':** Growing trend and seasonality

**Selection:** Fit all 4, choose lowest MAPE on test set

---

## 5. Training & Validation Strategy

### 5.1 Train-Test Split
```
Data: 2017-01-01 to 2025-12-31

Phase 1 - Initial Training & Testing:
├── Training:   2017-01-01 to 2023-12-31  (84 months)
├── Testing:    2024-01-01 to 2024-12-31  (12 months)
└── Purpose:    Validate model accuracy (calculate MAPE)

Phase 2 - Final Model Retraining:
├── Training:   2017-01-01 to 2024-12-31  (96 months)
└── Purpose:    Generate final 2025 forecasts

Forecast:      2025-01-01 to 2025-12-31  (12 months ahead)
```

### 5.2 Rolling Validation Concept
For robustness, can implement:
- Train 2017–2022 → Test 2023 (MAPE₁)
- Train 2017–2023 → Test 2024 (MAPE₂)
- Average MAPE = (MAPE₁ + MAPE₂) / 2

This measures consistency across different periods.

### 5.3 Model Evaluation Metrics

#### MAPE (Primary Metric)
```
MAPE = (1/n) × Σ |Actual - Forecast| / |Actual| × 100%
```
- **Good:** < 10%
- **Acceptable:** 10–20%
- **Poor:** > 20% (flag for review)

#### RMSE (Secondary Metric)
```
RMSE = √[(1/n) × Σ(Actual - Forecast)²]
```
- Penalizes large errors
- Same unit as sales quantity

#### MAE (Interpretable Metric)
```
MAE = (1/n) × Σ |Actual - Forecast|
```
- Average absolute error
- Easy to explain to business

### 5.4 Model Selection Logic
```python
# For each Country × SKU combination:
1. Fit Prophet with MAPE_Prophet
2. Fit SARIMA with MAPE_SARIMA
3. Fit ETS with MAPE_ETS
4. Select: argmin(MAPE_Prophet, MAPE_SARIMA, MAPE_ETS)
5. Store selected model and metrics
```

---

## 6. Output Specifications

### 6.1 Output Table 1: Forecast_Output_PowerBI.csv

**Purpose:** Direct Power BI integration
**Records:** 12 × (number of valid Country × SKU combinations)

| Column | Type | Description | Example |
|--------|------|-------------|---------|
| Country | String | Country code | DK |
| SKU | String | SKU identifier | Vouch_34 |
| Date | DateTime | Forecast date (first of month) | 2025-01-01 |
| Forecast_Qty | Float | Point forecast | 5234.50 |
| Lower_Bound | Float | 95% CI lower bound | 4123.75 |
| Upper_Bound | Float | 95% CI upper bound | 6345.25 |
| Model_Used | String | Selected model | Prophet / SARIMA / ETS |

**Usage in Power BI:**
- Line chart: Forecast_Qty over Date
- Ribbon chart: Lower & upper bounds
- Filter by Country, SKU
- Slicer for Model_Used

---

### 6.2 Output Table 2: Model_Accuracy_Summary.csv

**Purpose:** Model validation & governance
**Records:** Number of Country × SKU combinations

| Column | Type | Description |
|--------|------|-------------|
| Country | String | Country code |
| SKU | String | SKU identifier |
| Model | String | Prophet / SARIMA / ETS |
| MAPE | Float | Mean Absolute Percentage Error (%) |
| RMSE | Float | Root Mean Squared Error |

**Usage:**
- Identify underperforming models (MAPE > 30%)
- Audit trail for model choices
- Trend analysis: Which models perform best by product?

---

### 6.3 Output Table 3: Growth_Analysis_2024vs2025.csv

**Purpose:** Year-over-year growth projections
**Records:** Number of Country × SKU combinations

| Column | Type | Description |
|--------|------|-------------|
| Country | String | Country code |
| SKU | String | SKU identifier |
| 2024_Sales | Float | Actual 2024 total sales (sum of 12 months) |
| 2025_Forecast | Float | Projected 2025 total sales |
| Growth_Percentage | Float | ((2025 - 2024) / 2024) × 100 |

**Interpretation:**
- Positive growth: Expected increase
- Negative growth: Expected decline
- Used for inventory planning, targeting growth

---

### 6.4 Output Table 4: Model_Metadata.csv

**Purpose:** Documentation & reproducibility
**Records:** Number of Country × SKU combinations

| Column | Type | Description |
|--------|------|-------------|
| Country | String | Country code |
| SKU | String | SKU identifier |
| Model_Type | String | Selected model |
| MAPE_Percentage | Float | Accuracy metric |
| RMSE | Float | Error magnitude |
| 2024_Actual_Qty | Float | Actual 2024 sales |
| 2025_Forecast_Qty | Float | 2025 forecast |

---

### 6.5 Visualizations Generated

| File | Purpose | Format |
|------|---------|--------|
| EDA_Top_Series.png | Time series trends | 5-panel line chart |
| EDA_Aggregations.png | Country & SKU totals | 2-panel bar charts |
| Model_Selection_Comparison.png | Model distribution | Pie + box plots |
| Forecast_Visualization_Top12.png | Actual vs Forecast | 12-panel time series |

---

## 7. Deployment Options

### Option 1: Jupyter Notebook (Recommended for Phase I)
**Where:** Local machine or cloud (Google Colab)
**Pros:**
- Full control over models
- Easy to debug and tune
- Professional documentation
- Version control via Git

**Cons:**
- Manual runs required
- No real-time automation

**Usage:**
```bash
jupyter notebook Sales_Forecasting_Model.ipynb
# Run all cells
# Export CSV files
```

---

### Option 2: Google Colab (Free Alternative)
**Where:** cloud.google.com/colab
**Pros:**
- No installation required
- Free GPU/TPU
- Easy sharing

**Steps:**
1. Upload notebook to Colab
2. Mount Google Drive for data
3. Run all cells
4. Download outputs

---

### Option 3: Power BI (Direct Integration)
**Where:** Power BI Desktop / Online
**Method:** Use Python script in Power BI
**Limitations:**
- Limited model complexity
- MAPE calculation harder
- Less flexibility

**Recommended:** Only for visualization, not modeling

---

### Option 4: Fabric (Enterprise - Recommended for Phase II)
**Where:** Microsoft Fabric Lakehouse
**Pros:**
- Automated notebook runs
- Scheduled execution
- Lakehouse storage
- Seamless Power BI integration
- Production-ready

**Phase II Enhancement:**
- Automate monthly model retraining
- Store forecasts in Lakehouse
- Real-time Power BI dashboards
- Schedule parameter updates

---

## 8. COVID Handling Strategy

### 8.1 Why COVID Matters
- Period: March 2020 – December 2021
- Impact: Sales volatility, trend shifts
- **Problem:** Deleting data loses real pattern

### 8.2 How Models Handle COVID

**Prophet (Best Approach):**
- Automatically detects changepoints
- Separates trend before/after COVID
- No manual coding needed
- `changepoint_prior_scale=0.1–0.3` allows flexibility

**SARIMA:**
- Can add COVID dummy variable
- Treats it as external shock
- Requires manual specification

**ETS (Limited):**
- Trains on full data
- Smooth through COVID period
- Less explicit handling

### 8.3 Structural Break Analysis
For each Country × SKU:
- Pre-COVID avg (2017–2019)
- Post-COVID avg (2022–2025)
- Percent change detected

**Example:**
- Input: DK × Vouch_34
- Pre-COVID: 5000 / month
- Post-COVID: 5500 / month
- Change: +10% → model captures this in trend

---

## 9. Quality Assurance Checklist

### Before Running Models
- [ ] Excel file loaded successfully
- [ ] Date column created (YYYY-MM-01)
- [ ] Null values removed
- [ ] Series < 24 months filtered out
- [ ] No duplicate Country × SKU combinations
- [ ] Data sorted by Country, SKU, Date

### During Model Training
- [ ] All 3 models (Prophet, SARIMA, ETS) training
- [ ] No infinite values in forecasts
- [ ] Confidence intervals are sensible (upper > lower)
- [ ] Progress messages printed every 10 models

### After Model Completion
- [ ] Total models = expected (usually 55–63)
- [ ] MAPE range is reasonable (not all 0% or 100%)
- [ ] Forecast dates are correct (2025 only)
- [ ] No missing Country × SKU combinations
- [ ] CSV files created and valid

### Power BI Integration Check
- [ ] Forecast_Output_PowerBI.csv has correct columns
- [ ] Date column is datetime (not string)
- [ ] Forecast_Qty / bounds are numeric
- [ ] Model_Used column has Prophet/SARIMA/ETS values
- [ ] No blank rows or columns

---

## 10. Troubleshooting

### Problem: "ModuleNotFoundError: prophet"
**Solution:** `pip install prophet`

### Problem: "MAPE > 50% for all models"
**Possible Causes:**
- Series too short (< 36 months)
- Extreme outliers in data
- Data quality issue
- Product hasn't settled (new launch)
**Fix:** Review data, may need manual adjustment

### Problem: "Forecast values are negative"
**Possible Causes:**
- Model extrapolates declining trend below zero
**Fix:** Clamp forecasts to minimum 0 or use log-transform

### Problem: "Confidence intervals are too wide"
**Interpretation:** High volatility or short history
**Fix:** Acceptable - indicates uncertainty. Document assumptions

### Problem: "SARIMA won't converge"
**Solution:** Reduce `max_p`, `max_q`, or use simpler models

---

## 11. Next Steps (Phase II)

### 11.1 Model Enhancement
1. **Add exogenous variables:**
   - Promotional activity
   - Marketing spend
   - Competitor actions

2. **Inventory constraints:**
   - Incorporate SOH as constraint
   - Forecast shipments together

3. **External regressors:**
   - Holidays (Eid, Ramadan)
   - Economic indicators
   - Website traffic

### 11.2 Visualization
1. Enhanced Power BI dashboards
2. Drill-down capabilities
3. Alert thresholds for anomalies
4. Monthly refresh automation

### 11.3 Outlier Detection
1. Identify unusual actuals
2. Flag data quality issues
3. Separate "normal" vs "abnormal" periods

---

## Appendix A: Library Versions

```python
pandas >= 1.3.0
numpy >= 1.20.0
prophet >= 1.1.0
statsmodels >= 0.13.0
pmdarima >= 2.0.0
scikit-learn >= 0.24.0
matplotlib >= 3.3.0
seaborn >= 0.11.0
```

---

## Appendix B: Formula Reference

### MAPE Calculation
```
MAPE = (1/n) × Σ|yₜ - ŷₜ| / |yₜ| × 100%

Where:
  yₜ = Actual value in period t
  ŷₜ = Forecast value in period t
  n = Number of periods
```

### Growth Rate Calculation
```
Growth_Percentage = ((Forecast_2025 - Actual_2024) / Actual_2024) × 100
```

### Confidence Interval (Prophet)
```
CI = Forecast ± z × σ
Where:
  z = 1.96 for 95% CI
  σ = Model uncertainty
```

---

## Contact & Support

**Questions about the model?**
- Review this documentation
- Check notebook comments
- Verify data quality
- Test on sample series

**Ready to run?**
👉 Execute: `Sales_Forecasting_Model.ipynb`

---

**Document Version:** 1.0
**Last Updated:** February 28, 2026
**Status:** Phase I Complete - Ready for Power BI Integration
