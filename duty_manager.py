from data import soldiers
from utils import is_valid_day, is_exist_soldier, is_valid_duty, soldier_has_duty, is_valid_status, check_valid_choice_range_3


def duties_manage_menu():
    """Displays duty menu."""

    while True:
        user_choice = input("Welcome to *duties management* system!\n"
                       "to add a new soldier duty: press 1\n" \
                       "to update duties status: prees 2\n" \
                       "to see the duties full list: press 3\n")
        if check_valid_choice_range_3(user_choice):
            return get_user_choice(user_choice)
        else:
            print("please choose one of the options from the menu: \n")


def get_user_choice(user_choice):
    """routes to add/update/show functions."""
    
    soldier_id = input("enter soldier id:\n")

    if user_choice == "1":
        duty = input("enter duty name: [guard, kitchen, patrol, clean]\n")
        day = input("enter duty day:\n")
        try:
            add_duty(soldier_id, duty, day)
        except ValueError as e:
            print(f"Error: {e}\n")
        except KeyError as e:
            print(f"Error: {e}\n")
    
    elif user_choice == "2":
        duty = input("enter duty name: [guard, kitchen, patrol, clean]\n")
        status = input("enter the new duty status: [pending, completed, missed]\n")
        try:
            update_duty_status(soldier_id, duty, status)
        except ValueError as e:
            print(f"Error: {e}\n")
        except KeyError as e:
            print(f"Error: {e}\n")
    
    elif user_choice == "3":
        try:
            show_duties_list(soldier_id)
        except ValueError as e:
            print(f"Error {e}")


def add_duty(soldier_id: str, duty: str, day: str):
    """adds duty to soldier."""

    if not is_valid_duty(duty):
        raise ValueError("Please choose from the duties list!")
    if not is_valid_day(day):
        raise ValueError("Please enter a valid day!")
    if not is_exist_soldier(soldier_id):
        raise ValueError("this id is not in the system!")
    if soldier_has_duty(soldier_id, duty):
        raise ValueError("this soldier already has this duty!")
    soldiers[soldier_id]["duties"].append({"name": duty, "day": day, "status": "pending"})


def update_duty_status(soldier_id: str, duty: str, status: str):
    """Updates duty status."""

    if not is_valid_status(status):
        raise ValueError("Please choose from the status list!")
    if not is_exist_soldier(soldier_id):
        raise ValueError("this id is not in the system!")
    if not soldier_has_duty(soldier_id, duty):
        raise ValueError("this soldier do not have this duty!")
    for d in soldiers[soldier_id]["duties"]:
        if d["name"] == duty:
            d["status"] = status


def show_duties_list(soldier_id):
    """Shows all soldier duties."""

    if not is_exist_soldier(soldier_id):
        raise ValueError("this id is not in the system!")
    print(soldiers[soldier_id]["duties"])
