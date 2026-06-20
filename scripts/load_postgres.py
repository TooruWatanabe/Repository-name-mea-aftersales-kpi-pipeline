#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import pandas as pd
from sqlalchemy import create_engine

CSV_PATH = "data_processed/mea_kpi_all_2026.csv"
TABLE_NAME = "fact_mea_kpi"

engine = create_engine(
    "postgresql+psycopg2://postgres@localhost:5432/mea_kpi_db"
)

df = pd.read_csv(CSV_PATH)

df.columns = [c.lower() for c in df.columns]

df.to_sql(
    TABLE_NAME,
    engine,
    if_exists="append",
    index=False
)

print(f"Done: loaded {len(df):,} rows into {TABLE_NAME}")