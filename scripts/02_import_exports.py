"""
TVXS Analytics

02_import_exports.py

Reads every Meta export automatically,
detects encoding
and reports basic information.
"""

from pathlib import Path
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parent.parent
INBOX = PROJECT_ROOT / "raw" / "inbox"


ENCODINGS = [
    "utf-8",
    "utf-8-sig",
    "utf-16",
    "utf-16-le",
    "utf-16-be",
    "latin1"
]


def read_csv_auto(path):

    last_error = None

    for enc in ENCODINGS:

        try:
            df = pd.read_csv(path, encoding=enc)

            return df, enc

        except Exception as e:

            last_error = e

    raise last_error


print("="*70)
print("TVXS Analytics")
print("Import Test")
print("="*70)

for file in sorted(INBOX.glob("*.csv")):

    print()
    print(file.name)

    try:

        df, enc = read_csv_auto(file)

        print(f"Encoding : {enc}")
        print(f"Rows     : {len(df)}")
        print(f"Columns  : {len(df.columns)}")

    except Exception as e:

        print("FAILED")
        print(e)