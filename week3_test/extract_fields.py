import json
import sys


def extract_fields(data):
    return {
        "scan_id": data.get("scan_id"),
        "target_ip": data.get("target", {}).get("ip"),
        "status": data.get("status"),
        "top_finding_cve": data.get("findings", [{}])[0].get("cve"),
        "analyst": data.get("scanned_by", {}).get("analyst"),
    }


def main():
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <json_file>")
        sys.exit(1)

    filepath = sys.argv[1]

    try:
        with open(filepath, "r") as f:
            data = json.load(f)
    except FileNotFoundError:
        print(f"Error: file '{filepath}' not found.")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"Error: '{filepath}' is not valid JSON ({e})")
        sys.exit(1)

    fields = extract_fields(data)

    print("--- Extracted Scan Fields ---")
    for key, value in fields.items():
        print(f"{key:15}: {value}")


if __name__ == "__main__":
    main()
