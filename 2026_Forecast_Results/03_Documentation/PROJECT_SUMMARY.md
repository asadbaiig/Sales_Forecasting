# 📊 Sales Forecasting Analysis - Complete Project Summary

**Project Date:** February 2026  
**Analysis Period:** January 2017 - December 2025  
**Forecast Period:** January 2025 - December 2025 (12 months ahead)

---

## 📋 Table of Contents
1. [What We Did](#what-we-did)
2. [Input Data](#input-data)
3. [Data Cleaning & Findings](#data-cleaning--findings)
4. [Key Discoveries](#key-discoveries)
5. [Forecasting Models](#forecasting-models)
6. [Output Files](#output-files)
7. [Visualizations](#visualizations)
8. [Bottom Line Results](#bottom-line-results)
9. [Key Takeaways](#key-takeaways)

---

## 🎯 What We Did

We analyzed **8+ years of sales data** (2017-2025) and built **107 forecasting models** to predict future sales for different countries and products. We tested 3 different forecasting methods and selected the best-performing model for each country-product combination.

---

## 📁 Input Data

### **Overall_Total_Sales (1).xlsx**
- **Description:** Original Excel file with historical sales data
- **Records:** 3,394 sales transactions
- **Countries:** 9 different markets
- **Products (SKUs):** 7 different product categories
- **Time Span:** January 2017 to December 2025
- **Granularity:** Monthly sales data

---

## 🧹 Data Cleaning & Findings

### **Problems Identified & Fixed:**

| Issue | Count | Action Taken |
|-------|-------|--------------|
| Missing sales quantities | 121 records | Removed from analysis |
| Negative/zero values | 60 records | Kept (likely returns or no sales) |
| Incomplete time series | 7 combinations | Removed (less than 24 months of data) |

### **Final Clean Dataset:**
- ✅ **3,009 valid records**
- ✅ **39 country × product combinations** (reduced from 63 possible)
- ✅ **Date range:** 2017-01-01 to 2025-12-01
- ✅ **Zero null values** in final dataset

### **Countries Analyzed:**
IN, KH, LH, LO, OP, OT, QE, SR (9 total)

### **Products (SKUs) Analyzed:**
Best_39, Met_23, Rest_40, Sit_59, Vouch_34, Young_75 (7 total)

---

## 📈 Key Discoveries

### **Top Performers:**

#### **By Country:**
1. **LH** - 14.3 million total sales (Market leader)
2. Other countries follow with lower volumes

#### **By Product:**
1. **Best_39** - 33.7 million total sales (Dominant product)
2. Other SKUs contribute smaller portions

#### **Best Combination:**
- **LH × Best_39** - Highest overall sales volume

---

### **COVID-19 Impact Analysis (March 2020 - December 2021):**

| Period | Average Sales | Change |
|--------|---------------|--------|
| Pre-COVID (before Mar 2020) | 13,240 units | Baseline |
| During COVID (Mar 2020 - Dec 2021) | 12,722 units | -3.9% decline |
| Post-COVID (after Dec 2021) | 12,651 units | Further decline |

#### **Biggest COVID Losers:**
- **OP-Sit_59:** -93.5% impact 😞
- **OT-Sit_59:** -93% impact 😞

#### **Biggest COVID Winners:**
- **LH-Best_39:** +51.3% growth during COVID! 🎉
- **LO-Best_39:** +36% growth during COVID 📈

---

## 🤖 Forecasting Models

### **Three Methods Tested:**

1. **ETS (Holt-Winters Exponential Smoothing)**
   - Models built: 35
   - Best for: Smooth trends with seasonal patterns
   - Times selected as best: 16 (44.4%) ⭐ **Most Popular**

2. **SARIMA (Seasonal AutoRegressive Integrated Moving Average)**
   - Models built: 37
   - Best for: Complex seasonal patterns
   - Times selected as best: 14 (38.9%)

3. **Prophet (Facebook's Time Series Model)**
   - Models built: 35
   - Best for: Handling holidays and trend changes
   - Times selected as best: 6 (16.7%)

### **Model Training Summary:**
- **Total models trained:** 107
- **Valid selections:** 36 (one best model per country-product combination)
- **Selection criteria:** Lowest MAPE (Mean Absolute Percentage Error) on 2024 test data

---

## 📊 Output Files

### **1. Forecast_Output_PowerBI.csv** ⭐ Main Deliverable
**Purpose:** Ready-to-use forecast data for Power BI dashboards

| Column | Description |
|--------|-------------|
| Country | Market identifier (IN, KH, LH, etc.) |
| SKU | Product identifier |
| Date | Forecast month (2025-01 through 2025-12) |
| Forecast_Qty | Predicted sales quantity |
| Lower_Bound | 95% confidence interval lower limit |
| Upper_Bound | 95% confidence interval upper limit |
| Model_Used | Which model was selected (ETS/SARIMA/Prophet) |

- **Total records:** 432 (36 combinations × 12 months)
- **Use case:** Import directly into Power BI for visualization

---

### **2. Model_Accuracy_Summary.csv**
**Purpose:** Understand how accurate each forecast is

| Metric | Description |
|--------|-------------|
| MAPE | Mean Absolute Percentage Error (lower is better) |
| RMSE | Root Mean Square Error (measures forecast precision) |

**Accuracy Highlights:**
- **Best performing model:** OP-Sit_59 (SARIMA) - only **3.87% error** 🏆
- **Median accuracy:** 58.81% MAPE
- **Range:** Some products are very predictable, others are volatile

**Records:** 36 (one per country-product combination)

---

### **3. Growth_Analysis_2024vs2025.csv**
**Purpose:** Year-over-year growth comparison

| Column | Description |
|--------|-------------|
| Country | Market identifier |
| SKU | Product identifier |
| 2024_Sales | Actual sales in 2024 (historical) |
| 2025_Forecast | Predicted sales in 2025 |
| Growth_Percentage | Percent change from 2024 to 2025 |

**Growth Analysis Results:**

| Metric | Value |
|--------|-------|
| Products with **positive growth** | 7 (19.4%) 📈 |
| Products with **negative growth** | 29 (80.6%) 📉 |
| **Average growth rate** | -22.82% (decline) |
| **Median growth rate** | -12.73% (decline) |
| **Best growth** | OP-Sit_59: +158.31% 🚀 |
| **Worst decline** | Some products: -100% |

**Records:** 36 (one per country-product combination)

---

### **4. Model_Metadata.csv**
**Purpose:** Technical details about model selection

Contains information about:
- Which model was chosen for each combination
- Model parameters used
- Training period details
- Validation metrics

**Records:** 36 (one per country-product combination)

---

## 🖼️ Visualizations

### **1. EDA_Top_Series.png**
**What it shows:**
- Time series plots of the top 5 best-selling country-product combinations
- Historical trends from 2017 to 2025
- COVID period highlighted (pink shaded area)
- Clear visualization of seasonality and trend patterns

**Top 5 Series:**
1. LH-Best_39
2. OT-Best_39
3. DK-Best_39
4. KH-Best_39
5. SR-Best_39

---

### **2. EDA_Aggregations.png**
**What it shows:**
- **Bar chart 1:** Total sales by country (LH is the leader)
- **Bar chart 2:** Total sales by product (Best_39 dominates)
- Easy comparison of market sizes
- Identifies key revenue drivers

---

### **3. Model_Selection_Comparison.png**
**What it shows:**
- **Pie chart:** Distribution of selected models (ETS 44.4%, SARIMA 38.9%, Prophet 16.7%)
- **Box plot:** MAPE accuracy distribution by model type
- Helps understand which forecasting method performs best overall

---

### **4. Forecast_Visualization_Top12.png** ⭐ Most Important Visual
**What it shows:**
- **12 subplot panels** - one for each top-performing country-product combination
- **Blue line:** Historical actual sales (2017-2025)
- **Orange line:** Future forecasts (2025-2026)
- **Shaded area (light):** 95% confidence interval (uncertainty range)
- **Pink background:** COVID period (March 2020 - December 2021)

**How to read it:**
- If the orange forecast line goes up → growth expected
- If the orange forecast line goes down → decline expected
- Wider shaded area = more uncertainty in the forecast
- Check if actual 2024 data aligns with forecast trend

---

## 🎯 Bottom Line Results

### **Summary Statistics:**

| Metric | Value |
|--------|-------|
| Total models built | 107 |
| Best models selected | 36 |
| Forecast horizon | 12 months (2025) |
| Overall trend | **-22.82% decline expected** |
| Growing products | 7 combinations |
| Declining products | 29 combinations |
| All CSV files ready | ✅ Yes - import into Power BI |

---

### **Forecast Accuracy:**

| Statistic | MAPE Value |
|-----------|------------|
| **Best accuracy** | 3.87% (excellent) |
| **Median accuracy** | 58.81% (moderate) |
| **Average accuracy** | High variance (some products hard to predict) |

**Note:** Higher MAPE means less accurate forecasts. Products with high volatility or recent trend changes are harder to predict.

---

## 💡 Key Takeaways

### **1. One Size Does NOT Fit All**
Different products need different forecasting methods. That's why we tested 3 models and picked the best for each combination.
- ETS won 44% of the time
- SARIMA won 39% of the time  
- Prophet won 17% of the time

### **2. COVID Changed Everything**
Sales patterns shifted dramatically in 2020-2021:
- Some products crashed (-93%)
- Others thrived (+51%)
- Models account for this structural break

### **3. Overall Decline Expected**
**29 out of 36 products** are forecasted to decline in 2025:
- Average decline: -22.82%
- Only 7 products show growth potential
- Strategic intervention may be needed

### **4. Uncertainty Matters**
Every forecast includes confidence intervals (Lower_Bound and Upper_Bound):
- Shows the range of possible outcomes
- Wider intervals = more uncertainty
- Use these for risk planning

### **5. Accuracy Varies by Product**
- **Predictable products:** 3-40% error (reliable forecasts)
- **Volatile products:** 50-200% error (less reliable)
- Check Model_Accuracy_Summary.csv to know which forecasts to trust most

---

## 🚀 Next Steps / How to Use This

### **For Power BI Users:**
1. Import **Forecast_Output_PowerBI.csv** into Power BI
2. Create slicers for Country and SKU
3. Plot Date vs. Forecast_Qty with confidence bands
4. Add Model_Used as a legend to see which method was chosen

### **For Business Planning:**
1. Review **Growth_Analysis_2024vs2025.csv** to identify:
   - Which products need support (declining)
   - Which products to invest in (growing)
2. Focus on combinations with low MAPE for reliable planning
3. Use confidence intervals for inventory planning (worst-case and best-case scenarios)

### **For Data Scientists:**
1. Review **Model_Metadata.csv** for model parameters
2. Check **Model_Accuracy_Summary.csv** to understand error patterns
3. Consider retraining models quarterly as new data arrives
4. Investigate high-error products for data quality issues

---

## 📞 Questions or Issues?

If you need to:
- **Retrain models** with new data → Re-run the Jupyter notebook with updated Excel file
- **Adjust forecast horizon** → Modify the forecast period in the notebook
- **Add more countries/SKUs** → Ensure they have at least 24 months of historical data
- **Understand a specific forecast** → Check the Model_Accuracy_Summary for that combination's MAPE

---

## 📁 Complete File Manifest

| File Name | Type | Purpose |
|-----------|------|---------|
| Overall_Total_Sales (1).xlsx | Input | Original sales data |
| Sales_Forecasting_Model.ipynb | Code | Jupyter notebook with all analysis |
| Forecast_Output_PowerBI.csv | Output | Main forecast results |
| Model_Accuracy_Summary.csv | Output | Accuracy metrics |
| Growth_Analysis_2024vs2025.csv | Output | YoY growth analysis |
| Model_Metadata.csv | Output | Model selection details |
| EDA_Top_Series.png | Visual | Top 5 series trends |
| EDA_Aggregations.png | Visual | Country & SKU totals |
| Model_Selection_Comparison.png | Visual | Model distribution |
| Forecast_Visualization_Top12.png | Visual | Top 12 forecasts with CI |
| PROJECT_SUMMARY.md | Documentation | This file |

---

**End of Summary Report**  
*Generated: February 28, 2026*  
*Project: Sales Forecasting Analysis - Phase I*
