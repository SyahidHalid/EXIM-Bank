import json
import os
import pandas as pd
import numpy as np


# ============================================================
# LOCATION
# ============================================================

location = r"C:\Users\syahidhalid\Downloads\sme-intelligence-hub-v1.11 1\sme-intelligence-hub-v1.11\input"


# ============================================================
# FUNCTION TO LOAD JSON
# ============================================================

def load_json_dataframe(filename):

    file_path = os.path.join(location, filename)

    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    # JSON = list of records
    if isinstance(data, list):
        return pd.DataFrame(data)

    # JSON = dictionary
    elif isinstance(data, dict):

        # Find list values that can become a DataFrame
        for key, value in data.items():
            if isinstance(value, list):
                return pd.DataFrame(value)

        # If dictionary itself represents a single record
        return pd.DataFrame([data])

    else:
        raise ValueError(
            f"Unsupported JSON structure in {filename}: {type(data)}"
        )


# ============================================================
# LOAD JSON FILES
# ============================================================

a = load_json_dataframe("sme_golden_records.json")

b = load_json_dataframe("udx_run_summary.json")

c = load_json_dataframe("financing_potential_leads.json")

d = load_json_dataframe("intervention_potential_leads.json")


# ============================================================
# CHECK RESULTS
# ============================================================

print("a - SME Golden Records:", a.shape)
print("b - UDX Run Summary:", b.shape)
print("c - Financing Potential Leads:", c.shape)
print("d - Development Training Potential:", d.shape)

a.to_excel("sme_golden_records.xlsx", index=False)
b.to_excel("udx_run_summary.xlsx", index=False)
c.to_excel("financing_potential_leads.xlsx", index=False)
d.to_excel("intervention_potential_leads.xlsx", index=False)