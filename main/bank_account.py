from main.notification import NotificationService


class BankAccount:
    def __init__(self, accountNumber: str, balance: float = 0.0,
                 notification=None):

        if balance < 0:
            raise ValueError("Invalid initial balance")

        self._accountNumber = accountNumber
        self._balance = balance
        self._notification = (
            notification if notification is not None
            else NotificationService()
        )

    def deposit(self, amount: float):
        if amount <= 0:
            raise ValueError("Invalid amount")

        self._balance += amount
        self._notification.send("deposit", amount)

    def withdraw(self, amount: float):
        if amount <= 0:
            raise ValueError("Invalid amount")

        if amount > self._balance:
            raise ValueError("Insufficient funds")

        self._balance -= amount
        self._notification.send("withdraw", amount)

    def getBalance(self) -> float:
        return self._balance