class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, amount):
        if amount < 0:
            raise ValueError("Balance cannot be less than zero.")
        self._balance = amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        elif amount > self.balance:
            raise ValueError("Not enough money in the account.")

        self.balance -= amount

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")

        self.balance += amount


if __name__ == "__main__":
    acc = BankAccount("Ali", 5000)
    print(f"Initial balance: {acc.balance}")

    acc.deposit(2000)
    print(f"After deposit: {acc.balance}")

    acc.withdraw(1000)
    print(f"After withdraw: {acc.balance}")

    try:
        acc.balance = -500
    except ValueError as err:
        print(f"Error happened: {err}")