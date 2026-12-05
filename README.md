# Medical Insurance Claims Risk Flagging

Python pipeline that flags unusually high or suspicious medical insurance claims, producing target labels for a machine learning fraud-risk model.

> Built on confidential healthcare data, so this repo contains code only.

**Tech stack:** Python, pandas, NumPy, scikit-learn, Matplotlib, Seaborn

## Files
| File | Purpose |
|---|---|
| `01_inpatient_processing.ipynb` | Clean, enrich and flag inpatient claims |
| `02_outpatient_processing.ipynb` | Clean, enrich and flag outpatient claims |
| `03_combine_inpatient_outpatient.py` | Merge inpatient and outpatient results |
| `04_combine_with_master.ipynb` | Merge with a second dataset and analyse risk drivers |
| `icd10.csv` | ICD-10 chapter reference |

## Method
- **Cleaning and EDA:** fixes formats, checks missing values and duplicates, and adjusts claims to today's value.
- **ICD-10 enrichment:** maps diagnosis codes to disease categories.
- **Normalisation:** log, RobustScaler, Z-score or min-max, chosen by each feature's skewness.
- **Outlier flag (0–2):** IQR on the high tail, calculated per diagnosis group.
- **Risk level (0–5):** counts red flags (top 5% claim/day, top 5% length of stay, same-day repeat claims, and frequent hospitals and practitioners).

## Run
Install `pandas numpy scikit-learn matplotlib seaborn jupyter`, put your claim files in this folder, and run files 01 → 04 in order.
