from soldier_manager import soldiers_manage_menu
from duty_manager import duties_manage_menu


def start() -> str:
    """Displays main menu and returns user choice ('1' or '2')."""

    while True:
        name = input("Enter your name here: \n")
        user_choice = input(f"\nWelcome {name}!\n"
            "What would you like to do today?\n"
            "for *soldier management*: press 1\n"
            "for *duties managment*: press 2\n")
        if user_choice == "1" or user_choice == "2":
            return user_choice
        print("please choose one of the options from the menu: \n")


def get_user_choice(user_choice):
    """Routes user to soldier manager or duty manager menus."""

    if user_choice == "1":
        soldiers_manage_menu()
    if user_choice == "2":
        duties_manage_menu()


def main():
    """activates the system"""

    user_choice = start()
    get_user_choice(user_choice)


main()
