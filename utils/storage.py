import json
import os


DATA_FILE = "data/users.json"


def save_data(users):
    with open(DATA_FILE, "w") as file:
        json.dump([user.to_dict() for user in users], file, indent=4)


def load_data():
    if not os.path.exists(DATA_FILE):
        return []

    try:
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    except json.JSONDecodeError:
        return []