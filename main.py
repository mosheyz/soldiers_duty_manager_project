
def start():
    while True:
        name = input("Enter your name here: \n")
        user_choice = input(f"\nWellcome {name}!\n"
            "What would you like to do today?\n"
            "for *soldier management*: press 1\n"
            "for *duties managment*: prees 2\n")
        if user_choice == "1" or user_choice == "2":
            return user_choice
        print("Choose from the menu please: ")


def except_user_choice(user_choice):
    if user_choice == 1:
        soldiers_manage_menu()
    if user_choice == 2:
        duties_manage_menu()


def main():
    user_choice = start()
    except_user_choice(user_choice)


main()
