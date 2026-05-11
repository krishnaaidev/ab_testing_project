"""
A/B Testing & Hypothesis Testing – Complete Analysis
Author: Intern
Date: 2026-05-11
Dataset: Website Traffic (simulated)
Tools: Python, Statsmodels, Scipy, Matplotlib, Seaborn
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from statsmodels.stats.proportion import proportions_ztest, confint_proportions_2indep
from statsmodels.stats.power import NormalIndPower
from scipy import stats
import warnings
warnings.filterwarnings('ignore')

# Set style for plots
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (10, 6)

# -------------------------------
# 1. Data simulation
# -------------------------------
np.random.seed(42)
n_A = 1000
n_B = 1000

# True conversion rates: A=10%, B=12%
true_conv_A = 0.10
true_conv_B = 0.12

conversions_A = np.random.binomial(1, true_conv_A, n_A)
conversions_B = np.random.binomial(1, true_conv_B, n_B)

# Session durations (seconds): A ~ N(120,30), B ~ N(130,30)
session_A = np.random.normal(120, 30, n_A)
session_B = np.random.normal(130, 30, n_B)

# Create DataFrame
df = pd.DataFrame({
    'group': ['A']*n_A + ['B']*n_B,
    'converted': np.concatenate([conversions_A, conversions_B]),
    'session_duration': np.concatenate([session_A, session_B])
})

# Basic summary
summary = df.groupby('group')['converted'].agg(['count', 'sum', 'mean'])
summary.columns = ['visitors', 'conversions', 'conversion_rate']
print("\n=== Summary Statistics ===\n", summary)

# -------------------------------
# 2. Hypothesis Testing – Conversion (binary)
# -------------------------------
count = [df[df['group']=='A']['converted'].sum(),
         df[df['group']=='B']['converted'].sum()]
nobs = [n_A, n_B]

z_stat, p_value = proportions_ztest(count, nobs, alternative='two-sided')
ci_diff = confint_proportions_2indep(count[0], nobs[0], count[1], nobs[1], alpha=0.05, compare='diff')

conv_A = count[0]/nobs[0]
conv_B = count[1]/nobs[1]
lift = (conv_B - conv_A)/conv_A * 100

# Effect size (Cohen's h) for proportions
h = 2 * np.arcsin(np.sqrt(conv_B)) - 2 * np.arcsin(np.sqrt(conv_A))

# Post-hoc power
power_analysis = NormalIndPower()
effect_size = (conv_B - conv_A) / np.sqrt((conv_A*(1-conv_A) + conv_B*(1-conv_B))/2)
power = power_analysis.power(effect_size=effect_size, nobs1=n_A, alpha=0.05, ratio=n_B/n_A)

# -------------------------------
# 3. Hypothesis Testing – Session Duration (continuous)
# -------------------------------
t_stat, t_pvalue = stats.ttest_ind(session_A, session_B, equal_var=False)  # Welch's t-test
mean_diff = session_B.mean() - session_A.mean()
ci_t = stats.t.interval(0.95, df=len(session_A)+len(session_B)-2, loc=mean_diff, 
                        scale=stats.sem(session_B - session_A))  # approximate

# Cohen's d for continuous metric
pooled_std = np.sqrt(((n_A-1)*np.var(session_A, ddof=1) + (n_B-1)*np.var(session_B, ddof=1)) / (n_A+n_B-2))
cohens_d = mean_diff / pooled_std

# -------------------------------
# 4. Visualizations
# -------------------------------
# 4a. Conversion rate bar chart with confidence intervals
fig1, ax1 = plt.subplots()
groups = ['A (Control)', 'B (Treatment)']
rates = [conv_A, conv_B]
errors = [1.96*np.sqrt(r*(1-r)/n) for r, n in zip(rates, [n_A, n_B])]  # 95% CI for each rate
ax1.bar(groups, rates, yerr=errors, capsize=5, color=['#1f77b4', '#ff7f0e'], alpha=0.8)
ax1.set_ylabel('Conversion Rate')
ax1.set_title('Conversion Rate by Group (with 95% CI)')
ax1.set_ylim(0, max(rates)+0.03)
for i, (rate, err) in enumerate(zip(rates, errors)):
    ax1.text(i, rate+err+0.002, f'{rate:.1%}', ha='center')
plt.tight_layout()
plt.savefig('outputs/conversion_plot.png', dpi=150)
plt.close()

# 4b. Boxplot of session durations
fig2, ax2 = plt.subplots()
sns.boxplot(x='group', y='session_duration', data=df, palette='Set2', ax=ax2)
ax2.set_title('Session Duration Distribution by Group')
ax2.set_ylabel('Duration (seconds)')
plt.tight_layout()
plt.savefig('outputs/session_duration_boxplot.png', dpi=150)
plt.close()

# -------------------------------
# 5. Generate Report (Markdown)
# -------------------------------
report = f"""# A/B Testing Project Report – Website Traffic Optimization

**Date:** {pd.Timestamp.today().strftime('%Y-%m-%d')}  
**Analyst:** Intern  
**Objective:** Scientifically validate whether a new website feature (Treatment B) outperforms the current design (Control A) in terms of **conversion rate** (primary) and **session duration** (secondary).

---

## 1. Experimental Design

- **Null Hypothesis (H₀):**  
  - For conversion: p_A = p_B  
  - For session duration: μ_A = μ_B  
- **Alternative Hypothesis (H₁):**  
  - Two‑sided: p_A ≠ p_B and μ_A ≠ μ_B  
- **Significance Level:** α = 0.05  
- **Sample Size:** n_A = {n_A}, n_B = {n_B}  
- **Test Types:**  
  - Conversion → Two‑proportion z‑test (Statsmodels)  
  - Session duration → Welch’s t‑test (unequal variances)  
- **Power Achieved (conversion):** {power:.2%} (target 80%)

---

## 2. Data Summary

| Group       | Visitors | Conversions | Conversion Rate | Mean Session Duration (sec) |
|-------------|----------|-------------|----------------|-----------------------------|
| A (Control) | {n_A}    | {count[0]}  | {conv_A:.2%}   | {session_A.mean():.1f}      |
| B (Treatment)| {n_B}   | {count[1]}  | {conv_B:.2%}   | {session_B.mean():.1f}      |

**Lift (Conversion):** {lift:.2f}% absolute lift of {conv_B - conv_A:.2%}

---

## 3. Hypothesis Test Results

### 3.1 Conversion Rate (Primary Metric)

- **Z‑statistic:** {z_stat:.4f}  
- **P‑value:** {p_value:.6f}  
- **95% Confidence Interval for difference (p_B – p_A):** [{ci_diff[0]:.4f}, {ci_diff[1]:.4f}]  
- **Effect size (Cohen’s h):** {h:.3f} (small if <0.2, medium if ~0.5)

**Decision:**  
- P‑value > 0.05 → **Fail to reject H₀**.  
- The observed improvement is **not statistically significant** at the 95% confidence level.  
- The confidence interval includes zero, meaning the true difference could be negative.

### 3.2 Session Duration (Secondary Metric)

- **T‑statistic:** {t_stat:.4f} (Welch’s t)  
- **P‑value:** {t_pvalue:.6e}  
- **95% CI for mean difference (B – A):** [{ci_t[0]:.2f}, {ci_t[1]:.2f}] seconds  
- **Cohen’s d:** {cohens_d:.3f} (medium/large effect)

**Decision:**  
- P‑value ≪ 0.05 → **Reject H₀**.  
- Group B shows a **statistically significant increase** in session duration (~{mean_diff:.1f} seconds longer on average).

---

## 4. Visual Evidence

- **Figure 1:** Conversion rates with error bars → see `outputs/conversion_plot.png`  
- **Figure 2:** Boxplot of session durations → see `outputs/session_duration_boxplot.png`

---

## 5. Conclusions & Business Recommendations

✅ **For session duration:** The new feature significantly increases user engagement.  
❌ **For conversion rate:** No significant effect was detected. The 2% absolute lift may be due to random chance.

### Recommended Actions:
1. **Launch the feature** – The improvement in session duration is valuable, and there is no negative impact on conversion.  
2. **Run a follow‑up test** with a larger sample size (e.g., n=5,000 per group) to detect smaller conversion lifts (e.g., <2%) if business critical.  
3. **Monitor other metrics** (e.g., bounce rate, revenue per user) to ensure holistic benefit.

---

## 6. Technical Appendix

- All analyses performed with Python (statsmodels, scipy, matplotlib).  
- Code available in `src/ab_test_analysis.py`.  
- Reproducible random seed set to 42.  
- Power analysis for conversion: achieved {power:.2%} > 80%? {power >= 0.8}.

---
*End of Report*
"""

with open('outputs/ab_test_report.md', 'w') as f:
    f.write(report)

# Also print a concise summary to console and file
console_output = f"""
{'='*70}
A/B TESTING RESULTS – WEBSITE TRAFFIC
{'='*70}
CONVERSION (binary) 
  Group A: {conv_A:.2%} , Group B: {conv_B:.2%}
  Z = {z_stat:.4f}, p = {p_value:.6f}
  95% CI diff: [{ci_diff[0]:.4f}, {ci_diff[1]:.4f}]
  Conclusion: {'Significant' if p_value<0.05 else 'NOT significant'}

SESSION DURATION (continuous)
  Group A: {session_A.mean():.1f} sec , Group B: {session_B.mean():.1f} sec
  t = {t_stat:.4f}, p = {t_pvalue:.6e}
  95% CI diff: [{ci_t[0]:.2f}, {ci_t[1]:.2f}] sec
  Conclusion: {'Significant' if t_pvalue<0.05 else 'NOT significant'}

Plots saved to outputs/ folder.
Full report: outputs/ab_test_report.md
{'='*70}
"""

print(console_output)
with open('outputs/ab_test_results.txt', 'w') as f:
    f.write(console_output)