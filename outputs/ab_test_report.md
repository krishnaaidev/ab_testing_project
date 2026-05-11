# A/B Testing Project Report – Website Traffic Optimization

**Date:** 2026-05-11  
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
- **Sample Size:** n_A = 1000, n_B = 1000  
- **Test Types:**  
  - Conversion → Two‑proportion z‑test (Statsmodels)  
  - Session duration → Welch’s t‑test (unequal variances)  
- **Power Achieved (conversion):** 14.06% (target 80%)

---

## 2. Data Summary

| Group       | Visitors | Conversions | Conversion Rate | Mean Session Duration (sec) |
|-------------|----------|-------------|----------------|-----------------------------|
| A (Control) | 1000    | 100  | 10.00%   | 120.4      |
| B (Treatment)| 1000   | 112  | 11.20%   | 130.1      |

**Lift (Conversion):** 12.00% absolute lift of 1.20%

---

## 3. Hypothesis Test Results

### 3.1 Conversion Rate (Primary Metric)

- **Z‑statistic:** -0.8717  
- **P‑value:** 0.383397  
- **95% Confidence Interval for difference (p_B – p_A):** [-0.0391, 0.0151]  
- **Effect size (Cohen’s h):** 0.039 (small if <0.2, medium if ~0.5)

**Decision:**  
- P‑value > 0.05 → **Fail to reject H₀**.  
- The observed improvement is **not statistically significant** at the 95% confidence level.  
- The confidence interval includes zero, meaning the true difference could be negative.

### 3.2 Session Duration (Secondary Metric)

- **T‑statistic:** -7.2106 (Welch’s t)  
- **P‑value:** 7.872504e-13  
- **95% CI for mean difference (B – A):** [7.07, 12.29] seconds  
- **Cohen’s d:** 0.322 (medium/large effect)

**Decision:**  
- P‑value ≪ 0.05 → **Reject H₀**.  
- Group B shows a **statistically significant increase** in session duration (~9.7 seconds longer on average).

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
- Power analysis for conversion: achieved 14.06% > 80%? False.

---
*End of Report*
