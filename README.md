# MEA Aftersales KPI Pipeline

## Overview

This project demonstrates a Python-based ETL workflow used to standardize monthly aftersales KPI reports collected from distributors across the Middle East and Africa (MEA) region.

The original reports are provided in Excel format optimized for human review. This project transforms them into analytics-ready datasets for Tableau dashboards.

---

## Business Problem

Monthly KPI reports are submitted by distributors in wide-format Excel files.

Challenges:

- KPI data spread across monthly columns
- Difficult to compare dealers and countries
- Not suitable for Tableau analysis
- Additional dealer location and vehicle population data required for business insights

---

## Solution Architecture

![Pipeline](docs/pipeline.png)

Workflow:

Wide Excel Reports
→ Python ETL
→ Long Format Dataset
→ Dealer Location Data
→ Vehicle Population Data (UIO)
→ Tableau Dashboard
→ Distributor Performance Review

---

## Before Transformation (Wide Format)

Example of the original distributor report structure.

![Before](docs/Before.png)

Characteristics:

- Months stored as columns
- Human-friendly reporting format
- Difficult to aggregate and visualize

---

## Python ETL

Main processing steps:

- Read Excel files using Pandas
- Unpivot monthly columns (melt)
- Standardize KPI structure
- Generate Tableau-ready datasets

Key libraries:

```python
import pandas as pd
```

---

## After Transformation (Long Format)

Analytics-ready dataset.

![After](docs/After.png)

Characteristics:

- One row per KPI per month
- Easier aggregation
- Tableau-friendly structure

---

## Tableau Dashboard

The transformed KPI dataset is combined with:

- Dealer location data (latitude / longitude)
- Vehicle population data (UIO)

to support operational analysis.

![Dashboard](docs/MENA_DLR.png)

Dashboard examples:

- Repair Orders
- Model-wise KPI analysis
- Dealer contribution ratio
- UIO vs Repair Orders
- Geographic dealer distribution

---

## Technologies Used

- Python
- Pandas
- Excel
- Tableau

---

## Business Impact

This dashboard is used during distributor and dealer performance reviews.

Typical use cases:

- Identify underperforming dealers
- Compare KPI trends across markets
- Analyze service demand versus vehicle population
- Support data-driven discussions during field visits

---

## Project Structure

mea-aftersales-kpi-pipeline/

├── README.md

├── Saudi_wide.py

├── sample_data/

│   ├── Saudi_wide.xlsx

│   ├── dealer_UIO.xlsx

│   └── dealer_location_dummy.csv

├── output/

│   └── Saudi_long.csv

└── docs/

    ├── Before.png

    ├── After.png

    ├── MENA_DLR.png

    └── pipeline.png

---

## Future Enhancements

- Store transformed data in SQLite/PostgreSQL
- Automate ETL scheduling with Airflow
- Containerize the workflow using Docker
- Build a cloud-based reporting pipeline