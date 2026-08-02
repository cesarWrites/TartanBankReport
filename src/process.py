#!/usr/bin/env python3

import sys
import pandas as pd
from bank import Account, Ledger
from datetime import datetime
from pathlib import Path

current_date = datetime.now().strftime("%d%m%Y")

reports_dir = Path("reports")
reports_dir.mkdir(exist_ok=True)
filename = reports_dir / f"Report_{current_date}.txt"

PATH = sys.argv[1]
if(len(sys.argv) < 2):
    print("Provide a filepath")
    sys.exit(1)
ledger = Ledger()

transactions_df = pd.read_csv(PATH)
for account_id, type, amount in transactions_df.itertuples(index=False):
    transactions = ledger.apply(account_id, type, amount)
       
with open(filename, 'w', encoding="utf-8") as f:
    f.write("DAILY TRANSACTIONS REPORT \n")

    f.write("ACCOUNT BALANCES\n\n")

    f.write("*" * 10 + "\n")

    for account in ledger.accounts.values():
        f.write(
            f"Account Id {account.account_id}"
            f"{account.balance:,.2f}\n"
        )
        f.write("\n")
        f.write(
            f"TOTAL TRANSACTIONS PROCESSED: "
            f"{account.transaction_count}\n\n"
        )
        f.write("FLAGGED OR DECLINED WITHDRAWALS\n")
        f.write("-" * 10  + "\n\n")

        if not ledger.flagged:
            f.write("None\n")
        else:
            for item in ledger.flagged:
                f.write(
                    f"Account: {item['account_id']}\n"
                    f"Amount: ${item['amount']:,.2f}\n"
                    f"Type:{item['type']}\n"
                    f"Reason: {item['Declined']}\n\n"
                )
print(f"Report saved at {filename}")
