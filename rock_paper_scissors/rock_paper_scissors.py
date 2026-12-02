import random

DEFAULT_OPTIONS = ["rock", "paper", "scissors"]


def load_rating(player_name: str, filename: str = "rating.txt") -> int:
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split()
                if len(parts) >= 2 and parts[0] == player_name:
                    return int(parts[1])
    except FileNotFoundError:
        pass
    return 0


def parse_options(raw_options: str) -> list[str]:
    cleaned = [opt.strip().lower() for opt in raw_options.split(",") if opt.strip()]
    return cleaned if cleaned else DEFAULT_OPTIONS.copy()


def get_beating_options(option: str, options: list[str]) -> set[str]:
    """
    В списке элементов после выбранного, за которыми идут элементы до выбранного:
    первая половина побеждает выбранный вариант, вторая — проигрывает ему.
    """
    idx = options.index(option)
    ordered_others = options[idx + 1 :] + options[:idx]
    half = len(ordered_others) // 2
    return set(ordered_others[:half])


def play_round(user_choice: str, computer_choice: str, options: list[str]) -> tuple[str, int]:
    if user_choice == computer_choice:
        return f"There is a draw ({computer_choice})", 50

    beaten_by = get_beating_options(user_choice, options)
    if computer_choice in beaten_by:
        return f"Sorry, but the computer chose {computer_choice}", 0

    return f"Well done. The computer chose {computer_choice} and failed", 100


def main() -> None:
    name = input("Enter your name: ").strip()
    print(f"Hello, {name}")

    rating = load_rating(name)

    raw_options = input()
    options = parse_options(raw_options)
    print("Okay, let's start")

    while True:
        user_input = input().strip()

        if user_input == "!exit":
            print("Bye!")
            break

        if user_input == "!rating":
            print(f"Your rating: {rating}")
            continue

        choice = user_input.lower()
        if choice not in options:
            print("Invalid input")
            continue

        computer_choice = random.choice(options)
        message, delta = play_round(choice, computer_choice, options)
        rating += delta
        print(message)


if __name__ == "__main__":
    main()
