import logging

logging.basicConfig(
    filename="data/validation.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

import csv



valid_records = []
invalid_records = []
validation_errors = []
logging.info("Transaction validation started")

with open("data/transactions.csv", "r") as file:
    reader = csv.DictReader(file)
    fieldnames = reader.fieldnames

    for row in reader:
        errors = []

        amount = float(row["amount"])
        transaction_type = row["transaction_type"]

        if amount < 0:
            errors.append("Negative amount")
        elif amount == 0:
            errors.append("Zero amount")

        if transaction_type not in ["DEBIT", "CREDIT"]:
            errors.append("Invalid transaction type")

        if errors:
            invalid_records.append(row)
            logging.warning(
                f"Transaction {row['transaction_id']} failed: {', '.join(errors)}"
            )
            validation_errors.append({
                "transaction_id": row["transaction_id"],
                "error_reason": "; ".join(errors)
            })
        else:
            valid_records.append(row)


# Save valid records
with open("data/valid_transactions.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(valid_records)


# Save invalid records
with open("data/invalid_transactions.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(invalid_records)


# Save validation report
with open("data/validation_report.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["transaction_id", "error_reason"]
    )
    writer.writeheader()
    writer.writerows(validation_errors)


print("Validation completed!")
print("Valid records:", len(valid_records))
print("Invalid records:", len(invalid_records))
print("Validation errors:", len(validation_errors))
logging.info("Transaction validation completed")