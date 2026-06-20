#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
All country Excel files (*.xlsx) → unified MEA KPI long-format CSV

Example:
data_raw/
  Saudi.xlsx
  UAE.xlsx
  Morocco.xlsx

Output:
data_processed/mea_kpi_all_2026.csv

Features:
- Reads all .xlsx files in input directory
- Reads all sheets in each workbook
- Converts wide monthly format to long format
- Adds source_file and country_from_file columns
- Excludes temporary Excel files starting with "~$"
"""

import re
import argparse
from pathlib import Path
import pandas as pd

YEAR_FIXED = 2026
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

_num_re = re.compile(r"[-+]?\d*\.?\d+")


def _norm(s):
    return re.sub(r"\s+", " ", str(s).strip())


def to_numeric(x):
    s = _norm(x)
    if s == "" or s.lower() in {"na", "n/a", "null", "-"}:
        return None

    is_pct = s.endswith("%")
    s = s.replace("$", "").replace(",", "").replace(" ", "")

    if is_pct:
        s = s[:-1]

    if not _num_re.fullmatch(s):
        return None

    try:
        return float(s)
    except Exception:
        return None


def find_month_header(df):
    for r in range(len(df)):
        row = [_norm(x) for x in df.iloc[r].tolist()]
        for c, v in enumerate(row):
            if v == "Jan":
                return r, c
    return None, None


def get_meta(df, key, search_rows=80):
    key = _norm(key)
    max_r = min(search_rows, len(df))

    for r in range(max_r):
        row = [_norm(x) for x in df.iloc[r].tolist()]
        for c, v in enumerate(row):
            if v == key:
                for cc in range(c + 1, len(row)):
                    if row[cc] != "":
                        return row[cc]
                return ""
    return ""


def parse_one_sheet(df, sheet_name: str, source_file: str, country_from_file: str) -> pd.DataFrame:
    dealer = get_meta(df, "Dealer Name")
    branch = get_meta(df, "Branch Name")
    country = get_meta(df, "Country")

    if country == "":
        country = country_from_file

    hr, jan_col = find_month_header(df)
    if hr is None:
        return pd.DataFrame()

    header_row = [_norm(x) for x in df.iloc[hr].tolist()]

    months, month_cols = [], []
    for c in range(jan_col, len(header_row)):
        v = header_row[c]
        if v in MONTHS:
            months.append(v)
            month_cols.append(c)
        else:
            if months:
                break

    if not months:
        return pd.DataFrame()

    label_cols = list(range(0, jan_col))

    data = df.iloc[hr + 1:].copy().fillna("")
    data = data.applymap(_norm)
    data = data[~(data == "").all(axis=1)]

    if data.empty:
        return pd.DataFrame()

    data = data.iloc[:, label_cols + month_cols]

    for c in range(len(label_cols)):
        data.iloc[:, c] = data.iloc[:, c].replace("", pd.NA).ffill().fillna("")

    base_names = ["Category", "Series", "Type"]
    level_names = [
        base_names[i] if i < len(base_names) else f"level{i + 1}"
        for i in range(len(label_cols))
    ]

    data.columns = level_names + months

    long_df = data.melt(
        id_vars=level_names,
        var_name="Month",
        value_name="Value"
    )

    long_df["Value"] = long_df["Value"].apply(to_numeric)
    long_df = long_df.dropna(subset=["Value"])

    long_df.insert(0, "source_file", source_file)
    long_df.insert(1, "source_sheet", sheet_name)
    long_df.insert(2, "Dealer", dealer)
    long_df.insert(3, "Branch", branch)
    long_df.insert(4, "Country", country)
    long_df.insert(5, "Country_From_File", country_from_file)
    long_df.insert(6, "Year", YEAR_FIXED)

    cols = [
        "source_file",
        "source_sheet",
        "Dealer",
        "Branch",
        "Country",
        "Country_From_File",
        "Year",
        "Month",
    ] + level_names + ["Value"]

    return long_df[cols]


def parse_one_workbook(xlsx_path: Path) -> pd.DataFrame:
    source_file = xlsx_path.name
    country_from_file = xlsx_path.stem

    sheets = pd.read_excel(
        xlsx_path,
        sheet_name=None,
        header=None,
        dtype=str
    )

    all_parts = []

    for sheet_name, df in sheets.items():
        df = df.fillna("")
        part = parse_one_sheet(
            df=df,
            sheet_name=sheet_name,
            source_file=source_file,
            country_from_file=country_from_file
        )

        if not part.empty:
            all_parts.append(part)

    if all_parts:
        return pd.concat(all_parts, ignore_index=True)

    return pd.DataFrame()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--input-dir",
        default="data_raw",
        help="Directory containing country Excel files"
    )
    ap.add_argument(
        "--output",
        default="data_processed/mea_kpi_all_2026.csv",
        help="Output unified CSV path"
    )
    args = ap.parse_args()

    input_dir = Path(args.input_dir)
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    xlsx_files = sorted([
        p for p in input_dir.glob("*.xlsx")
        if not p.name.startswith("~$")
    ])

    if not xlsx_files:
        raise FileNotFoundError(f"No .xlsx files found in: {input_dir}")

    all_parts = []

    for xlsx_path in xlsx_files:
        print(f"Processing: {xlsx_path.name}")
        part = parse_one_workbook(xlsx_path)

        if not part.empty:
            all_parts.append(part)
            print(f"  Rows: {len(part):,}")
        else:
            print("  No valid rows found.")

    out_df = pd.concat(all_parts, ignore_index=True) if all_parts else pd.DataFrame()

    out_df.to_csv(
        output_path,
        index=False,
        encoding="utf-8-sig"
    )

    print("")
    print(f"Done: {output_path}")
    print(f"Files read: {len(xlsx_files)}")
    print(f"Rows output: {len(out_df):,}")

    if not out_df.empty:
        print("")
        print("Rows by country:")
        print(out_df.groupby("Country")["Value"].count())


if __name__ == "__main__":
    main()