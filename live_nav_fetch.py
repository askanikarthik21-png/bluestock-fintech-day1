
"""
BlueStock Fintech - Day 1
Fetch verified mutual fund NAV data from mfapi.in
and save raw CSV snapshots.
"""

from pathlib import Path
from datetime import datetime, timezone
import requests
import pandas as pd

# Project directory
ROOT = Path(__file__).resolve().parent
RAW_DIR = ROOT / "data" / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)

# Verified MFAPI scheme codes
SCHEMES = {
    "HDFC_Large_Cap_Direct_Growth": {
        "code": "119018",
        "expected": "HDFC Top 100 Direct Growth"
    },
    "SBI_Large_Cap_Regular_Growth": {
        "code": "103504",
        "expected": "SBI Bluechip Regular Growth"
    },
    "ICICI_Prudential_Large_Cap_Regular_Growth": {
        "code": "108466",
        "expected": "ICICI Bluechip Regular Growth"
    },
    "Nippon_India_Large_Cap_Regular_Growth": {
        "code": "106235",
        "expected": "Nippon Large Cap Regular Growth"
    },
    "Axis_Large_Cap_Regular_Growth": {
        "code": "112277",
        "expected": "Axis Bluechip Regular Growth"
    },
    "Kotak_Large_Cap_Regular_Growth": {
        "code": "114458",
        "expected": "Kotak Bluechip Regular Growth"
    }
}


def fetch_scheme(file_name: str, scheme_info: dict) -> pd.DataFrame:

    scheme_code = scheme_info["code"]
    expected_name = scheme_info["expected"]

    url = f"https://api.mfapi.in/mf/{scheme_code}"

    print(f"\nFetching: {expected_name}")
    print(f"Scheme Code: {scheme_code}")

    response = requests.get(url, timeout=30)
    response.raise_for_status()

    payload = response.json()

    # Extract actual scheme metadata
    metadata = payload.get("meta", {})
    actual_name = metadata.get("scheme_name", "Unknown")
    fund_house = metadata.get("fund_house", "Unknown")

    nav_rows = payload.get("data", [])

    if not nav_rows:
        raise ValueError(
            f"No NAV records found for scheme code {scheme_code}"
        )

    # Convert NAV records into DataFrame
    df = pd.DataFrame(nav_rows)

    # Convert NAV and date columns
    df["nav"] = pd.to_numeric(df["nav"], errors="coerce")
    df["date"] = pd.to_datetime(
        df["date"],
        dayfirst=True,
        errors="coerce"
    )

    # Add traceability information
    df["scheme_code"] = scheme_code
    df["scheme_name"] = actual_name
    df["expected_scheme_name"] = expected_name
    df["fund_house"] = fund_house
    df["fetched_at_utc"] = datetime.now(
        timezone.utc
    ).isoformat()

    # Save raw NAV CSV
    output_file = RAW_DIR / f"{file_name}_{scheme_code}_nav.csv"

    df.to_csv(output_file, index=False)

    print("Actual Scheme Name:", actual_name)
    print("Fund House:", fund_house)
    print("NAV Records:", len(df))
    print("Saved:", output_file)

    return df


def main():

    successful = []
    failed = []

    for file_name, scheme_info in SCHEMES.items():

        try:
            df = fetch_scheme(file_name, scheme_info)

            successful.append({
                "scheme": file_name,
                "code": scheme_info["code"],
                "records": len(df)
            })

        except (requests.RequestException, ValueError, KeyError) as exc:

            failed.append({
                "scheme": file_name,
                "code": scheme_info["code"],
                "error": str(exc)
            })

            print("FAILED:", file_name, "-", exc)

    # Final summary
    print("\n" + "=" * 50)
    print("LIVE NAV FETCH SUMMARY")
    print("=" * 50)

    print("\nSuccessful Downloads:", len(successful))

    for item in successful:
        print(
            f"{item['scheme']} | "
            f"Code: {item['code']} | "
            f"Records: {item['records']}"
        )

    print("\nFailed Downloads:", len(failed))

    for item in failed:
        print(item)

    print("\nDay 1 NAV fetching completed.")


if __name__ == "__main__":
    main()
