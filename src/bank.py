class Account:
    def __init__(self, account_id: str):
        self.account_id = account_id
        self.balance = 0.0
        self.transaction_count = 0

    def withdraw(self, amount):
        try:
            self.balance -= amount
            self.transaction_count
            if(amount > self.balance):
                raise ValueError (f"Withdrawal Amount cannot be greater than balance")
        except ValueError as e:
            print(e)
    

    def deposit(self, amount):
        try:
            self.balance += amount
            self.transaction_count +=1
            if(amount < 0):
                raise ValueError(f"Depoist amount cannot be nevgative")
        except ValueError as e:
            print(e)
    
    

class Ledger:
    def __init__(self):
        self.accounts = {}
        self.flagged=[]
    
    def _get_or_create(self, account_id):
        clean_id = str(account_id).strip().upper()
    
        if clean_id not in self.accounts:
            self.accounts[clean_id] = Account(clean_id)
        
        return self.accounts[clean_id]

    def apply(self, account_id, type, amount):
        success = False
        account = self._get_or_create(account_id)
        # account = self.accounts[account_id]
        # if(account_id not in self.accounts):
        #     self.accounts[account_id] = Account(account_id)
            
        if(type == "deposit"):
            account.deposit(amount)
        elif type == "withdrawal":
            if(account.withdraw(amount)):
                success = True

        if not success:
            failed_withdraw = {
                "account_id": account_id,
                "type": type,
                "amount": amount,
                "Declined": "Insufficent amount"
            }
        self.flagged.append(failed_withdraw)

# ledger1 = Ledger()
# ledger1.apply("ACC_001", "deposit", 150.00)
# print(f"Account ACC_001 Balance: ${ledger1.accounts['ACC_001'].balance}")
# print(f"Transactions: {ledger1.accounts['ACC_001'].transaction_count}")
# print(f"Account ACC_001 Balance: ${ledger1.accounts['ACC_001'].balance}")
# print(f"Flagged Transactions: {ledger1.flagged}")