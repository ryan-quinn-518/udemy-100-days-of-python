def get_user_input() -> str:
    while True:
        raw_user_input = input(">>> ")
        user_input = raw_user_input.strip()
        if user_input:
            return user_input
        else:
            print("Please input a name")


def main():
    print("Welcome to the Band Name Generator.")

    print("What's the name of the city you grew up in?")
    city_name = get_user_input()

    print("What's your pet's name?")
    pet_name = get_user_input()

    print(f"Your band name could be {city_name.capitalize()} {pet_name.capitalize()}")


if __name__ == "__main__":
    main()
