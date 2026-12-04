# Time Capsule – Letters to Your Future Self

A beginner-friendly terminal application for writing letters to your future self. A letter is saved as a digital time capsule and can be opened only on or after its chosen unlock date.

## Objectives

- Create and save messages for a future date.
- Keep each capsule locked until its unlock date.
- Practise Python classes, lists, dictionaries, loops, dates, JSON files, and exception handling.

## Features

- Create a titled capsule with a message and an unlock date.
- Validates empty titles, duplicate titles, invalid dates, and past dates.
- Lists capsule titles, dates, and calculated statuses without revealing messages.
- Opens a message only when its unlock date has arrived.
- Shows the nearest locked capsule due to unlock.
- Persists data in `capsules.json` between program runs.

The lock is implemented inside this application. The JSON file stores messages as plain text; it does **not** encrypt them.

## Technologies used

- Python 3
- Built-in `datetime`, `json`, and `pathlib` modules

## Python concepts implemented

| Concept | Where it is used |
| --- | --- |
| Class | `Capsule` stores title, message, and unlock date. |
| List | The program keeps all `Capsule` objects in a list. |
| Dictionary | `to_dict()` and `from_dict()` prepare data for JSON. |
| Loops | The menu, searching, and listing use loops. |
| Date/time | Dates are parsed, compared, and used for remaining-day calculations. |
| File handling | `storage.py` reads and writes `capsules.json`. |
| Exceptions | Invalid dates, input interruption, missing files, invalid JSON, and save errors are handled. |

## Project structure

```text
time-capsule/
├── main.py          # Menu, input validation, and application flow
├── capsule.py       # Capsule class and date/status logic
├── storage.py       # JSON loading and saving functions
├── capsules.json    # Saved capsule data (starts empty)
├── README.md        # Project documentation
└── screenshots/     # Place screenshots for a project report here
```

## How to run

1. Open a terminal in the `time-capsule` folder.
2. Run:

```bash
python main.py
```

3. Choose an option from the menu. Data is saved after every new capsule and again when the program exits.

## Sample output

```text
1. Create a capsule
2. View all capsules
3. Open a capsule
4. Next capsule to unlock
5. Exit
Choose an option (1-5): 1
Capsule title: Graduation Day
Message to your future self: Remember how far you have come!
Unlock date (DD-MM-YYYY): 01-06-2028

Capsule sealed.
```

## Testing performed

- Created capsules for a future date and for today.
- Checked invalid date format and past-date rejection.
- Checked empty and duplicate-title rejection.
- Verified locked capsules show only remaining days, not their messages.
- Verified today's capsule opens and shows its message.
- Reloaded saved data to verify a future capsule remains locked after restart.
- Confirmed a missing JSON file starts the app with an empty capsule list.
- Confirmed the empty-list messages for viewing, opening, and next unlock.

## How the files work

- `main.py` displays the menu and calls the right feature for each selection.
- `capsule.py` contains the `Capsule` class. Its status is recalculated from the current system date every time it is needed, so a saved status is never trusted.
- `storage.py` changes capsule objects into dictionaries when saving and changes dictionaries back into objects when loading.
- `capsules.json` is created/updated automatically with the saved data.
