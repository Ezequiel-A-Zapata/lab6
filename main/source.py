from main.bank_account import BankAccount


account = BankAccount("001", 1000.0)

print("Начальный баланс:", account.getBalance())

account.deposit(500)
print("Текущий баланс:", account.getBalance())

account.withdraw(300)
print("Текущий баланс:", account.getBalance())

try:
    account.withdraw(2000)
except ValueError as error:
    print("Ошибка:", error)

print("Итоговый баланс:", account.getBalance())