"""
LinkedIn Graphs — Matching actual forecast chart style
White background, blue historical, orange forecast + markers, salmon CI, red dashed cutoff.
All data is synthetic. No real client info disclosed.
"""

import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import numpy as np
import pandas as pd
import os

OUT = "c:/Forecast Analysis/linkedin_output/"
os.makedirs(OUT, exist_ok=True)

# ── 12 synthetic series that mimic realistic patterns ────────────────────────
np.random.seed(2026)

# Generic anonymized titles (no real country/SKU codes)
titles = [
    "Market A - Product 1",  "Market B - Product 1",  "Market C - Product 1",
    "Market D - Product 1",  "Market E - Product 1",  "Market C - Product 2",
    "Market F - Product 1",  "Market D - Product 3",  "Market G - Product 1",
    "Market B - Product 3",  "Market H - Product 1",  "Market D - Product 4",
]

# Base scales to create variety (mimics different volume levels)
scales =    [200000, 150000, 80000, 50000, 45000, 25000, 40000, 12000, 20000, 10000, 8000, 4000]
trends =    [  -800,   -200,   100,   150,   300,  -100,  -150,    50,  -100,    30,   60,   20]
seasons =   [ 30000,  40000, 20000, 15000, 10000,  5000, 10000,  3000,  5000,  2000, 1500, 1000]
noises =    [ 25000,  20000, 12000,  8000,  8000,  4000,  6000,  2000,  4000,  1500, 1200,  600]

def make_series(scale, trend, season_amp, noise_std, hist_months=108):
    """Generate a synthetic historical + forecast series."""
    dates_hist = pd.date_range("2017-01-01", periods=hist_months, freq="MS")
    t = np.arange(hist_months)
    seasonal = season_amp * np.sin(2 * np.pi * t / 12 + np.random.uniform(0, 2*np.pi))
    seasonal += season_amp * 0.3 * np.sin(2 * np.pi * t / 6 + np.random.uniform(0, np.pi))
    trend_vals = scale + trend * t
    noise = np.random.normal(0, noise_std, hist_months)

    # COVID dip/spike (month 38-58  ≈ Mar 2020 – Dec 2021)
    covid = np.zeros(hist_months)
    covid_sign = np.random.choice([-1, 1], p=[0.7, 0.3])
    covid[38:58] = covid_sign * np.random.uniform(0.10, 0.35) * scale

    historical = trend_vals + seasonal + noise + covid
    historical = np.maximum(historical, 0)  # no negatives

    # Forecast (12 months)
    dates_fc = pd.date_range("2026-01-01", periods=12, freq="MS")
    t_fc = np.arange(hist_months, hist_months + 12)
    fc_seasonal = season_amp * np.sin(2 * np.pi * t_fc / 12 + np.random.uniform(0, 2*np.pi))
    fc_trend = scale + trend * t_fc
    forecast = fc_trend + fc_seasonal + np.random.normal(0, noise_std * 0.3, 12)
    forecast = np.maximum(forecast, 0)

    ci_width = np.linspace(noise_std * 0.6, noise_std * 1.5, 12)
    upper = forecast + ci_width
    lower = np.maximum(forecast - ci_width, 0)

    return dates_hist, historical, dates_fc, forecast, lower, upper


# ── Plot ─────────────────────────────────────────────────────────────────────
fig, axes = plt.subplots(4, 3, figsize=(18, 20))
fig.patch.set_facecolor('white')

for idx, ax in enumerate(axes.flat):
    title = titles[idx]
    dates_h, hist, dates_f, fc, lo, hi = make_series(
        scales[idx], trends[idx], seasons[idx], noises[idx]
    )

    # Historical (blue line, no markers, same as reference)
    ax.plot(dates_h, hist, color='#4A90D9', linewidth=1.1, label='Historical')

    # Forecast (orange with circle markers)
    ax.plot(dates_f, fc, color='#E8743B', linewidth=1.8, marker='o',
            markersize=4, label='2026 Forecast', zorder=4)

    # 95 % CI band (light salmon)
    ax.fill_between(dates_f, lo, hi, color='#E8743B', alpha=0.15,
                    label='95% CI', zorder=2)

    # Red dashed vertical line at forecast start
    cutoff = pd.Timestamp("2026-01-01")
    ax.axvline(x=cutoff, color='red', linestyle='--', linewidth=0.9, alpha=0.7)

    # Formatting
    ax.set_title(title, fontsize=12, fontweight='bold', pad=8)
    ax.set_xlabel('Date', fontsize=9)
    ax.set_ylabel('Net Qty', fontsize=9)
    ax.xaxis.set_major_locator(mdates.YearLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y'))
    ax.tick_params(axis='both', labelsize=8)
    ax.set_xlim(dates_h[0], pd.Timestamp("2027-01-01"))
    ax.grid(axis='y', color='#E0E0E0', linewidth=0.5)
    ax.set_facecolor('white')

    # Legend (matching reference: upper-right, small)
    leg = ax.legend(fontsize=7.5, loc='upper right', framealpha=0.85,
                    edgecolor='#CCCCCC', fancybox=True)

fig.suptitle("Sales Forecast — Top 12 Products (Illustrative Data, No Client Info Disclosed)",
             fontsize=16, fontweight='bold', y=0.995, color='#333333')

fig.tight_layout(rect=[0, 0, 1, 0.975], h_pad=3.5, w_pad=3)
fig.savefig(f"{OUT}7_forecast_grid_linkedin.png", dpi=180, bbox_inches='tight',
            facecolor='white', edgecolor='none')
plt.close()
print("✔  7_forecast_grid_linkedin.png saved")
print(f"\n✅ Done — saved to: {OUT}")
