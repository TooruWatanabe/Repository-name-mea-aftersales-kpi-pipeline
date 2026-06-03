#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
dealer_wide.xlsx (all sheets) → dealer_tableau_2026_all.csv

Tableau最適化版（全シート対応）
- 2026年固定
- Jan〜Decのみ（Total除外）
- value_raw削除（数値のみ）
- 列名整理
- source_sheet（シート名）列を追加
"""

import re
import argparse
from pathlib import Path
import pandas as pd

YEAR_FIXED = 2026
MONTHS = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]


def _norm(s):
    return re.sub(r"\s+", " ", str(s).strip())


_num_re = re.compile(r"[-+]?\d*\.?\d+")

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
        return float(s)  # %は 89 -> 89（必要なら /100）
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


def parse_one_sheet(df, sheet_name: str) -> pd.DataFrame:
    """
    Parse one worksheet (one dealer report) into tidy rows.
    """
    dealer = get_meta(df, "Dealer Name")
    branch = get_meta(df, "Branch Name")
    country = get_meta(df, "Country")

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
            # 月ブロックが終わったら止める（Jan〜Decが続く前提）
            if months:
                break

    if not months:
        return pd.DataFrame()

    label_cols = list(range(0, jan_col))

    data = df.iloc[hr + 1:].copy().fillna("")
    data = data.map(_norm)
    data = data[~(data == "").all(axis=1)]
    if data.empty:
        return pd.DataFrame()

    data = data.iloc[:, label_cols + month_cols]

    # ラベル階層（左側）を前方補完
    for c in range(len(label_cols)):
        data.iloc[:, c] = data.iloc[:, c].replace("", pd.NA).ffill().fillna("")

    # 左側の列数に応じて名前を付ける（最大3階層想定、超えたら level4..）
    base_names = ["Category", "Series", "Type"]
    level_names = []
    for i in range(len(label_cols)):
        level_names.append(base_names[i] if i < len(base_names) else f"level{i+1}")

    data.columns = level_names + months

    long_df = data.melt(id_vars=level_names, var_name="Month", value_name="Value")
    long_df["Value"] = long_df["Value"].apply(to_numeric)
    long_df = long_df.dropna(subset=["Value"])

    # 固定列追加
    long_df.insert(0, "source_sheet", sheet_name)
    long_df.insert(1, "Dealer", dealer)
    long_df.insert(2, "Branch", branch)
    long_df.insert(3, "Country", country)
    long_df.insert(4, "Year", YEAR_FIXED)

    # 列順（存在する階層列を動的に含める）
    cols = ["source_sheet", "Dealer", "Branch", "Country", "Year", "Month"] + level_names + ["Value"]
    long_df = long_df[cols]

    return long_df


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", default="dealer_wide.xlsx", help="Input Excel path")
    ap.add_argument("--output", default="dealer_tableau_2026_all.csv", help="Output CSV path")
    args = ap.parse_args()

    in_path = Path(args.input)

    # 全シート読み込み
    sheets = pd.read_excel(in_path, sheet_name=None, header=None, dtype=str)

    all_parts = []
    for sheet_name, df in sheets.items():
        df = df.fillna("")
        part = parse_one_sheet(df, sheet_name)
        if not part.empty:
            all_parts.append(part)

    out_df = pd.concat(all_parts, ignore_index=True) if all_parts else pd.DataFrame()
    out_df.to_csv(args.output, index=False, encoding="utf-8-sig")

    print(f"Done: {args.output}")
    print(f"Sheets read: {len(sheets)}, Sheets output: {len(all_parts)}, Rows: {len(out_df):,}")


if __name__ == "__main__":
    main()