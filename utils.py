from data import soldiers, valid_days, valid_duties, valid_status


def is_exist_soldier(soldier_id: str) -> bool:
    return soldier_id in soldiers


def is_valid_name(name) -> bool:
    return name != "" and name.isalpha()


def is_valid_id(soldier_id: str) -> bool:
    return soldier_id.isdigit() and len(soldier_id) == 4


def is_valid_duty(duty: str) -> bool:
    return duty in valid_duties


def is_valid_day(day: str) -> bool:
    return day in valid_days


def soldier_has_duty(soldier_id: str, duty: str) -> bool:
    for i in soldiers[soldier_id]["duties"]:
        if i["name"] == duty:
            return True
    return False


def is_valid_status(status: str) -> bool:
    return status in valid_status


def check_valid_choice_range_3(user_choice: str) -> bool:
    return user_choice in ["1", "2", "3"]