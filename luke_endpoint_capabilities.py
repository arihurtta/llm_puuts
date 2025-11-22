import json
import requests
from datetime import datetime

LUKE_API_URL = "https://statdb.luke.fi:443/PxWeb/api/v1/fi/LUKE/met/metryv/0100_metryv.px"

def fetch_and_store_api_info(url, filename="luke_forest_endpoint.json"):
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()

        metadata = {
            "api_url": url,
            "title": data.get("title", ""),
            "fetched_at": datetime.utcnow().isoformat(),
            "dimensions": []
        }

        for var in data.get("variables", []):
            values = var["values"]
            value_texts = var.get("valueTexts", values)
            
            # Prepare a trimmed preview for console
            preview_values = values[:5] + (["..."] if len(values) > 10 else []) + values[-5:]
            preview_texts = value_texts[:5] + (["..."] if len(value_texts) > 10 else []) + value_texts[-5:]
            
            metadata["dimensions"].append({
                "code": var["code"],
                "description": var["text"],
                "values": values,
                "value_texts": value_texts,
                "time_dimension": var.get("time", False)
            })

            print(f"Dimension: {var['code']} - {var['text']}")
            print(f"Preview values: {preview_values}")
            print(f"Preview texts:  {preview_texts}")
            print("-" * 60)

        # Save full metadata to JSON
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(metadata, f, ensure_ascii=False, indent=2)

        print(f"\nFull API metadata saved to {filename}")
        return metadata

    except requests.RequestException as e:
        print(f"Failed to fetch API metadata: {e}")
        return None

if __name__ == "__main__":
    fetch_and_store_api_info(LUKE_API_URL)
