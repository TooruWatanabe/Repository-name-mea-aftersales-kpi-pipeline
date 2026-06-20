# MEA Aftersales Data Platform

## Overview

This project demonstrates the evolution of an automotive aftersales KPI reporting workflow from a single-country Tableau reporting pipeline into a multi-country PostgreSQL-based analytics platform.

The solution standardizes monthly KPI reports collected from distributors across the Middle East and Africa (MEA) region, transforms wide-format Excel reports into analytics-ready datasets, loads them into PostgreSQL, and enables SQL-based analysis and Tableau reporting.

---

## Project Evolution

### Version 1 – Single Country KPI Pipeline

The initial version focused on transforming a Saudi Arabia distributor KPI report into a Tableau-ready dataset.

Workflow:

Wide Excel Report

↓

Python ETL

↓

Long Format CSV

↓

Dealer Location Data

↓

Vehicle Population Data (UIO)

↓

Tableau Dashboard

Main script:

* Saudi_wide.py

---

### Version 2 – Multi-Country Data Platform

Version 2 expands the workflow into a centralized analytics platform supporting multiple countries.

Workflow:

Saudi Arabia / UAE / Morocco / Jordan KPI Reports

↓

Python ETL

↓

Unified KPI Dataset

↓

PostgreSQL

↓

SQL Analytics

↓

Tableau Reporting

Main scripts:

* scripts/MEAwidetolong.py
* scripts/load_postgres.py

---

## Business Problem

Monthly KPI reports are submitted by distributors in wide-format Excel files.

Challenges include:

* KPI data spread across monthly columns
* Difficult dealer and country comparisons
* Time-consuming manual consolidation
* Limited scalability for analytics
* Tableau requires standardized datasets

---

## Version 1 Architecture

![Pipeline](docs/pipeline.png)

Wide Excel Reports

↓

Python ETL

↓

Long Format Dataset

↓

Dealer Location Data

↓

Vehicle Population Data (UIO)

↓

Tableau Dashboard

↓

Distributor Performance Review

---

## Before Transformation (Wide Format)

![Before](docs/Before.png)

Characteristics:

* Months stored as columns
* Human-friendly reporting format
* Difficult to aggregate and visualize

---

## After Transformation (Long Format)

![After](docs/After.png)

Characteristics:

* One KPI per row per month
* Easier aggregation
* Tableau-friendly structure
* Suitable for database loading

---

## PostgreSQL Data Platform

Version 2 loads KPI data from multiple MEA markets into PostgreSQL.

Countries included:

* Saudi Arabia
* United Arab Emirates
* Morocco
* Jordan

Results:

* 27,197 KPI records processed
* 4 countries integrated
* PostgreSQL analytics database created
* SQL analysis layer implemented

---

## SQL Analytics

The PostgreSQL database enables SQL-based KPI analysis.

### Country Record Count

![Country Record Count](screenshots/country_record_count.png)

### Dealer Count by Country

![Dealer Count](screenshots/dealer_count.png)

### KPI Category Breakdown

![Category Breakdown](screenshots/category_breakdown.png)

### Repair Orders Comparison by Country

![Repair Orders Comparison](screenshots/repair_order_comparison.png)

### Monthly Repair Orders Trend

![Monthly Repair Orders](screenshots/monthly_repair_orders.png)

---

## Tableau Dashboard

The transformed KPI dataset is combined with:

* Dealer location data
* Vehicle population data (UIO)

to support operational analysis.

![Dashboard](docs/MENA_DLR.png)

Dashboard examples:

* Repair Orders
* Model-wise KPI analysis
* Dealer contribution ratio
* UIO vs Repair Orders
* Geographic dealer distribution

---

## Technologies Used

* Python
* Pandas
* PostgreSQL
* SQLAlchemy
* SQL
* pgAdmin 4
* Tableau
* Excel

---

## Business Impact

This project supports distributor and dealer performance reviews.

Typical use cases:

* Identify underperforming dealers
* Compare KPI trends across markets
* Analyze service demand versus vehicle population
* Monitor monthly Repair Order trends
* Support data-driven discussions during field visits

---

## Project Structure

```text
mea-aftersales-data-platform/

├── README.md
│
├── Saudi_wide.py
│
├── scripts/
│   ├── MEAwidetolong.py
│   └── load_postgres.py
│
├── sql/
│   └── analysis_queries.sql
│
├── screenshots/
│   ├── country_record_count.png
│   ├── dealer_count.png
│   ├── category_breakdown.png
│   ├── repair_order_comparison.png
│   └── monthly_repair_orders.png
│
├── sample_data/
│   ├── Saudi_wide.xlsx
│   ├── dealer_UIO.xlsx
│   └── dealer_location_dummy.csv
│
├── output/
│   └── Saudi_long.csv
│
└── docs/
    ├── Before.png
    ├── After.png
    ├── MENA_DLR.png
    └── pipeline.png
```

---

## Data Disclaimer

This project uses synthetic data based on the structure of actual automotive aftersales KPI reports.

No confidential business data, customer information, or distributor-specific operational data is included in this repository.

---

## Future Enhancements

Planned next steps for this project:

* Containerize the ETL workflow using Docker
* Automate pipeline execution using Apache Airflow
* Implement automated monthly data ingestion
* Add data quality validation checks
* Extend analytics using PySpark and Databricks
* Explore cloud deployment options

---

## Author

Toru Watanabe

Automotive Operations Leader transitioning into Data Analytics and Data Engineering.

GitHub: https://github.com/TooruWatanabe
