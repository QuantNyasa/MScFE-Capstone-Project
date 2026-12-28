
<div style="background-color:#dbeafe; padding:20px; border-radius:6px;">

<h2>Modelling and Forecasting Volatility in Emerging Markets Using GARCH-Family Models: The Case of Malawi All Share Index</h2>
<hr>

<small>
Albert Balakasi <a href="mailto:albsjr50@gmail.com">albsjr50@gmail.com</a>
&nbsp;&bull;&nbsp;
Joel Muchemeranwa <a href="mailto:jmucheme@gmail.com">jmucheme@gmail.com</a>
&nbsp;&bull;&nbsp;
Tobias Owino <a href="mailto:tobiaswino@gmail.com">tobiaswino@gmail.com</a>
</small>

<hr>
CAPSTONE PROJECT<br>

<b>Programme:</b> MSc Financial Engineering<br>
<b>Institution:</b> WorldQuant University<br>
<b>Date:</b> October 2026<br>
<b>Data:</b> Malawi All Share Index: 14<sup>th</sup> July 2018 – 13<sup>th</sup> May 2026</div>
<!-- Recommended Studying Playlist: Two Steps From Hell, Most Powerful Epic Music mix, https://youtu.be/9O4_awEHh1g?si=Albr-HF2KHJDWaVc-->
<hr>

### **Research Objectives** 
The goal is to compare six GARCH family models that are often used to model volatility in emerging markets and identify the best model for estimating and forecasting the volatility of the Malawi All Share Index (MASI):
1. Analyse the statistical properties of MASI. 
2. Identify the appropriate model for estimating the volatility of MASI on the full sample.  
3. Identify the appropriate models for forecasting the volatility of MASI based on out-of-sample forecasts. 
4. Report the volatility dynamics of MASI.

### **Volatility Models Fitted**
| Model Family | Distributions | Orders (p, o, q) | Number of Models |
|---|---|---|---|
| GARCH | normal, t, ged, skewt | (1,1), (1,2), (2,1), (2,2) | 16 |
| EGARCH | normal, t, ged, skewt | (1,0,1), (1,1,1), (2,0,1), (2,1,1), (1,0,2), (1,1,2), (2,0,2), (2,1,2) | 32 |
| GJR-GARCH | normal, t, ged, skewt | (1,0,1), (1,1,1), (2,0,1), (2,1,1), (1,0,2), (1,1,2), (2,0,2), (2,1,2) | 32 |
| TGARCH | normal, t, ged, skewt | (1,0,1), (1,1,1), (2,0,1), (2,1,1), (1,0,2), (1,1,2), (2,0,2), (2,1,2) | 32 |
| APARCH | normal, t, ged, skewt | (1,0,1), (1,1,1), (2,0,1), (2,1,1), (1,0,2), (1,1,2), (2,0,2), (2,1,2) | 32 |
| FIGARCH | normal, t, ged, skewt | (1,1) | 4 |
| **Total** | | | **148** |

### **Summary Statistics**
| **Period** | **Description** | **Value** |
|---|---|---:|
| | Start Date | 2018-06-14 |
| | End Date | 2026-11-13 |
| | Frequency | Daily (Trading Days) |
| **Summary Statistics** | **Statistic** | **Value** |
| | Count | 1,850 |
| | Mean | 0.001486 |
| | Standard Deviation | 0.007291 |
| | Minimum | -0.062805 |
| | 25th Percentile | -0.000259 |
| | Median (50%) | 0.000000 |
| | 75th Percentile | 0.001547 |
| | Maximum | 0.049205 |
| **Distribution** | **Statistic** | **Value** |
| | Skewness | 1.0464 |
| | Excess Kurtosis | 12.0872 |

### **Normality Test**
| Test | Test Statistic | p-value | Decision |
|:---|---:|---:|:---|
| Jarque-Bera | 11,599.5459 | 0.0000 | Reject H₀ |
| Shapiro-Wilk | 0.7161 | 0.0000 | Reject H₀ |


## **Key Findings** 
### **Descriptive Statistics**
| Model | Log-Likelihood | AIC | BIC | LL Rank | AIC Rank | BIC Rank |
|---|---:|---:|---:|---:|---:|---:|
| APARCH(1,1,2)-skewt | -891.476597 | 1800.953194 | 1850.659663 | 1 | 1 | 3 |
| APARCH(2,0,1)-skewt | -894.819837 | 1805.639673 | 1849.823201 | 3 | 2 | 1 |
| APARCH(1,1,1)-skewt | -895.201080 | 1806.402159 | 1850.585686 | 4 | 3 | 2 |
| APARCH(2,1,2)-skewt | -894.183464 | 1808.366927 | 1863.596336 | 2 | 4 | 6 |
| APARCH(2,0,2)-skewt | -895.434563 | 1808.869126 | 1858.575595 | 5 | 5 | 5 |
| APARCH(1,0,1)-skewt | -902.012429 | 1818.024858 | 1856.685444 | 6 | 6 | 4 |
| APARCH(1,0,2)-skewt | -903.386276 | 1822.772551 | 1866.956079 | 7 | 7 | 7 |
| EGARCH(1,1,1)-skewt | -938.013148 | 1890.026296 | 1928.686882 | 10 | 8 | 8 |
| EGARCH(2,1,1)-skewt | -937.953472 | 1891.906943 | 1936.090471 | 9 | 9 | 9 |
| EGARCH(1,1,2)-skewt | -938.013148 | 1892.026296 | 1936.209823 | 11 | 10 | 10 |
| EGARCH(2,1,2)-skewt | -937.953471 | 1893.906943 | 1943.613411 | 8 | 11 | 11 |
| EGARCH(2,0,1)-skewt | -947.766614 | 1909.533229 | 1948.193815 | 13 | 12 | 13 |
| EGARCH(2,0,2)-skewt | -947.697402 | 1911.394803 | 1955.578330 | 12 | 13 | 15 |
| EGARCH(1,0,1)-skewt | -949.739897 | 1911.479794 | 1944.617440 | 15 | 14 | 12 |
| EGARCH(1,0,2)-skewt | -949.739897 | 1913.479794 | 1952.140381 | 14 | 15 | 14 |


### **Out-of-Sample Performance**
| Rank | Model | MAE | RMSE | QLIKE | Observations |
|---:|:---|---:|---:|---:|---:|
| 1 | APARCH(1,1,1)-skewt | 0.671200 | 1.529418 | **0.828244** | 215 |
| 2 | TGARCH(1,1,2)-skewt | 0.632305 | 1.510493 | 0.907104 | 215 |
| 3 | TGARCH(1,1,1)-skewt | 0.632248 | 1.510485 | 0.907243 | 215 |
| 4 | TGARCH(2,1,2)-skewt | 0.632254 | 1.510489 | 0.907258 | 215 |
| 5 | TGARCH(2,1,1)-skewt | 0.632223 | 1.510479 | 0.907379 | 215 |
| 6 | TGARCH(1,0,1)-skewt | **0.607968** | **1.481610** | 1.176795 | 215 |
| 7 | EGARCH(2,1,2)-skewt | 4.508605 | 5.919081 | 1.579170 | 215 |
| 8 | EGARCH(2,1,1)-skewt | 4.509751 | 5.923850 | 1.579654 | 215 |
| 9 | EGARCH(1,1,1)-skewt | 4.550067 | 5.969473 | 1.585633 | 215 |
| 10 | EGARCH(1,1,2)-skewt | 4.550316 | 5.969856 | 1.585660 | 215 |
| 11 | EGARCH(2,0,2)-skewt | 11.771805 | 46.649516 | 1.802473 | 215 |
| 12 | EGARCH(2,0,1)-skewt | 11.772744 | 46.657445 | 1.802480 | 215 |
| 13 | EGARCH(1,0,2)-skewt | 11.674622 | 45.052046 | 1.802558 | 215 |
| 14 | EGARCH(1,0,1)-skewt | 11.481530 | 41.023209 | 1.804840 | 215 |
| 15 | APARCH(2,0,2)-skewt | 8.139702 | 11.412108 | 1.988951 | 215 |
| 16 | APARCH(1,0,1)-skewt | 7.718343 | 10.735625 | 2.041282 | 215 |
| 17 | APARCH(2,0,1)-skewt | 7.882980 | 11.004663 | 2.089981 | 215 |
| 18 | APARCH(1,1,2)-skewt | 8.944429 | 12.239809 | 2.100138 | 215 |
| 19 | APARCH(2,1,2)-skewt | 8.769211 | 12.061060 | 2.160385 | 215 |
| 20 | APARCH(2,1,1)-skewt | 8.643621 | 11.889499 | 2.196753 | 215 |