import os
from pathlib import Path

import pandas as pd
from sqlalchemy import create_engine, text
from sqlalchemy.engine.url import make_url
import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT
from psycopg2 import sql

CSV_FILE = Path('supply_chain_cleaned.csv')
TABLE_NAME = 'supply_chain'

# Update these values or set matching environment variables
DB_HOST = os.getenv('PG_HOST', 'localhost')
DB_PORT = os.getenv('PG_PORT', '5432')
DB_USER = os.getenv('PG_USER', 'postgres')
DB_PASSWORD = os.getenv('PG_PASSWORD', 'root')
DB_NAME = os.getenv('PG_DATABASE', 'supply_chain')


def create_database_if_missing(connection_url: str) -> None:
    url = make_url(connection_url)
    dbname = url.database
    if not dbname:
        raise ValueError('Database name must be present in the connection URL.')

    admin_url = url.set(database='postgres')
    admin_engine = create_engine(admin_url)

    with admin_engine.connect() as conn:
        result = conn.execute(
            text("SELECT 1 FROM pg_database WHERE datname = :name"),
            {'name': dbname},
        )
        if result.scalar() is None:
            print(f"Database '{dbname}' does not exist. Creating it...")
            conn.execution_options(isolation_level='AUTOCOMMIT').execute(
                text(f'CREATE DATABASE "{dbname}"')
            )
        else:
            print(f"Database '{dbname}' already exists.")


def load_data(csv_path: Path) -> pd.DataFrame:
    if not csv_path.exists():
        raise FileNotFoundError(f"CSV file not found: {csv_path}")

    df = pd.read_csv(csv_path)
    df['Discount'] = df['Discount'].fillna(0)
    df['Carrier'] = df['Carrier'].fillna('Unspecified')
    return df


def write_to_postgres(df: pd.DataFrame, connection_url: str, table_name: str) -> None:
    engine = create_engine(connection_url)
    df.to_sql(table_name, engine, if_exists='replace', index=False, method='multi')
    print(f"Wrote {len(df)} rows to '{table_name}' in PostgreSQL.")


if __name__ == '__main__':
    postgres_url = (
        f'postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}'
    )

    print('Loading CSV from', CSV_FILE)
    df = load_data(CSV_FILE)

    print('Using PostgreSQL URL:', postgres_url)
    create_database_if_missing(postgres_url)

    write_to_postgres(df, postgres_url, TABLE_NAME)
    print('Done.')
