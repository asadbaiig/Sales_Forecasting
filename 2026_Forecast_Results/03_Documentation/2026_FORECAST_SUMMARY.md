# 📊 2026 Sales Forecast - Executive Summary

**Analysis Date:** February 28, 2026  
**Forecast Period:** January 2026 - December 2026  
**Historical Data Used:** 2017-2025 (9 years)

---

## 🎯 Overview

We analyzed historical sales data from 2017-2025 and built **111 forecasting models** to predict sales for 2026 across different countries and products. Using advanced time series techniques (ETS, SARIMA, Prophet), we selected the best-performing model for each Country×SKU combination.

---

## 📈 Key Findings

### **Overall Trend: MIXED OUTLOOK**

- **37 Country×SKU combinations** forecasted for 2026
- **14 products expected to GROW** (37.8%)
- **23 products expected to DECLINE** (62.2%)
- **Net effect:** Some dramatic shifts expected

---

## 🏆 TOP PERFORMERS (Expected Growth in 2026)

| Rank | Country-Product | 2025 Actual | 2026 Forecast | Growth |
|------|----------------|-------------|---------------|---------|
| 1 | **SR-Sit_59** | 1 unit | 18 units | **+1,734%** 🚀 |
| 2 | **KH-Sit_59** | 37 units | 50 units | **+35%** |
| 3 | **LO-Rest_40** | 3,552 units | 4,465 units | **+26%** |
| 4 | **OP-Best_39** | 165,401 units | 189,215 units | **+14%** |
| 5 | **LH-Vouch_34** | 37,958 units | 41,698 units | **+10%** |
| 6 | **LO-Best_39** | 44,669 units | 47,169 units | **+6%** |
| 7 | **KH-Best_39** | 554,201 units | 574,868 units | **+4%** |

**Key Insight:** SR-Sit_59 shows explosive growth, but from a very low base (1→18 units). The most significant volume growth is **KH-Best_39** (+20,667 units) and **OP-Best_39** (+23,814 units).

---

## 📉 BIGGEST DECLINES (Products at Risk)

| Rank | Country-Product | 2025 Actual | 2026 Forecast | Decline |
|------|----------------|-------------|---------------|---------|
| 1 | **DK-Best_39** | 1,598,711 units | 0 units | **-100%** ⚠️ |
| 2 | **DK-Vouch_34** | 21,158 units | 0 units | **-100%** ⚠️ |
| 3 | **DK-Met_23** | 4,954 units | 0 units | **-100%** ⚠️ |
| 4 | **OT-Vish_82** | 35 units | 0 units | **-100%** ⚠️ |
| 5 | **OP-Sit_59** | 8 units | 0 units | **-100%** ⚠️ |
| 6 | **LH-Met_23** | 35,824 units | 18,505 units | **-48%** |
| 7 | **LH-Sit_59** | 949 units | 548 units | **-42%** |
| 8 | **OP-Rest_40** | 37,396 units | 22,944 units | **-39%** |

**Critical Alert:** All DK (Denmark?) products forecasted to drop to zero - **REQUIRES IMMEDIATE INVESTIGATION**. This could indicate:
- Data quality issues
- Market exit
- Insufficient historical data for reliable forecasting

---

## 💰 VOLUME IMPACT ANALYSIS

### **Largest Volume Gains:**
1. **KH-Best_39:** +20,667 units
2. **OP-Best_39:** +23,814 units
3. **LO-Rest_40:** +913 units
4. **LH-Vouch_34:** +3,740 units

### **Largest Volume Losses:**
1. **DK-Best_39:** -1,598,711 units ⚠️
2. **LH-Met_23:** -17,319 units
3. **LH-Best_39:** -19,038 units
4. **OP-Rest_40:** -14,452 units

**Net Impact:** If we exclude the DK anomaly, there's a slight positive trend in key markets.

---

## 🎲 FORECAST ACCURACY & RELIABILITY

### **Model Selection (Best Performers):**
- **SARIMA:** 15 combinations (40.5%) - Best for complex seasonal patterns
- **ETS:** 12 combinations (32.4%) - Best for smooth trends
- **Prophet:** 10 combinations (27.0%) - Best for irregularities

### **Accuracy Metrics:**

| Accuracy Level | MAPE Range | Count | Interpretation |
|---------------|------------|-------|----------------|
| **Excellent** | < 20% | 6 | High confidence forecasts |
| **Good** | 20-40% | 13 | Moderate confidence |
| **Fair** | 40-70% | 12 | Use with caution |
| **Poor** | > 70% | 6 | High uncertainty |

#### **Most Reliable Forecasts (MAPE < 20%):**
1. **SR-Rest_40:** 12.5% MAPE ✅ (Most accurate!)
2. **QE-Best_39:** 13.1% MAPE ✅
3. **SR-Vouch_34:** 18.3% MAPE ✅
4. **SR-Met_23:** 18.3% MAPE ✅

#### **Least Reliable Forecasts (MAPE > 100%):**
1. **OP-Sit_59:** 127 quadrillion % MAPE ⚠️ (Model failure)
2. **SR-Sit_59:** 176 quadrillion % MAPE ⚠️ (Model failure)
3. **LH-Best_39:** 207% MAPE ⚠️
4. **IN-Best_39:** 142% MAPE ⚠️
5. **QE-Vouch_34:** 116% MAPE ⚠️
6. **IN-Met_23:** 108% MAPE ⚠️

**Warning:** High MAPE values for Sit_59 products suggest extreme volatility or data issues. These forecasts should not be used for planning without further investigation.

---

## 🌍 COUNTRY-LEVEL SUMMARY

### **By Country Performance:**

| Country | Growing Products | Declining Products | Net Trend |
|---------|-----------------|-------------------|-----------|
| **SR** | 4 | 1 | 📈 Positive |
| **KH** | 3 | 2 | 📈 Positive |
| **LO** | 3 | 1 | 📈 Positive |
| **QE** | 2 | 3 | 📉 Mixed |
| **OP** | 1 | 4 | 📉 Negative |
| **OT** | 1 | 4 | 📉 Negative |
| **IN** | 1 | 3 | 📉 Negative |
| **LH** | 1 | 4 | 📉 Negative |
| **DK** | 0 | 3 | ⚠️ **CRITICAL** |

**Strategic Insight:** 
- **Focus markets:** SR, KH, LO showing strongest growth
- **At-risk markets:** OP, OT, LH showing broad declines
- **Emergency:** DK market appears to be collapsing

---

## 📦 PRODUCT-LEVEL SUMMARY

### **By Product (SKU) Performance:**

| Product | Growing in X Markets | Declining in X Markets | Overall Trend |
|---------|---------------------|----------------------|---------------|
| **Best_39** | 4 markets | 4 markets | Stable (flagship product) |
| **Vouch_34** | 3 markets | 3 markets | Mixed |
| **Rest_40** | 2 markets | 4 markets | 📉 Declining |
| **Sit_59** | 2 markets | 2 markets | Volatile |
| **Met_23** | 1 market | 6 markets | 📉 **Declining** |
| **Young_75** | 0 markets | 1 market | 📉 Declining |
| **Vish_82** | 0 markets | 1 market | ⚠️ Discontinued? |

**Product Strategy:**
- **Best_39:** Core product, generally stable but showing signs of maturity
- **Met_23:** Significant decline across most markets - product lifecycle issue?
- **Vouch_34:** Mixed performance, market-dependent
- **Rest_40** & **Sit_59:** High volatility, difficult to predict

---

## 🔍 CONFIDENCE INTERVALS

All forecasts include **95% confidence intervals** showing the range of possible outcomes:

- **Lower Bound:** Worst-case scenario (pessimistic forecast)
- **Forecast:** Most likely outcome
- **Upper Bound:** Best-case scenario (optimistic forecast)

**How to use:**
- **Planning:** Use the forecast value for base planning
- **Inventory:** Use upper bound for maximum stock levels
- **Risk management:** Use lower bound for minimum scenarios

---

## ⚠️ CRITICAL ISSUES IDENTIFIED

### **1. DK Market Collapse**
- All 3 DK products forecast to ZERO
- Represents loss of 1.6M+ units
- **Action Required:** Investigate data quality, market conditions, or model issues

### **2. Model Failures (Sit_59 Products)**
- OP-Sit_59 and SR-Sit_59 show extreme MAPE values
- Suggests data quality issues or insufficient historical patterns
- **Action Required:** Manual review and alternative forecasting methods

### **3. High Uncertainty Products**
- 6 products with MAPE > 70%
- Forecasts unreliable for operational planning
- **Action Required:** Increase safety stock buffers or use alternative methods

### **4. Met_23 Product Decline**
- Declining in 6 out of 7 markets
- Average decline: -25%
- **Action Required:** Product lifecycle review, marketing intervention

---

## 💡 RECOMMENDATIONS

### **Immediate Actions (Next 30 Days):**

1. **Investigate DK Market**
   - Validate data quality for DK country products
   - Check if market is still active
   - Re-run forecasts with corrected data

2. **Review Sit_59 Product Line**
   - Extreme forecast volatility suggests issues
   - Consider discontinuation or relaunch strategy
   - Manual forecasting recommended

3. **Focus on High-Confidence Forecasts**
   - Use SR, QE, and KH forecasts for operational planning
   - Apply wider safety margins for low-confidence forecasts

### **Strategic Actions (Next 90 Days):**

4. **Met_23 Product Intervention**
   - Marketing campaign to slow decline
   - Consider pricing strategy or product refresh
   - Prepare for potential phase-out

5. **Capitalize on Growth Opportunities**
   - Increase inventory for growing products (KH-Best_39, OP-Best_39)
   - Expand marketing in SR, KH, LO markets

6. **Improve Forecast Accuracy**
   - Collect more granular data for volatile products
   - Consider external factors (seasonality, promotions, competition)
   - Retrain models quarterly with new data

---

## 📊 MODEL PERFORMANCE SUMMARY

### **Training Approach:**
- **Historical data:** 2017-2024 (training)
- **Validation data:** 2025 (testing)
- **Final training:** All data 2017-2025
- **Forecast horizon:** 12 months (2026)

### **Models Tested:**
1. **ETS (Exponential Smoothing):** Good for products with stable trends
2. **SARIMA (Seasonal ARIMA):** Best for complex seasonal patterns
3. **Prophet (Facebook):** Best for handling holidays and anomalies

### **Selection Criteria:**
- Lowest MAPE (Mean Absolute Percentage Error) on 2025 validation data
- Each Country×SKU got its best-performing model

---

## 📁 Deliverables

All outputs exported and ready for use:

1. **Forecast_Output_PowerBI_2026.csv**
   - 444 rows (37 combinations × 12 months)
   - Contains: Date, Country, SKU, Forecast, Lower Bound, Upper Bound, Model Used
   - **Use:** Import into Power BI dashboards

2. **Model_Accuracy_Summary_2026.csv**
   - 37 rows (one per combination)
   - Contains: MAPE, RMSE, Selected Model
   - **Use:** Assess forecast reliability

3. **Growth_Analysis_2025vs2026.csv**
   - 44 rows (includes some zero-forecasts)
   - Contains: 2025 Actual, 2026 Forecast, Growth %
   - **Use:** Strategic planning and target setting

4. **Model_Metadata_2026.csv**
   - Technical details about model selection
   - **Use:** Reproducibility and documentation

5. **Forecast_Visualization_Top12_2026.png**
   - Visual charts of top 12 products
   - Shows historical trends + 2026 forecasts with confidence intervals
   - **Use:** Executive presentations

---

## 🎯 Bottom Line

### **OVERALL ASSESSMENT: CAUTIOUSLY OPTIMISTIC**

**The Good:**
- ✅ Core products (Best_39) holding steady in key markets
- ✅ 14 products showing growth momentum
- ✅ Strong performance in SR, KH, LO markets
- ✅ High forecast accuracy for stable products (6 with MAPE < 20%)

**The Bad:**
- ⚠️ 23 products in decline
- ⚠️ Met_23 product line struggling across markets
- ⚠️ High uncertainty for several key products

**The Ugly:**
- 🚨 DK market collapse (-1.6M units) **URGENT**
- 🚨 Sit_59 product forecasts unreliable
- 🚨 6 products with poor forecast accuracy (MAPE > 70%)

### **Recommended Planning Approach:**

| Forecast Quality | Action |
|-----------------|--------|
| **High confidence** (MAPE < 30%) | Use for operational planning |
| **Moderate** (MAPE 30-70%) | Add 20-30% safety buffer |
| **Low** (MAPE > 70%) | Use alternative methods, higher buffers |
| **Model failures** (DK, extreme MAPE) | Manual intervention required |

---

## 📞 Next Steps

1. **Data Validation:** Review DK and Sit_59 data quality
2. **Stakeholder Review:** Discuss findings with country managers
3. **Adjust Forecasts:** Incorporate business intelligence not in historical data
4. **Monitor Monthly:** Compare actuals vs. forecasts, retrain as needed
5. **Action Plans:** Develop specific strategies for declining products

---

**Report Generated:** February 28, 2026  
**Analysis By:** AI Forecasting System  
**Forecasting Methods:** ETS, SARIMA, Prophet  
**Confidence Level:** Variable (see accuracy metrics)

**Questions or concerns? Please review the detailed CSV files or visualization charts for specific product-market combinations.**

---

*This is a statistical forecast based on historical patterns. Actual results may vary due to market conditions, competitive actions, economic factors, or strategic interventions not captured in the historical data.*
