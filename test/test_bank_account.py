import unittest
from unittest.mock import Mock

from main.bank_account import BankAccount
from main.notification import NotificationService


class TestBankAccount(unittest.TestCase):

    def setUp(self):
        self.notification = Mock(spec=NotificationService)
        self.account = BankAccount(
            "001", 1000.0, self.notification
        )

    def test_initial_balance(self):
        self.assertEqual(self.account.getBalance(), 1000.0)

    def test_default_balance(self):
        account = BankAccount("002")
        self.assertEqual(account.getBalance(), 0.0)

    def test_negative_initial_balance(self):
        with self.assertRaises(ValueError):
            BankAccount("003", -100)

    def test_deposit(self):
        self.account.deposit(500)
        self.assertEqual(self.account.getBalance(), 1500.0)

    def test_deposit_zero(self):
        with self.assertRaises(ValueError):
            self.account.deposit(0)

        self.assertEqual(self.account.getBalance(), 1000.0)

    def test_deposit_negative(self):
        with self.assertRaises(ValueError):
            self.account.deposit(-100)

        self.assertEqual(self.account.getBalance(), 1000.0)

    def test_withdraw(self):
        self.account.withdraw(300)
        self.assertEqual(self.account.getBalance(), 700.0)

    def test_withdraw_full_balance(self):
        self.account.withdraw(1000)
        self.assertEqual(self.account.getBalance(), 0.0)

    def test_insufficient_funds(self):
        with self.assertRaisesRegex(
            ValueError, "Insufficient funds"
        ):
            self.account.withdraw(2000)

        self.assertEqual(self.account.getBalance(), 1000.0)

    def test_withdraw_zero(self):
        with self.assertRaises(ValueError):
            self.account.withdraw(0)

        self.assertEqual(self.account.getBalance(), 1000.0)

    def test_withdraw_negative(self):
        with self.assertRaises(ValueError):
            self.account.withdraw(-100)

        self.assertEqual(self.account.getBalance(), 1000.0)

    def test_multiple_operations(self):
        self.account.deposit(500)
        self.account.withdraw(200)
        self.account.deposit(100)

        self.assertEqual(self.account.getBalance(), 1400.0)

    def test_mock_deposit_notification(self):
        self.account.deposit(500)

        self.notification.send.assert_called_once_with(
            "deposit", 500
        )

    def test_mock_withdraw_notification(self):
        self.account.withdraw(300)

        self.notification.send.assert_called_once_with(
            "withdraw", 300
        )

    def test_mock_invalid_operation(self):
        with self.assertRaises(ValueError):
            self.account.withdraw(2000)

        self.notification.send.assert_not_called()


if __name__ == "__main__":
    unittest.main()