"""Runs a .sql file on sites.db. Usage: python src/run_sql.py sql/your_query.sql"""
import sqlite3
import sys

import pandas as pd

conn = sqlite3.connect("sites.db")
with open(sys.argv[1]) as f:
    query = f.read()
print(pd.read_sql_query(query, conn).to_string(index=False))
conn.close()
