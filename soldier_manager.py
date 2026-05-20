
def soldiers_manage_menu():
    """Displays soldier menu, and return user choice."""

    while True:
        user_choice = input("Welcome to *soldier management* system!\n"
                       "to add a new soldier to the system: press 1\n" \
                       "to remove a soldier from the system: prees 2\n" \
                       "to see the soldiers full list: press 3\n")
        if user_choice == "1" or user_choice == "2" or user_choice == "3":
            return get_user_choice(user_choice)
        else:
            print("plwase choose one of the options from the menu: \n")


def get_user_choice(user_choice): 
    """get user choice, and routes to add/remove/show functions."""

    if user_choice == "1":
        add_soldier()
    elif user_choice == "2":
        remove_soldier()
    elif user_choice == "3":
        show_soldiers_list()


def add_soldier(id: int, name: str):
    """Adds a new soldier."""
    pass


def remove_soldier(id: int, name: str):
    """Removes soldier."""
    pass


def show_soldiers_list() -> dict:
    """Shows all registered soldiers."""
    pass