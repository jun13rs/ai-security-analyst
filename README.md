# AI Security Analyst

Spots suspicious logins with SQL and explains them with AI. Work in progress.

## Plan

- [x] Load labelled login data into SQLite
- [ ] Flag suspicious logins with SQL rules
- [ ] Explain each finding with AI, using MITRE ATT&CK as the source
- [ ] Score the results against the labels and a plain AI model

## Data

[Login Data Set for Risk-Based Authentication](https://zenodo.org/record/6782156)
(Wiefling et al., 2022, CC BY 4.0). It is synthetic data modelled on real logins.
This project uses the first 500,000 rows.

`is_attack_ip` means the IP address was on a list of known attackers. It does not
prove that the login was an attack.

## Setup

1. Download `rba-dataset.zip` (1.1 GB) from the link above into a folder called `data`. Do not unzip it.
2. `pip install -r requirements.txt`
3. `python src/load_logins.py`
4. `python src/run_sql.py sql/peek.sql`

## Detection ideas

- Too many failed logins from one IP address, which could be password guessing
- A successful login from a country or device the user has never used before