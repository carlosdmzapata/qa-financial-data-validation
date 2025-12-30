import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from scripts.data_validation import validate_transactions

def test_transaction_validation():
    errors = validate_transactions("data/transactions.csv")
    assert len(errors) > 0

