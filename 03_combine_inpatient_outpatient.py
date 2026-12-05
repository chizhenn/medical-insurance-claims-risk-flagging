"""Combine processed inpatient and outpatient claims into one dataset."""
from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parent

inpatient = pd.read_csv(DATA / "processed_inpatient.csv", header=0)
outpatient = pd.read_csv(DATA / "processed_outpatient.csv", header=0)

# Columns that only exist for inpatient visits (e.g. length of stay)
inpatient_only_cols = [
    "normalized_los",
    "normalized_claim/day",
    "target_output_claim/day",
    "benchmark_mild_claim/day",
    "benchmark_extreme_claim/day",
    "flag_top5_los",
]
for col in inpatient_only_cols:
    outpatient[col] = ""

combined = pd.concat([inpatient, outpatient], ignore_index=True)
combined = combined.sort_values(by="visit_type", ignore_index=True)
combined.to_csv(DATA / "processed_outpatient_inpatient.csv", index=False)
print(f"Saved {len(combined)} rows to {DATA / 'processed_outpatient_inpatient.csv'}")
