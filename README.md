# OECD FDI Income Indicators — Empirical Triangulation Analysis

> **Author:** Yusuf Onur Simsek  
> **Dataset:** OECD DAF/INV FDI Income Indicators (2023–2024)  
> **Scope:** 38 OECD countries · ~10,344 observations · Multi-sector  
> **Analysis Stack:** Python 3.x · pandas · statsmodels · scikit-learn · semopy · SQL Server (OECDFDI)

---

## One-Sentence Scientific Verdict

> *This study demonstrates strong structural-econometric consistency across multiple methods; however, due to its limited temporal dimension (T=2), it should be evaluated as an association-based empirical analysis rather than a panel causal study.*

---

## What This Project Is

A **multi-method econometric study** of OECD FDI income indicators applying four distinct modelling frameworks — SEM, Logistic Regression, First-Difference OLS, and Pseudo-Panel analysis — demonstrating that the same structural pattern replicates consistently across all methods.

| | |
|---|---|
| **This IS** | A structural consistency / empirical triangulation study |
| **This is NOT** | A causal panel study or a high-predictive-power ML model |

---

## Deliverables

| File | Description |
|------|-------------|
| `OECD_FDI_Analysis_Report_EN.pdf` | Full English research report (~16 pages, incl. Canada anomaly) |
| `OECD_FDI_Analiz_Raporu_TR.pdf` | Full Turkish research report (~16 pages, incl. Canada anomaly) |
| `OECD_FDI_Dashboard.xlsx` | 6-sheet Excel dashboard with cluster data, model results, Canada deep-dive |
| `README.md` | This file |

---

## Project Structure

```
OECD-FDI-Income/
│
├── OECD_FDI_Clustered_Final.xlsx          # Master dataset (all modelling stages)
│
├── Analysis/
│   ├── imputed_step/                      # Pre-imputation analysis (NB 01–06)
│   │   ├── 01_DescriptiveStatistic.ipynb
│   │   ├── 02_DescriptiveStatiscticAccordingToCountries.ipynb
│   │   ├── 03_DescriptiveStatisticAccordingToSectors.ipynb
│   │   ├── 04_DescriptiveStatisticPerYear.ipynb
│   │   ├── 05_InferentialStatistic.ipynb
│   │   └── 06_ImputationProcess.ipynb
│   │
│   ├── imputed_analysing/                 # Post-imputation analysis (NB 01–12)
│   │   ├── 01–04_DescriptiveStatistic*.ipynb
│   │   ├── 05_DistributionTypes.ipynb
│   │   ├── 06–07_InferentialStatistic*.ipynb
│   │   ├── 08_Clustering.ipynb
│   │   └── 09–12_SegmentAnalysis*.ipynb
│   │
│   └── Models/
│       ├── 01_GeneralRegressionModel.ipynb     # OLS, SEM, robustness checks
│       ├── 02_LogisticRegressionModels.ipynb   # Cluster-wise logit models
│       ├── 03_PseudoPanelModel.ipynb           # First-difference & pseudo-panel
│       └── panel_first_difference_coefficients.png
│
├── OECD_FDI_Analysis_Report_EN.pdf
├── OECD_FDI_Analiz_Raporu_TR.pdf
├── OECD_FDI_Dashboard.xlsx
└── README.md
```

---

## Dataset Overview

| Dimension | Detail |
|-----------|--------|
| Source | OECD.Stat — DAF/INV FDI Income Indicators Module |
| Observations | ~10,344 (country × sector × year rows) |
| Countries | 38 OECD member states |
| Time Period | 2023–2024 (T = 2) |
| Primary Key | CountryCode × Sector × Year |
| Missing Data | MICE (Bayesian Ridge) + IHS transformation for YoY_Growth |
| Outlier Treatment | Winsorisation at 1st–99th percentile for Phantom variables |
| Significance Level | α = 0.01 (more stringent than conventional 0.05) |

### Key Variables

| Variable | Description | Distribution | Role |
|----------|-------------|--------------|------|
| `Inward` | Inward FDI income (USD, excl. SPEs) | Right-skewed | Structural |
| `Outward` | Outward FDI income (USD, excl. SPEs) | Right-skewed | Structural |
| `Net_Balance` | Inward − Outward | Laplace-like | **★ Primary Driver** |
| `Real_ROU` | Return on Underlying Investment | ~Normal | Null predictor |
| `Phantom_RSP` | Phantom round-trip share | Heavy-tailed (skew=4.51, kurt=26.38) | Cluster feature |
| `Phantom_Percentage` | Phantom share % | Extreme (skew=-28.94, kurt=925.34) | Cluster feature |
| `YoY_Growth` | Year-on-Year growth rate | Cauchy-like (skew=8.16, kurt=85.55) | **Dependent variable** |
| `Net_Balance_Change` | ΔNet Balance | Laplace | FD predictor |

---

## Canada (CAN) Anomaly — Key Finding

> ⚠️ Canada forms Country_Quality_Cluster = 1 with **n=2 observations only**, isolated from all other OECD economies.

### Root Cause
Canada cannot yet separately report Special Purpose Entities (SPEs) in bilateral/sectoral FDI statistics under OECD BMD4 standards. The OECD official metadata states:

> *"FDI transactions and positions by partner country and by industry include resident SPEs, which cannot yet be reported separately."*

This causes `Real_ROU → NaN → 0` via zero-imputation, making K-Means classify Canada as a "zero real investment" transit economy — which misrepresents it economically.

### Macroeconomic Context
| Factor | Explanation |
|--------|-------------|
| Strict Inward FDI restrictions | Investment Canada Act → G7-high OECD FDI Restrictiveness Index |
| High outward FDI | CPP, OTPP pension funds + energy/mining corps invest heavily abroad |
| Volatility | 2023–2024 global uncertainty caused sudden pauses in outflows → YoY_Growth avg = **1.55** (vs. dataset mean **0.18**) |
| Net Balance | Mean = **-4.81** (vs. dataset mean ≈ -0.18) |

### Model Handling
| Model | Canada Status | Reason |
|-------|---------------|--------|
| SEM / Path Analysis | ✅ Included | Continuous vars only; no cluster labels |
| Logit — Country Quality | ❌ Excluded | n=2 → Perfect Separation risk |
| Logit — Country/Sector Volume | ✅ Included | Sufficient observations in Vol. Cluster 1 |
| First-Difference OLS | ✅ Included | FD removes time-invariant heterogeneity |
| Pseudo-Panel | ✅ Included | Valid Country Volume cohort |

**Scientific interpretation:** The K-Means isolation is a correct algorithmic response to a structural data artefact, not economic misclassification. Canada remains a productive advanced economy; the Cluster 1 label should be read as **"SPE-reporting-constrained"**, not "Financial Transit Economy."

---

## Analytical Pipeline

### Stage 1 — Descriptive Statistics
Country-level, sector-level, and temporal disaggregation with histogram, box plot, violin, and lollipop chart visualisations.

### Stage 2 — Inferential Statistics
Pearson/Spearman correlation, ANOVA (F=1.06, p=0.39 for Sector→Net_Balance), chi-square, Welch's t-test, Mann-Whitney U. Normality rejected for all variables (Shapiro-Wilk, KS).

### Stage 3 — Imputation (MICE)
| Variable Group | Strategy |
|----------------|----------|
| Inward, Outward, Net_Balance, Real_ROU | MICE / Bayesian Ridge (joint, max_iter=10) |
| Phantom_RSP, Phantom_Percentage | Winsorise 1–99% → MICE |
| YoY_Growth | IHS transform → MICE → sinh() back-transform |

### Stage 4 — Cluster Analysis (K-Means, all p<0.05 via ANOVA + Kruskal-Wallis)
| Set | k | Profiles |
|-----|---|----------|
| Country Volume | 2 | Balanced Economies (n=1,583) vs Global Capital Hubs (n=141) |
| Country Quality | 2 | Stable (n=1,722) vs ⚠️ Canada anomaly (n=2, excluded from inference) |
| Sector Volume | 3 | High / Medium / Low-volume (n=318–825) |
| Sector Quality | 2 | Hybrid vs Real Production sectors (n=206/1,518) |

### Stage 5 — Segment Analysis
Point estimation + bootstrap CIs, non-parametric tests, VIF, partial correlation across all cluster combinations.

---

## Econometric Models

### Model 1 — SEM / General Regression (NB-01)
- Path-analytic SEM (multicollinearity resolved via SEM)
- **Net_Balance → YoY_Growth: dominant, stable structural path**
- Real_ROU: not significant in any specification

### Model 2 — Logistic Regression (NB-02)
- Binary DV: positive IHS-transformed YoY growth
- 4 cluster-segmented models; largest cluster = reference
- AUC/pseudo-R² limited (explanatory design)

### Model 3 — First-Difference & Pseudo-Panel (NB-03)

| Metric | Model A ★ | Model B |
|--------|-----------|---------|
| R² | 0.0702 | 0.0707 |
| Adj. R² | **0.0678** | 0.0671 |
| AIC | **2077.02** | 2078.61 |
| BIC | **2090.99** | 2097.24 |
| ΔNet_Balance (β) | **0.047, p<0.001** | 0.047, p<0.001 |
| ΔReal_ROU (β) | — | 0.007, p=0.665 |
| Country Vol. Cluster | p=0.472 | p=0.507 |

**Model A preferred by both AIC and BIC.** Flow-dominated structure confirmed.

---

## Triangulation Summary

| Finding | SEM | Logit | FD-OLS | Pseudo-Panel | Verdict |
|---------|-----|-------|--------|--------------|---------|
| Net_Balance → YoY Growth | ✔ | ✔ | ✔ β=0.047*** | ✔ between-cohort | **★ FULLY REPLICATED** |
| Real_ROU insignificance | ✔ | ✔ | ✔ p=0.665 | ✔ | **★ FULLY REPLICATED** |
| Volume cluster effects | — | Partial | ✘ | Between-cohort | PARTIAL |
| Causal identification | ✘ | ✘ | ✘ T=2 | ✘ T=2 | NOT ACHIEVED |

---

## Publishability

| Framing | Verdict |
|---------|---------|
| Causal Panel Study | ❌ Not applicable — T=2 |
| High-Prediction ML Model | ❌ Not applicable |
| **Structural Consistency Study** | ✅ **Publishable** |
| **Empirical Triangulation Study** | ✅ **Publishable** |

**Recommended outlets:** Journal of International Money and Finance · International Business Review · Applied econometrics journals · OECD policy reports · SSRN working papers

---

## Strengths

- Net Balance dominance replicates across all 4 model families
- Real_ROU null replicates across all 4 model families
- Canada anomaly correctly identified, qualitatively explained, and appropriately handled
- HC3 robust SE throughout; alternative specs and cohort definitions tested
- All clusters statistically validated (ANOVA + Kruskal-Wallis, p<0.05)
- Variable-specific imputation strategies; α=0.01 throughout

## Limitations

- T=2: causal panel identification not achievable
- All models measure association, not causation (no IV/RDD/DID)
- R²~7%, AUC limited (explanatory design)
- Country_Quality_Cluster=1: n=2 (Canada), excluded from Quality logit
- Country coverage: 5–50 obs per country
- Between-cohort variance dominates within-cohort variation

---

## Technical Requirements

```bash
pip install pandas numpy scipy statsmodels scikit-learn semopy openpyxl matplotlib seaborn

# Database: SQL Server LocalDB — OECDFDI database
# View: v_Optimized_FDI
# Driver: ODBC Driver 17 for SQL Server
# random_state=42 throughout
```

---

*Last updated: May 2026 · Yusuf Onur Simsek*
