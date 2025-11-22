import json
from datetime import datetime
import math

# Load mapping.json
with open("mapping.json", "r", encoding="utf-8") as f:
    mappings_data = json.load(f)

# Create a reverse mapping from JSON column names to mapping keys
column_to_key = {
    "Hinta-alue": "MPKH",
    "Hakkuutapa": "HAKT",
    "Puutavaralaji": "PTL"
}

def map_codes(record):
    """Replace codes with human-readable descriptions."""
    mapped = record.copy()
    for col, key in column_to_key.items():
        if col in mapped and key in mappings_data:
            code_mapping = mappings_data[key]["mapping"]
            mapped[col] = code_mapping.get(str(mapped[col]), mapped[col])
    return mapped

def enrich_week(week_code):
    """Convert ISO week code like '2020W01' to human-readable week and start date."""
    year = int(week_code[:4])
    week = int(week_code[5:])
    week_start = datetime.fromisocalendar(year, week, 1).date()
    human_readable = f"Week {week}, {year}"
    return human_readable, str(week_start)

# Process the JSONL file
with open("output.jsonl", "r", encoding="utf-8") as infile, \
     open("enriched_output.jsonl", "w", encoding="utf-8") as outfile:
    
    for line in infile:
        if line.strip():
            record = json.loads(line)
            # Map codes to human-readable
            record = map_codes(record)
            # Enrich week
            week_human, week_start = enrich_week(record["Viikko"])
            record["Viikko"] = week_human
            record["week_start"] = week_start
            # Normalize NaN to null
            if "value" in record and (record["value"] is None or (isinstance(record["value"], float) and math.isnan(record["value"]))):
                record["value"] = None
            # Reorder fields
            ordered_record = {
                "Viikko": record.get("Viikko"),
                "Hinta-alue": record.get("Hinta-alue"),
                "Hakkuutapa": record.get("Hakkuutapa"),
                "Puutavaralaji": record.get("Puutavaralaji"),
                "value": record.get("value"),
                "week_start": record.get("week_start")
            }
            json.dump(ordered_record, outfile, ensure_ascii=False)
            outfile.write("\n")
