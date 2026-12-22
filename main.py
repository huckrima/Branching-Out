import json
from pathlib import Path

def filter_users_by_field(field, value):
    with open(Path(__file__).with_name("users.json"), "r", encoding="utf-8") as file:
        users = json.load(file)

    if field == "age":
        try:
            value = int(value)
        except ValueError:
            print("Only numbers allowed.")
            return

    filtered_users = [
        user for user in users
        if (str(user.get(field, "")).casefold() == value.casefold() if isinstance(value, str) else user.get(field) == value)
    ]

    if filtered_users:
        for user in filtered_users:
            print(user)
    else:
        print(f"No user with {field} = {value}")


if __name__ == "__main__":
    filter_option = input("What would you like to filter by? (name, age or email): ").strip().lower()
    if filter_option in ["name", "email", "age"]:
        value_to_search = input(f"Enter {filter_option} to filter users: ").strip()
        filter_users_by_field(filter_option, value_to_search)
    else:
        print("Filtering by that option is not yet supported.")
