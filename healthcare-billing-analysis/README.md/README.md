# Healthcare Billing Analysis

## Overview
This project analyzes hospital billing data to evaluate how costs vary across patient demographics, clinical characteristics, admission types, and insurance providers. The goal was to assess whether observable factors meaningfully explain variation in billing amounts and cost intensity.

All data used in this project is **synthetic**, generated to replicate a realistic healthcare operations dataset while preserving privacy.

---

## Key Questions
- How does billing amount vary across demographic and clinical categories?
- Are certain admission types, conditions, or insurance providers associated with higher costs?
- Does cost intensity (cost per day) differ meaningfully across groups?
- To what extent do observable characteristics explain billing variation?

---

## Data & Methods
- Cleaned and validated all fields; no missing values were present.
- Converted admission and discharge dates to datetime format.
- Engineered key features, including:
  - Length of stay
  - Cost per day
- Conducted exploratory analysis using group-level summaries, distribution analysis, and variability metrics (mean, standard deviation, IQR).

---

## Findings

### Billing Amounts
- Average billing amounts were tightly clustered across age groups, admission types, medical conditions, and insurance providers.
- Differences between groups were modest, typically on the order of a few hundred dollars.
- Chronic conditions (e.g., obesity, diabetes) showed slightly higher average billing, though overall variation remained limited.

### Cost Per Day
- Cost per day was similarly consistent across demographic, clinical, and operational categories.
- Distribution analysis revealed a right-skewed tail, indicating a small number of admissions with unusually high daily costs.
- Overall variability in cost intensity was low, suggesting standardized per-day cost structures.

---

## Interpretation
The analysis indicates that billing in this dataset is highly standardized, with limited variation across observable patient and admission characteristics. Both average costs and cost variability were relatively uniform across groups, suggesting predictable billing practices rather than heterogeneous risk profiles.

While this consistency may reflect effective cost controls and standardized pricing structures, efficiency and value cannot be directly assessed without outcome measures or external benchmarks.

---

## Limitations
- The dataset is synthetic and may not reflect causal relationships present in real-world healthcare systems.
- No clinical outcomes or hospital performance benchmarks were available.
- Analysis focused on univariate and descriptive methods rather than predictive modeling.

---

## Tools Used
- Python (pandas, NumPy, matplotlib)
- Exploratory data analysis and feature engineering
