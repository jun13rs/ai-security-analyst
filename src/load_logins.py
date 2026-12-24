"""Loads the first 500,000 logins from the RBA dataset into logins.db."""
import sqlite3
import zipfile

import pandas as pd

ZIP_PATH = "data/rba-dataset.zip"
ROWS = 500_000

# Column name in the CSV -> shorter name in our table. Other columns are skipped.
COLUMNS = {
    "Login Timestamp": "login_time",
    "User ID": "user_id",
    "IP Address": "ip",
    "Country": "country",
    "Browser Name and Version": "browser",
    "OS Name and Version": "os",
    "Device Type": "device",
    "Login Successful": "success",
    "Is Attack IP": "is_attack_ip",
    "Is Account Takeover": "is_takeover",
}

# Read the CSV straight from the zip, because unzipped it is 9 GB.
# keep_default_na=False stops pandas from reading "NA" (Namibia) as a missing value.
with zipfile.ZipFile(ZIP_PATH) as z:
    with z.open("rba-dataset.csv") as f:
        logins = pd.read_csv(f, nrows=ROWS, usecols=list(COLUMNS), keep_default_na=False)

logins = logins.rename(columns=COLUMNS)

# SQLite has no true/false type, so store 1 and 0.
for col in ["success", "is_attack_ip", "is_takeover"]:
    logins[col] = logins[col].astype(int)

conn = sqlite3.connect("logins.db")
logins.to_sql("logins", conn, if_exists="replace", index=False)
conn.close()

print(f"Saved {len(logins)} logins to logins.db")
