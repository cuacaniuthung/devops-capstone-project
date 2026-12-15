"""SQLAlchemy models for the Customer Accounts microservice."""

import logging
from datetime import date
from flask_sqlalchemy import SQLAlchemy

logger = logging.getLogger("flask.app")
db = SQLAlchemy()


class DataValidationError(Exception):
    """Raised when incoming account data fails validation."""


class Account(db.Model):
    """Represents a customer account in the database."""

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(64), nullable=False)
    email = db.Column(db.String(64), nullable=False)
    address = db.Column(db.String(256), nullable=False)
    phone_number = db.Column(db.String(32), nullable=True)
    date_joined = db.Column(db.Date(), nullable=False, default=date.today)

    def __repr__(self):
        return f"<Account {self.name} id=[{self.id}]>"

    def create(self):
        """Persist a new Account record to the database."""
        logger.info("Creating %s", self.name)
        self.id = None
        db.session.add(self)
        db.session.commit()

    def update(self):
        """Commit updates to an existing Account record."""
        logger.info("Updating %s", self.name)
        db.session.commit()

    def delete(self):
        """Remove an Account record from the database."""
        logger.info("Deleting %s", self.name)
        db.session.delete(self)
        db.session.commit()

    def serialize(self):
        """Serialize an Account into a JSON-compatible dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "address": self.address,
            "phone_number": self.phone_number,
            "date_joined": self.date_joined.isoformat() if self.date_joined else None,
        }

    def deserialize(self, data):
        """Populate an Account instance from a dictionary."""
        if not isinstance(data, dict):
            raise DataValidationError("Invalid Account: body of request must be a JSON object")

        try:
            self.name = data["name"]
            self.email = data["email"]
            self.address = data["address"]
            self.phone_number = data.get("phone_number")
            date_joined = data.get("date_joined")
            if date_joined:
                self.date_joined = date.fromisoformat(date_joined)
            else:
                self.date_joined = date.today()
        except KeyError as error:
            raise DataValidationError(f"Invalid Account: missing {error.args[0]}") from error
        except (TypeError, ValueError) as error:
            raise DataValidationError(f"Invalid Account: {error}") from error
        return self

    @classmethod
    def all(cls):
        """Return all Account records."""
        logger.info("Processing all Accounts")
        return cls.query.all()

    @classmethod
    def find(cls, by_id):
        """Find an Account by primary key."""
        logger.info("Processing lookup for id %s ...", by_id)
        return db.session.get(cls, by_id)

    @classmethod
    def find_by_name(cls, name):
        """Return all Accounts matching the given name."""
        logger.info("Processing name query for %s ...", name)
        return cls.query.filter(cls.name == name).all()
