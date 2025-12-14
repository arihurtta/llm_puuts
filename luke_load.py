import json
import requests
import pandas as pd
import re
import sys

# ----------------------------------------------------------
# Load query.json
# ----------------------------------------------------------
with open("query.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# ----------------------------------------------------------
# LUKE endpoint
# ----------------------------------------------------------
url = "https://statdb.luke.fi:443/PxWeb/api/v1/fi/LUKE/met/metryv/0100_metryv.px"

print("Sending POST to:", url)
print("Request JSON:", json.dumps(data, indent=2, ensure_ascii=False))

# ----------------------------------------------------------
# Send request
# ----------------------------------------------------------
rsp = requests.post(url, json=data)

print("\nSTATUS:", rsp.status_code)
print("CONTENT-TYPE:", rsp.headers.get("Content-Type", "<none>"))

# ----------------------------------------------------------
# Debug: print raw response (always!)
# ----------------------------------------------------------
print("\nRAW RESPONSE (first 1000 chars):")
print(rsp.text[:1000])
print("\n--- END RAW RESPONSE ---\n")

# If not JSON, do not continue
if "json" not in rsp.headers.get("Content-Type", ""):
    print("❌ ERROR: Response is not JSON. Cannot parse.")
    sys.exit(1)

# ----------------------------------------------------------
# Parse JSON
# ----------------------------------------------------------
try:
    json_data = rsp.json()
except Exception as e:
    print("❌ JSON PARSE ERROR:", e)
    sys.exit(1)

# ----------------------------------------------------------
# Extract column names
# ----------------------------------------------------------
api_columns = json_data["columns"]

# Match number of keys returned
sample_key_len = len(json_data["data"][0]["key"])

real_col_names = [c["text"] for c in api_columns[:sample_key_len]]
real_col_names.append("value")

# ----------------------------------------------------------
# Build rows
# ----------------------------------------------------------
rows = []
for item in json_data["data"]:
    keys = item["key"]
    value = item["values"][0]

    if value == "..":
        value = None
    else:
        try:
            value = float(value)
        except:
            pass

    row = keys + [value]
    rows.append(row)

# ----------------------------------------------------------
# Create DataFrame
# ----------------------------------------------------------
df = pd.DataFrame(rows, columns=real_col_names)

# ----------------------------------------------------------
# Parse week if column contains YYYY-WW-type data
# ----------------------------------------------------------
week_col_candidates = [c for c in df.columns if re.match(r"(?i).*week.*", c)]
if week_col_candidates:
    week_col = week_col_candidates[0]

    df["year"] = df[week_col].str.extract(r"(\d{4})").astype(int)
    df["week_number"] = df[week_col].str.extract(r"W(\d{2})").astype(int)

# ----------------------------------------------------------
# Save JSONL
# ----------------------------------------------------------
jsonl_path = "output.jsonl"
with open(jsonl_path, "w", encoding="utf-8") as f:
    for record in df.to_dict(orient="records"):
        f.write(json.dumps(record, ensure_ascii=False) + "\n")

print(f"\nSaved JSONL to: {jsonl_path}")

print("\n=== DataFrame head and tail===")
print(df.head(20))
print(df.tail(20))
print("\nDone.")
