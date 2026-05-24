from soldier_manager import soldiers_manage_menu
from duty_manager import duties_manage_menu
from utils import check_valid_choice_range_3


def start(name) -> str:
    """Displays main menu and returns user choice ('1' or '2')."""

    while True:
        user_choice = input(f"\nWelcome {name}!\n"
            "What would you like to do today?\n"
            "for *soldier management*: press 1\n"
            "for *duties management*: press 2\n"
            "to *exit*: press 3\n")
        if check_valid_choice_range_3(user_choice):
            return user_choice
        print("please choose one of the options from the menu: \n")


def exit() -> None:
    print("Good bye!")


def get_user_choice(user_choice) -> None:
    """Routes user to soldier manager or duty manager menus."""

    if user_choice == "1":
        soldiers_manage_menu()
    if user_choice == "2":
        duties_manage_menu()


def main() -> None:
    """activates the system"""

    name = input("Enter your name here: \n")
    while True:
        user_choice = start(name)
        if user_choice == "3":
            break
        get_user_choice(user_choice)
if __name__ == "__main__":
    main()
