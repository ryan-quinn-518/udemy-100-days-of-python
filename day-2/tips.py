from typing import Any, Callable


def _get_user_input(prompt: str, target_type: type, valid_fn: Callable[[Any], bool]):
    while True:
        raw_user_input = input(prompt)
        user_input = raw_user_input.strip()

        if user_input:
            try:
                typed = target_type(user_input)
                if valid_fn(typed):
                    return typed
                else:
                    raise ValueError(typed)
            except ValueError:
                print(f"Invalid value entered: {user_input}")
        else:
            print("Please input a value")


def _is_positive_number(val: float | int):
    return val > 0


bill = _get_user_input("What was the total bill? $", float, _is_positive_number)
tip = _get_user_input("What tip percentage would you like to give? ", int, _is_positive_number)
num_people = _get_user_input("How many people to split the bill? ", int, _is_positive_number)

tip_as_pct = tip / 100.0
tip_amount = bill * tip_as_pct
total_to_pay = bill + tip_amount
each_person_pays = total_to_pay / num_people

print(f"Each person should pay ${each_person_pays:.02f}")
