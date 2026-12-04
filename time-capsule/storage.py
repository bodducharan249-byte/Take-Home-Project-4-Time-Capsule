"""Functions for loading and saving capsule data as JSON."""

import json
from pathlib import Path

from capsule import Capsule

DATA_FILE = Path(__file__).with_name("capsules.json")


def load_capsules():
    """Load capsules from JSON. A missing or invalid file starts with no capsules."""
    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            saved_capsules = json.load(file)
        return [Capsule.from_dict(item) for item in saved_capsules]
    except FileNotFoundError:
        return []
    except (json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
        print(f"Warning: Could not load saved capsules ({error}). Starting with an empty list.")
        return []


def save_capsules(capsules):
    """Save every capsule as a dictionary in the JSON data file."""
    try:
        with DATA_FILE.open("w", encoding="utf-8") as file:
            json.dump([capsule.to_dict() for capsule in capsules], file, indent=4, ensure_ascii=False)
    except OSError as error:
        print(f"Error: Could not save capsules: {error}")
