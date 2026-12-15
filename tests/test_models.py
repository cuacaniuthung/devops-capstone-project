"""Unit tests for the Account SQLAlchemy model."""

import os
import unittest
from service import app
from service.models import Account, DataValidationError, db
from tests.factories import AccountFactory

DATABASE_URI = os.getenv("DATABASE_URI", "sqlite:///:memory:")


class TestAccountModel(unittest.TestCase):
    """Test cases for Account Model."""

    @classmethod
    def setUpClass(cls):
        """Initialize the Flask app and database once for the test class."""
        app.config["TESTING"] = True
        app.config["DEBUG"] = False
        app.config["SQLALCHEMY_DATABASE_URI"] = DATABASE_URI
        with app.app_context():
            db.create_all()

    @classmethod
    def tearDownClass(cls):
        """Clean up database session after all tests."""
        with app.app_context():
            db.session.close()

    def setUp(self):
        """Reset database tables before each test."""
        self.app_context = app.app_context()
        self.app_context.push()
        db.session.query(Account).delete()
        db.session.commit()

    def tearDown(self):
        """Remove session and pop app context after each test."""
        db.session.remove()
        self.app_context.pop()

    def test_create_an_account(self):
        """It should create an Account and assert its fields."""
        account = Account(
            name="John Doe",
            email="john@example.com",
            address="123 Main St",
            phone_number="555-1234",
        )
        self.assertIsNotNone(account)
        self.assertIsNone(account.id)
        self.assertEqual(account.name, "John Doe")
        self.assertEqual(account.email, "john@example.com")
        self.assertEqual(account.address, "123 Main St")
        self.assertEqual(account.phone_number, "555-1234")

    def test_add_a_account(self):
        """It should persist an Account to the database."""
        accounts = Account.all()
        self.assertEqual(accounts, [])
        account = AccountFactory()
        account.create()
        self.assertIsNotNone(account.id)
        accounts = Account.all()
        self.assertEqual(len(accounts), 1)
        self.assertIn("Account", repr(account))

    def test_read_account(self):
        """It should read an Account by ID."""
        account = AccountFactory()
        account.create()
        found_account = Account.find(account.id)
        self.assertEqual(found_account.id, account.id)
        self.assertEqual(found_account.name, account.name)
        self.assertEqual(found_account.email, account.email)
        self.assertEqual(found_account.address, account.address)
        self.assertEqual(found_account.phone_number, account.phone_number)
        self.assertEqual(found_account.date_joined, account.date_joined)

    def test_update_account(self):
        """It should update an existing Account."""
        account = AccountFactory(email="old@example.com")
        account.create()
        self.assertIsNotNone(account.id)
        account.email = "new@example.com"
        account.update()
        found_account = Account.find(account.id)
        self.assertEqual(found_account.email, "new@example.com")

    def test_delete_account(self):
        """It should delete an Account from the database."""
        account = AccountFactory()
        account.create()
        self.assertEqual(len(Account.all()), 1)
        account.delete()
        self.assertEqual(len(Account.all()), 0)

    def test_serialize_and_deserialize_account(self):
        """It should serialize and deserialize an Account."""
        account = AccountFactory()
        data = account.serialize()
        self.assertEqual(data["name"], account.name)
        self.assertEqual(data["email"], account.email)

        new_account = Account()
        new_account.deserialize(data)
        self.assertEqual(new_account.name, account.name)
        self.assertEqual(new_account.email, account.email)
        self.assertEqual(new_account.address, account.address)

    def test_deserialize_invalid_data(self):
        """It should raise DataValidationError on bad input."""
        account = Account()
        self.assertRaises(DataValidationError, account.deserialize, "not-a-dict")
        self.assertRaises(DataValidationError, account.deserialize, {"name": "Only Name"})
        self.assertRaises(
            DataValidationError,
            account.deserialize,
            {
                "name": "John",
                "email": "john@example.com",
                "address": "123 St",
                "date_joined": "invalid-date",
            },
        )

    def test_find_by_name(self):
        """It should find Accounts matching a given name."""
        account = AccountFactory(name="Alice")
        account.create()
        found = Account.find_by_name("Alice")
        self.assertEqual(len(found), 1)
        self.assertEqual(found[0].name, "Alice")
