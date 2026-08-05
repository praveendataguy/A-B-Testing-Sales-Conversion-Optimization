# Ad Campaign A/B Testing & EDA (KAG Conversion Data)

An end-to-end Python analysis pipeline for exploring digital marketing performance and performing non-parametric statistical hypothesis testing (A/B testing) across different ad campaigns.

---

## 📌 Project Overview

This project analyzes Facebook ad campaign data to:
1. Perform automated Exploratory Data Analysis (EDA) on features like impressions, clicks, spend, and conversions.
2. Evaluate distributional assumptions (Normality and Homogeneity of Variance) for campaign performance metrics.
3. Conduct statistical hypothesis testing (A/B testing) to determine whether differences in user impressions between campaign groups are statistically significant.

---

## 🛠️ Tech Stack & Dependencies

- **Python 3.8+**
- **Pandas**: Data manipulation and clean up
- **Matplotlib & Seaborn**: Data visualization and histograms
- **SciPy (`scipy.stats`)**: Hypothesis testing (`shapiro`, `levene`, `mannwhitneyu`)
- **Statsmodels**: Additional statistical metrics



🔬 Methodology & Workflow 

1.Exploratory Data Analysis (EDA)

check_df():Custom summary function displaying dataset dimensions, data types, null values, head/tail rows, and percentile metrics ($0\%, 5\%, 50\%, 95\%, 99\%, 100\%$).

Distribution Analysis: Generates grid histograms for all numerical features to inspect skewness and outliers.

Data Preprocessing: Handles missing entries using dropna().

2.A/B Testing Workflow (Campaign Comparison)

Comparing Impressions across ad campaigns (xyz_campaign_id == 936 vs. xyz_campaign_id == 916):

1. Normality Test (Shapiro-Wilk)

$H_0$: The sample distribution is normally distributed.
$H_1$: The sample distribution is not normally distributed.
Result: Normality assumption violated ($p < 0.05$).

2. Variance Homogeneity Test (Levene's Test)

$H_0$: Variances across groups are equal.
$H_1$: Variances across groups are unequal.

3. Hypothesis Test Selection

Because the normality assumption was violated, the non-parametric Mann-Whitney U Test is applied instead of a standard two-sample Student's t-test.

$H_0$: There is no significant difference in impressions between Campaign 936 and Campaign 916.
$H_1$: There is a statistically significant difference in impressions between the two campaigns.

### Installation

Install all required packages via `pip`:

```bash
pip install pandas matplotlib seaborn scipy statsmodels