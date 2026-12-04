"""Capsule model used by the Time Capsule application."""

from datetime import date, datetime


class Capsule:
    """Represents one letter that can be opened on a chosen date."""

    def __init__(self, title, message, unlock_date):
        self.title = title
        self.message = message
        self.unlock_date = unlock_date

    @property
    def is_ready(self):
        """Return True when the capsule can be opened today."""
        return date.today() >= self.unlock_date

    @property
    def status(self):
        """Calculate status from today's date; it is never stored permanently."""
        return "Ready" if self.is_ready else "Locked"

    def days_remaining(self):
        """Return the number of whole days until this capsule can be opened."""
        return max((self.unlock_date - date.today()).days, 0)

    def to_dict(self):
        """Convert the capsule to JSON-friendly data for saving."""
        return {"title": self.title, "message": self.message,
                "unlock_date": self.unlock_date.strftime("%d-%m-%Y")}

    @classmethod
    def from_dict(cls, data):
        """Create a Capsule from data read from the JSON file."""
        unlock_date = datetime.strptime(data["unlock_date"], "%d-%m-%Y").date()
        return cls(data["title"], data["message"], unlock_date)
