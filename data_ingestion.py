"""
BlueStock Fintech - Day 1
Load and inspect all CSV datasets in data/raw.
Also explore fund master and validate scheme codes against NAV history.
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent
RAW_DIR = ROOT / "data" / "raw"

def find_column(df, candidates):
    """Find a column by case-insensitive exact or partial match."""
    normalized = {str(c).strip().lower().replace(" ", "_"): c for c in df.columns}
    for candidate in candidates:
        key = candidate.lower().replace(" ", "_")
        if key in normalized:
            return normalized[key]
    for candidate in candidates:
        key = candidate.lower().replace(" ", "_")
        for norm, original in normalized.items():
            if key in norm:
                return original
    return None

def main():
    csv_files = sorted(RAW_DIR.glob("*.csv"))
    if not csv_files:
        print(f"No CSV files found in: {RAW_DIR}")
        print("Copy the 10 company-provided CSV datasets into data/raw and run again.")
        return

    print(f"Found {len(csv_files)} CSV file(s). Expected by assignment: 10.")
    datasets = {}
    for path in csv_files:
        print("\n" + "=" * 80)
        print(f"FILE: {path.name}")
        try:
            df = pd.read_csv(path, low_memory=False)
            datasets[path.stem.lower()] = df
            print("Shape:", df.shape)
            print("\nDtypes:\n", df.dtypes.to_string())
            print("\nHead:\n", df.head().to_string())
            print("\nBasic anomaly checks:")
            print("Duplicate rows:", int(df.duplicated().sum()))
            print("Missing values by column:\n", df.isna().sum().to_string())
            print("Empty columns:", [c for c in df.columns if df[c].isna().all()])
        except Exception as exc:
            print(f"Could not read {path.name}: {exc}")

    # Locate likely fund-master and NAV-history files by filename.
    master = next((df for name, df in datasets.items()
                   if "fund_master" in name or ("fund" in name and "master" in name)), None)
    nav = next((df for name, df in datasets.items()
                if "nav_history" in name or ("nav" in name and "history" in name)), None)

    if master is None:
        print("\nFund master file not detected by filename. Rename it to fund_master.csv "
              "or adjust the detection logic.")
        return

    print("\n" + "=" * 80)
    print("FUND MASTER EXPLORATION")
    for label, candidates in {
        "Fund houses": ["fund_house", "fund house", "amc", "asset_management_company"],
        "Categories": ["scheme_category", "category", "fund_category"],
        "Sub-categories": ["scheme_sub_category", "sub_category", "subcategory"],
        "Risk grades": ["risk_grade", "risk", "riskometer", "risk_level"],
    }.items():
        col = find_column(master, candidates)
        if col:
            print(f"\nUnique {label} ({col}):")
            print(sorted(master[col].dropna().astype(str).unique().tolist()))
        else:
            print(f"\n{label}: matching column not found; inspect master columns: {list(master.columns)}")

    code_master = find_column(master, ["scheme_code", "amfi_code", "amc_scheme_code", "code"])
    if nav is None:
        print("\nNAV history file not detected. Place/rename it as nav_history.csv.")
    elif code_master is None:
        print("\nScheme code column not found in fund master. Inspect its column names.")
    else:
        code_nav = find_column(nav, ["scheme_code", "amfi_code", "amc_scheme_code", "code"])
        if code_nav is None:
            print("\nScheme code column not found in NAV history. Inspect its column names.")
        else:
            master_codes = set(pd.to_numeric(master[code_master], errors="coerce").dropna().astype("int64"))
            nav_codes = set(pd.to_numeric(nav[code_nav], errors="coerce").dropna().astype("int64"))
            missing = sorted(master_codes - nav_codes)
            print("\nAMFI SCHEME CODE VALIDATION")
            print("Unique codes in fund master:", len(master_codes))
            print("Unique codes in NAV history:", len(nav_codes))
            print("Codes in master but absent from NAV history:", len(missing))
            print("Missing codes (first 50):", missing[:50])
            print("Validation:", "PASS" if not missing else "REVIEW REQUIRED")

    print("\nNote: AMFI scheme codes are identifiers assigned to mutual-fund schemes. "
          "Do not assume the digits encode fund house/category; validate against source data.")

if __name__ == "__main__":
    main()
