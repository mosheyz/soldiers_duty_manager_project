from data import soldiers
from utils import is_exist_soldier, is_valid_id, is_valid_name, check_valid_choice_range_3


def soldiers_manage_menu() -> str:
    """Displays soldier menu, and return user choice."""

    while True:
        user_choice = input("Welcome to *soldier management* system!\n"
                       "to add a new soldier to the system: press 1\n" \
                       "to remove a soldier from the system: press 2\n" \
                       "to see the soldiers full list: press 3\n")
        if check_valid_choice_range_3(user_choice):
            return get_user_choice(user_choice)
        else:
            print("please choose one of the options from the menu: \n")


def get_user_choice(user_choice) -> None: 
    """get user choice, and routes to add/remove/show functions."""

    if user_choice == "1":
        try:
            add_soldier()
        except ValueError as e:
            print(f"Error: {e}")

    elif user_choice == "2":
        try:
            remove_soldier()
        except ValueError as e:
            print(f"Error: {e}")
    
    elif user_choice == "3":
        show_soldiers_list()


def add_soldier() -> None:
    """Adds a new soldier."""

    name = input("enter the soldier name: \n")
    soldier_id = input("enter the soldier id: \n")
    if is_exist_soldier(soldier_id):
        raise ValueError("this id is already in the system!")
    if not is_valid_name(name):
        raise ValueError("you must enter a valid name!")
    if not is_valid_id(soldier_id):
        raise ValueError("you must enter a valid id!")
    soldiers[soldier_id] = {"id": soldier_id, "name": name, "duties": []}
    
    print("Soldier successfully added!\n")


def remove_soldier() -> None:
    """Removes soldier."""

    soldier_id = input("Enter soldier id: \n")
    if not is_exist_soldier(soldier_id):
        raise ValueError("this id is not in the system!")
    del soldiers[soldier_id]
    print("Soldier successfully removed!\n")


def show_soldiers_list() -> None:
    """Shows all registered soldiers."""
    
    print(soldiers)