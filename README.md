# Banking Transaction Data Quality Checker

This project validates banking transaction data using Python and stores valid records in PostgreSQL.

### Technologies Used
- Python
- CSV
- PostgreSQL
- SQL
- Git and GitHub

### How It Works
1. Read transaction data from a CSV file.
2. Validate transaction amounts and transaction types.
3. Separate valid and invalid records.
4. Generate a validation report with error reasons.
5. Log validation activities and errors.
6. Load valid transactions into PostgreSQL.
7. Run SQL queries to analyse transaction data.

### Project Structure
- `data/` – Raw data, validated records, error reports and logs.
- `scripts/` – Python validation and loading scripts.
- `sql/` – Database table creation and analysis queries.

### Key Results
- Processed 10 banking transactions.
- Identified 7 valid transactions.
- Detected 3 invalid transactions.
- Generated a validation report.
- Successfully loaded 7 valid transactions into PostgreSQL.

This project helped me understand data validation, error handling, logging and database loading in a basic data pipeline.