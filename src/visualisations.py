import numpy as np
import pandas as pd 
import pandas as pds
import matplotlib.pyplot as plt
import statsmodels.api as sm
from scipy import stats
from scipy.stats import norm, probplot
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf


# Closing price plots
def prices_plots(prices_df):
    fig, ax = plt.subplots(figsize=(5, 3))
    prices_df.plot(ax=ax, linewidth=2)
    
    ax.set_title(
        "MASI Closing Prices Over Time", fontsize=10, fontweight="bold", pad=8
                )
    ax.set(xlabel="Time", ylabel="MASI Score")
    ax.tick_params(labelsize=9.5)
    ax.spines[["top", "right"]].set_visible(False)
    
    plt.tight_layout()
    plt.show()
    
    return fig

# Plot returns to visualise volatility 
def returns_plots(ret_df):
    # Returns plots 
    fig, ax = plt.subplots(figsize=(5, 3))
    ret_df.plot(ax=ax, linewidth=1)
    
    ax.set_title("MASI Returns Over Time", fontsize=10, fontweight="bold", pad=8)
    ax.set(xlabel="Time", ylabel="MASI Returns")
    ax.tick_params(labelsize=9.5)
    ax.spines[["top", "right"]].set_visible(False)
    
    plt.tight_layout()
    plt.savefig("MASI_r_over_time.png", dpi=300, bbox_inches="tight")
    plt.show()

    return fig 

# Plot returns distribution; hist and qq plot (top down optimising for the double column doc)
def distribution_plots(ret_df):
    fig, ax = plt.subplots(2, 1, figsize=(5, 6))
    
    # Returns histogram with normal distribution
    mu, sigma = ret_df.mean(), ret_df.std()
    x = np.linspace(ret_df.min(), ret_df.max(), 200)
    
    ax[0].hist(ret_df, bins=30, density=True, color="C0")
    ax[0].plot(x, norm.pdf(x, mu, sigma), color="red", linewidth=2)
    
    ax[0].set_title("MASI Returns Distribution", fontsize=10, fontweight="bold", pad=8)
    ax[0].set(xlabel="Returns", ylabel="Density")
    ax[0].tick_params(labelsize=9.5)
    ax[0].spines[["top", "right"]].set_visible(False)
    
    # Q-Q plot
    probplot(ret_df.dropna(), dist="norm", plot=ax[1])
    ax[1].get_lines()[0].set_color("C0")
    ax[1].get_lines()[1].set_color("red")
    ax[1].get_lines()[1].set_linewidth(2)
    
    ax[1].set_title("Normal Q-Q Plot", fontsize=10, fontweight="bold", pad=8)
    ax[1].set(xlabel="Theoretical Quantiles", ylabel="Sample Quantiles")
    ax[1].tick_params(labelsize=9.5)
    ax[1].spines[["top", "right"]].set_visible(False)
    
    plt.tight_layout()
    plt.show()

    return fig

# Performance plots(Annual)
def annual_perf_plots(ret_df):
    annual_ret = ret_df.resample("YE").apply(lambda x: (1 + x).prod() - 1) * 100
    
    fig, ax = plt.subplots(figsize=(5, 3))
    colors = ["red" if x < 0 else "#1f77b4" for x in annual_ret]
    
    annual_ret.plot(ax=ax, kind="bar", color=colors, width=0.7)
    
    ax.set_title("MASI Annual Returns", fontsize=10, fontweight="bold", pad=8)
    ax.set(xlabel="Year", ylabel="Annual Returns (%)")
    ax.set_xticklabels(annual_ret.index.year, rotation=0)
    ax.tick_params(axis="both", labelsize=9.5)
    ax.spines[["top", "right"]].set_visible(False)
    ax.axhline(0, color="black", linewidth=0.7)
    
    plt.tight_layout()
    plt.show()

    return fig 


# Diagnostic plots Master
def master_diag_plots(ret_df, overall_best_model):
    fig, ax = plt.subplots(4, 3, figsize=(16, 12))
    
    # Figure Row 1 Column 1
    ax[0, 0].plot(ret_df)
    ax[0, 0].plot(2.0 * overall_best_model.conditional_volatility / 100.0, c="r")
    ax[0, 0].plot(-2.0 * overall_best_model.conditional_volatility / 100.0, c="r")
    ax[0, 0].tick_params(labelrotation=45)
    ax[0, 0].set_title("Series with 2 conditional SD")
    ax[0, 0].set_ylabel("Return")
    
    # Figure Row 1 Column 2
    VaR_1 = stats.t(df=len(ret_df) - 1).ppf(0.99)
    ax[0, 1].plot(ret_df)
    ax[0, 1].plot(VaR_1 * overall_best_model.conditional_volatility / 100.0, c="r")
    ax[0, 1].plot(-VaR_1 * overall_best_model.conditional_volatility / 100.0, c="r")
    ax[0, 1].tick_params(labelrotation=45)
    ax[0, 1].set_title("Series with 1% VaR Limits")
    ax[0, 1].set_ylabel("Return")
    
    # Figure Row 1 Column 3
    ax[0, 2].plot(overall_best_model.conditional_volatility / 100.0)
    ax[0, 2].set_title("Conditional SD")
    ax[0, 2].tick_params(labelrotation=45)
    
    # Figure Row 2 Column 1
    sm.graphics.tsa.plot_acf(overall_best_model.resid / 100.0, lags=20, ax=ax[1, 0])
    ax[1, 0].set_title("ACF of Observations")
    ax[1, 0].set_ylim([-0.3, 0.3])
    
    # Figure Row 2 Column 2
    sm.graphics.tsa.plot_acf(overall_best_model.resid**2, lags=20, ax=ax[1, 1])
    ax[1, 1].set_title("ACF of Squared Observations")
    ax[1, 1].set_ylim([-0.3, 0.3])
    
    # Figure Row 2 Column 3
    sm.graphics.tsa.plot_acf(np.abs(overall_best_model.resid), lags=20, ax=ax[1, 2])
    ax[1, 2].set_title("ACF of Absolute Observations")
    ax[1, 2].set_ylim([-0.3, 0.3])
    
    # Figure Row 3 Column 1
    ax[2, 0].xcorr(
        overall_best_model.resid**2,
        overall_best_model.resid,
        usevlines=True,
        maxlags=30,
        normed=True,
        lw=2,
    )
    ax[2, 0].set_title("Cross-Correlation of Squared Observations \n vs Actual Observation")
    
    # Figure Row 3 Column 2
    standardized_residuals =overall_best_model.std_resid
    min_val = np.min(standardized_residuals)
    max_val = np.max(standardized_residuals)
    empirical_density = np.linspace(min_val, max_val, len(standardized_residuals))
    ax[2, 1].plot(empirical_density, stats.norm.pdf(empirical_density), lw=1)
    ax[2, 1].set_title("Empirical density of \n standardized residuals")
    
    # Figure Row 3 Column 3
    sm.qqplot(overall_best_model.resid, stats.t, fit=True, line="q", ax=ax[2, 2])
    ax[2, 2].set_title("Skewed StudentsT QQ-plot")
    
    # Figure Row 4 Column 1
    sm.graphics.tsa.plot_acf(overall_best_model.std_resid, lags=20, ax=ax[3, 0])
    ax[3, 0].set_title("ACF of Standardized Residuals")
    ax[3, 0].set_ylim([-0.12, 0.12])
    
    # Figure Row 4 Column 2
    sm.graphics.tsa.plot_acf((overall_best_model.std_resid) ** 2, lags=20, ax=ax[3, 1])
    ax[3, 1].set_title("ACF of Squared Standardized Residuals")
    ax[3, 1].set_ylim([-0.12, 0.12])
    
    ax[3, 2].axis("off")
    fig.tight_layout()
    plt.show()

    return fig

# Actual very forecasts plots 
def actualVpred_plots(actual_variance, forecasts_top20, performance_top20):
    best_model_name = performance_top20.iloc[0]["Model"]
    best_forecast = forecasts_top20[best_model_name]
    
    comparison = pd.concat(
        [actual_variance.rename("Actual"),
         best_forecast.rename("APARCH(1,1,1) skew-t Forecast")],
        axis=1
    ).dropna()
    
    fig, ax = plt.subplots(figsize=(5, 3))
    
    comparison.plot(ax=ax, linewidth=1)
    
    ax.set_title(
        "Actual vs Forecast Conditional Variance", fontsize=10, fontweight="bold", pad=8
                )
    ax.set(xlabel="Time", ylabel="Variance (% squared)")
    ax.tick_params(labelsize=9.5)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(fontsize=8, frameon=False)
    
    plt.tight_layout()
    # plt.savefig("best_model_variance_forecast.png", dpi=300, bbox_inches="tight")
    plt.show()
    
    print("Best model:", best_model_name)
    print(performance_top20.iloc[0])

    return fig


# Clean residuals
def plot_residual_acf_pacf(residuals, lags=40):

    residuals = pd.Series(np.asarray(residuals)).dropna()

    # Validate lag selection
    lags = min(lags, len(residuals) // 2 - 1)
    if lags < 1:
        raise ValueError("Insufficient observations for ACF/PACF.")

    # Create figure
    fig, axes = plt.subplots(1, 2, figsize=(10, 3.5))

    # ACF
    plot_acf(residuals, lags=lags, ax=axes[0], alpha=0.05, zero=False)
    axes[0].set_title("ACF of Mean-Model Residuals")
    axes[0].set_xlabel("Lags")
    axes[0].set_ylabel("Autocorrelation")

    # PACF
    plot_pacf(residuals, lags=lags, ax=axes[1], method="ywm", alpha=0.05, zero=False)
    axes[1].set_title("PACF of Mean-Model Residuals")
    axes[1].set_xlabel("Lags")
    axes[1].set_ylabel("Partial Autocorrelation")

    plt.tight_layout()
    plt.show()

    return fig 
