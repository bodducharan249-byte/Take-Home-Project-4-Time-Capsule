"""Time Capsule - a menu-driven app for letters to your future self."""

from datetime import date, datetime
import re

from capsule import Capsule
from storage import load_capsules, save_capsules

LINE = "=" * 62


def print_heading(text):
    print(f"\n{LINE}\n{text.center(62)}\n{LINE}")


def find_capsule(capsules, title):
    """Find a capsule by title, ignoring upper/lower-case differences."""
    for capsule in capsules:
        if capsule.title.casefold() == title.casefold():
            return capsule
    return None


def get_unlock_date():
    """Ask repeatedly until the user enters a valid non-past date."""
    while True:
        entered_date = input("Unlock date (DD-MM-YYYY): ").strip()
        if not re.fullmatch(r"\d{2}-\d{2}-\d{4}", entered_date):
            print("Error: Use a valid date in DD-MM-YYYY format (for example, 25-12-2027).")
            continue
        try:
            unlock_date = datetime.strptime(entered_date, "%d-%m-%Y").date()
        except ValueError:
            print("Error: Use a valid date in DD-MM-YYYY format (for example, 25-12-2027).")
            continue
        if unlock_date < date.today():
            print("Error: The unlock date cannot be in the past.")
            continue
        return unlock_date


def create_capsule(capsules):
    print_heading("CREATE A CAPSULE")
    while True:
        title = input("Capsule title: ").strip()
        if not title:
            print("Error: A capsule title cannot be empty.")
        elif find_capsule(capsules, title):
            print("Error: A capsule with that title already exists.")
        else:
            break
    message = input("Message to your future self: ")
    unlock_date = get_unlock_date()
    capsules.append(Capsule(title, message, unlock_date))
    save_capsules(capsules)
    print("\nCapsule sealed.")


def view_all_capsules(capsules):
    print_heading("ALL CAPSULES")
    if not capsules:
        print("No capsules have been created yet.")
        return
    for number, capsule in enumerate(capsules, start=1):
        print(f"{number}. Title       : {capsule.title}")
        print(f"   Unlock date : {capsule.unlock_date.strftime('%d-%m-%Y')}")
        print(f"   Status      : {capsule.status}")
        print("-" * 62)


def open_capsule(capsules):
    print_heading("OPEN A CAPSULE")
    if not capsules:
        print("No capsules are available to open.")
        return
    title = input("Enter the capsule title: ").strip()
    capsule = find_capsule(capsules, title)
    if capsule is None:
        print("Error: No capsule was found with that title.")
    elif not capsule.is_ready:
        days = capsule.days_remaining()
        day_word = "day" if days == 1 else "days"
        print(f"This capsule is locked. {days} {day_word} remaining until {capsule.unlock_date:%d-%m-%Y}.")
    else:
        print(f"\nCapsule: {capsule.title}\nUnlocked on: {capsule.unlock_date:%d-%m-%Y}")
        print("Your message:")
        print(capsule.message)


def next_capsule_to_unlock(capsules):
    print_heading("NEXT CAPSULE TO UNLOCK")
    locked_capsules = []
    for capsule in capsules:
        if not capsule.is_ready:
            locked_capsules.append(capsule)
    if not locked_capsules:
        print("There are no locked capsules waiting to unlock.")
        return
    next_capsule = min(locked_capsules, key=lambda capsule: capsule.unlock_date)
    print(f"Title       : {next_capsule.title}")
    print(f"Unlock date : {next_capsule.unlock_date:%d-%m-%Y}")
    print(f"Days left   : {next_capsule.days_remaining()}")


def show_menu():
    print_heading("TIME CAPSULE - LETTERS TO YOUR FUTURE SELF")
    print("1. Create a capsule\n2. View all capsules\n3. Open a capsule")
    print("4. Next capsule to unlock\n5. Exit")


def main():
    capsules = load_capsules()
    print("Welcome! Your future messages are safely saved in this program.")
    while True:
        show_menu()
        try:
            choice = input("Choose an option (1-5): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n\nGoodbye! Your capsules have been saved.")
            save_capsules(capsules)
            break
        if choice == "1":
            create_capsule(capsules)
        elif choice == "2":
            view_all_capsules(capsules)
        elif choice == "3":
            open_capsule(capsules)
        elif choice == "4":
            next_capsule_to_unlock(capsules)
        elif choice == "5":
            save_capsules(capsules)
            print("\nThank you for using Time Capsule. See you in the future!")
            break
        else:
            print("Error: Please enter a menu number from 1 to 5.")


if __name__ == "__main__":
    main()
