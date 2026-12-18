import pandas as pd
from evidently import Report
from evidently.presets import DataDriftPreset

reference = pd.read_csv("data/churn_v1.csv")
current = pd.read_csv("data/churn_v2.csv")

# Standardize column names
current = current.rename(columns={"monthly_fee": "monthly_charges"})

# Exclude customer identifier
reference = reference.drop(columns=["customer_id"], errors="ignore")
current = current.drop(columns=["customer_id"], errors="ignore")

# Keep only common columns in the same order
common = reference.columns.intersection(current.columns)
reference = reference[common]
current = current[common]

report = Report(metrics=[DataDriftPreset()])
result = report.run(
    reference_data=reference,
    current_data=current
)

result.save_html("reports/drift_report.html")
print("SUCCESS: Drift report generated!")
