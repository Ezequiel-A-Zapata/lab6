class NotificationService:
    def send(self, operation, amount):
        if operation == "deposit":
            print(f"Пополнение счёта: {amount}")

        elif operation == "withdraw":
            print(f"Снятие со счёта: {amount}")