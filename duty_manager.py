
def duties_manage_menu():
    """Displays duty menu."""

    while True:
        user_choice = input("Welcome to *duties management* system!\n"
                       "to add a new soldier duty: press 1\n" \
                       "to update duties status: prees 2\n" \
                       "to see the duties full list: press 3\n")
        if user_choice == "1" or user_choice == "2" or user_choice == "3":
            return get_user_choice(user_choice)
        else:
            print("please choose one of the options from the menu: \n")


def get_user_choice(user_choice):
    """routes to add/update/show functions."""

    if user_choice == "1":
        add_duty()
    elif user_choice == "2":
        update_duty_status()
    elif user_choice == "3":
        show_duties_list()


def add_duty(id: int, duty: str):
    """adds duty to soldier."""
    pass


def update_duty_status(id: int, duty: str, status: str):
    """Updates duty status."""
    pass


def show_duties_list() -> dict:
    """Shows all soldier duties."""
    pass

