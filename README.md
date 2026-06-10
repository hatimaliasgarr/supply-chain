# Supply Chain Data Analysis Pipeline

![Supply Chain Project](gettyimages-2165251321-612x612.jpg)

## 📌 Overview
This repository contains a complete data pipeline and visualization project for supply chain analytics. It includes scripts to clean raw supply chain data, ingest it into a PostgreSQL database, and analyze it using Power BI.

## 📂 Project Structure
- **`main.py`**: A Python script that cleans the raw CSV data (`supply_chain_raw.csv`) by handling missing values (e.g., filling missing discounts with 0 and unspecified carriers). Outputs the cleaned dataset to `supply_chain_cleaned.csv`.
- **`load_to_postgres.py`**: A database ingestion script using SQLAlchemy and psycopg2. It connects to a PostgreSQL instance, creates the database if it doesn't exist, and bulk-loads the cleaned data into the `supply_chain` table.
- **`supply_chain.pbix`**: The Power BI dashboard file used for visualizing the supply chain metrics and generating insights.
- **`Supply_Chain_Report.pdf`**: An exported PDF report of the Power BI dashboard.
- **`supply_chain_raw.csv`**: The raw dataset containing initial supply chain records.
- **`supply_chain_cleaned.csv`**: The processed dataset ready for database ingestion.

## 🛠️ Prerequisites
- **Python 3.x**
- **PostgreSQL** installed and running locally or remotely.
- **Power BI Desktop** (to view or modify the `.pbix` dashboard).

## 🚀 Setup & Execution

### 1. Install Dependencies
Ensure you have the required Python libraries installed:
```bash
pip install pandas numpy matplotlib seaborn sqlalchemy psycopg2
```

### 2. Data Cleaning
Run the `main.py` script to process the raw data:
```bash
python main.py
```
*This will generate `supply_chain_cleaned.csv`.*

### 3. Database Ingestion
The ingestion script connects to PostgreSQL. You can customize the connection by setting the following environment variables (defaults are shown below):
- `PG_HOST` (default: `localhost`)
- `PG_PORT` (default: `5432`)
- `PG_USER` (default: `postgres`)
- `PG_PASSWORD` (default: `root`)
- `PG_DATABASE` (default: `supply_chain`)

Run the script to create the database and load the table:
```bash
python load_to_postgres.py
```

### 4. Visualization
- Open `supply_chain.pbix` in Power BI Desktop to interact with the dashboard.
- Alternatively, you can view the pre-generated `Supply_Chain_Report.pdf` for a quick summary of the insights.
