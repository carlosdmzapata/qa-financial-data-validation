import pandas as pd

def validate_transactions(file_path):
    df = pd.read_csv(file_path)
    errors = []

    for index, row in df.iterrows():
        if pd.isna(row['amount']):
            errors.append(f"Row {index+1}: Null amount")

        elif row['amount'] <= 0:
            errors.append(f"Row {index+1}: Invalid amount ({row['amount']})")

        if row['account_type'] not in ['SAVINGS', 'CHECKING']:
            errors.append(f"Row {index+1}: Invalid account type")

    return errors

if __name__ == "__main__":
    errors = validate_transactions("data/transactions.csv")
    if errors:
        print("Errors found:")
        for error in errors:
            print(error)
    else:
        print("Data validated successfully")
