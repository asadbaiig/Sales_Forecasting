# Quick Start Guide - Sales Forecasting Model Phase I

## 🚀 Get Started in 5 Minutes

### Prerequisites
- Python 3.7+ installed
- Jupyter Notebook or Google Colab
- Excel file: `Overall_Total_Sales (1).xlsx`

---

## Option A: Run Locally (Jupyter)

### Step 1: Install Required Libraries
```bash
pip install pandas numpy prophet statsmodels pmdarima scikit-learn matplotlib seaborn openpyxl
```

### Step 2: Open Notebook
```bash
cd "c:\Forecast Analysis"
jupyter notebook Sales_Forecasting_Model.ipynb
```

### Step 3: Run All Cells
- Click `Cell` → `Run All`
- Wait for completion (30-60 minutes for 63 models)

### Step 4: Check Outputs
Generated files in same directory:
- ✅ `Forecast_Output_PowerBI.csv`
- ✅ `Model_Accuracy_Summary.csv`
- ✅ `Growth_Analysis_2024vs2025.csv`
- ✅ `Model_Metadata.csv`
- ✅ Visualization PNG files

### Step 5: Import to Power BI
1. Open Power BI Desktop
2. Get Data → Text/CSV
3. Select `Forecast_Output_PowerBI.csv`
4. Create visualizations

---

## Option B: Run on Google Colab (Free)

### Step 1: Upload to Colab
```
1. Go to colab.research.google.com
2. Click "Upload" → Select notebook
3. Or create new notebook and paste code
```

### Step 2: Mount Drive
```python
from google.colab import drive
drive.mount('/content/drive')
```

### Step 3: Upload Data
```python
from google.colab import files
files.upload()  # Select Overall_Total_Sales (1).xlsx
```

### Step 4: Run All Cells
- Click runtime → Run all

### Step 5: Download Outputs
```python
from google.colab import files
files.download('Forecast_Output_PowerBI.csv')
files.download('Model_Accuracy_Summary.csv')
# ... etc
```

---

## 📊 What Happens in Each Section?

| Section | Time | Purpose |
|---------|------|---------|
| 1: Data Loading | 1 min | Load & explore raw data |
| 2: Data Preparation | 2 min | Clean & aggregate data |
| 3: EDA | 3 min | Visualize patterns |
| 4: COVID Analysis | 1 min | Detect structural breaks |
| 5: Train-Test Split | 1 min | Prepare for modeling |
| 6: ETS Training | 10 min | Train Holt-Winters |
| 7: SARIMA Training | 10 min | Train seasonal ARIMA |
| 8: Prophet Training | 15 min | Train Facebook Prophet |
| 9: Validation | 2 min | Calculate accuracy metrics |
| 10: Model Selection | 1 min | Choose best per series |
| 11: Final Forecast | 2 min | Generate 2025 forecasts |
| 12: Visualizations | 3 min | Create charts |
| 13: Export | 1 min | Save CSV files |

**Total Time:** ~50-60 minutes

---

## Output Files Explained

### 1. Forecast_Output_PowerBI.csv
**What:** Monthly forecasts for 2025 with confidence intervals
**Rows:** 12 × (number of valid series)
**Use:** Import directly to Power BI for dashboard

```
Country,SKU,Date,Forecast_Qty,Lower_Bound,Upper_Bound,Model_Used
DK,Vouch_34,2025-01-01,5234.50,4123.75,6345.25,Prophet
DK,Vouch_34,2025-02-01,5456.75,4210.50,6703.00,Prophet
...
```

### 2. Model_Accuracy_Summary.csv
**What:** Validation metrics for each model
**Use:** QA, identify problematic predictions

```
Country,SKU,Model,MAPE,RMSE
DK,Vouch_34,Prophet,12.5,450.3
DK,Best_39,SARIMA,18.2,890.5
...
```

### 3. Growth_Analysis_2024vs2025.csv
**What:** Year-over-year growth projections
**Use:** Identify growth/decline opportunities

```
Country,SKU,2024_Sales,2025_Forecast,Growth_Percentage
DK,Vouch_34,63000,65500,3.97
DK,Best_39,45000,42000,-6.67
...
```

### 4. Model_Metadata.csv
**What:** Documentation of what model was used and why
**Use:** Audit trail & reproducibility

```
Country,SKU,Model_Type,MAPE_Percentage,RMSE,2024_Actual_Qty,2025_Forecast_Qty
DK,Vouch_34,Prophet,12.5,450.3,63000,65500
...
```

---

## ✅ Validation Checklist

After running, verify:

- [ ] All 3 models trained successfully (check printed counts)
- [ ] MAPE values between 0–100% (not NaN or Inf)
- [ ] Forecast file has 12 rows per valid series
- [ ] Confidence intervals make sense (Upper > Lower)
- [ ] No errors in final section

---

## 🐛 If Something Goes Wrong

### Error: "ModuleNotFoundError: prophet"
```bash
pip install prophet
```

### Error: "File not found"
- Check file path is correct
- Excel file must be in same directory as notebook

### Forecast looks wrong
- Check data quality first
- Some products may have high volatility (MAPE > 30% OK)
- Review specific series in Excel

### Taking too long?
- Normal for 63 models (50-60 min)
- Prophet takes longest (~15 min)
- SARIMA is fast (~10 min)
- ETS is fastest (~10 min)

---

## 📈 Next: Power BI Integration

Once CSV files are generated:

### Import Forecast Data
1. Power BI Desktop → New Report
2. Get Data → Text/CSV
3. Select `Forecast_Output_PowerBI.csv`
4. Load & Transform
5. Ensure Date column is datetime
6. Ensure Forecast_Qty is numeric

### Create Visualizations
```
Dashboard Layout:
├─ KPI Cards
│  ├─ Total 2025 Forecast: SUM(Forecast_Qty)
│  ├─ Average Growth: AVG(Growth %)
│  └─ Models Accuracy: AVG(MAPE)
│
├─ Line Chart
│  ├─ X-Axis: Date
│  ├─ Y-Axis: Forecast_Qty
│  ├─ Ribbon: Lower_Bound / Upper_Bound
│  └─ Slicer: Country, SKU
│
├─ Matrix
│  ├─ Rows: Country, SKU
│  ├─ Values: MAPE, Growth %
│  └─ Conditional Formatting: Red if MAPE > 30%
│
└─ Pie Chart
   ├─ Values: Model Distribution
   └─ Legend: Prophet, SARIMA, ETS
```

---

## 💡 Pro Tips

1. **Bookmark successful runs:** Keep a copy of forecast CSVs with date
2. **Review high MAPE:** Series > 30% may need investigation
3. **Monitor growth:** Flag extreme positive/negative forecasts
4. **Confidence intervals:** Use Upper_Bound for conservative planning
5. **Model diversity:** Prophet dominates but that's expected

---

## 📞 Support

**Question:** How do I know which forecast to trust?
**Answer:** Lower MAPE = More trustworthy. Use average MAPE (currently target < 20%).

**Question:** Can I modify parameters?
**Answer:** Yes. Edit model parameters in sections 6, 7, 8.

**Question:** What if a series has MAPE = 100%?
**Answer:** Data quality issue. Review that Country × SKU combination.

---

**You're ready! Run the notebook and generate your forecasts.** 🎯

```python
# Simply press: Shift + Enter on first cell and then
# Cell → Run All
```

---

**Questions?** Review `TECHNICAL_DOCUMENTATION.md` for detailed information.
