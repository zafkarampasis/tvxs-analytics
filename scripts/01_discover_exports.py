"""
TVXS Social Intelligence Platform (TSIP)

Module:
01_discover_exports.py

Purpose:
Discover Meta Business Suite exports and inspect their structure.
"""

from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_INBOX = PROJECT_ROOT / "raw" / "inbox"


def main():

    print("=" * 70)
    print("TVXS Analytics - Export Discovery")
    print("=" * 70)
    print()

    csv_files = sorted(RAW_INBOX.glob("*.csv"))

    print(f"Found {len(csv_files)} CSV files\n")

    for file in csv_files:

        print("-" * 70)
        print(file.name)

        try:
            df = pd.read_csv(file, nrows=5)

            print(f"Rows inspected : {len(df)}")
            print(f"Columns ({len(df.columns)}):")

            for column in df.columns:
                print(f"   • {column}")

        except Exception as e:
            print(f"ERROR: {e}")

        print()


if __name__ == "__main__":
    main()