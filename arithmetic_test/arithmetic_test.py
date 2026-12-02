import random

LEVEL_DESCRIPTIONS = {
    1: "simple operations with numbers 2-9",
    2: "integral squares of 11-29",
}


def ask_level() -> int:
    while True:
        print(
            "Which level do you want? Enter a number:\n"
            "1 - simple operations with numbers 2-9\n"
            "2 - integral squares of 11-29"
        )
        raw = input("> ").strip()
        if raw in ("1", "2"):
            return int(raw)
        print("Incorrect format.")


def generate_question(level: int) -> tuple[str, int]:
    if level == 1:
        a = random.randint(2, 9)
        b = random.randint(2, 9)
        op = random.choice(["+", "-", "*"])
        prompt = f"{a}{op}{b}"
        if op == "+":
            answer = a + b
        elif op == "-":
            answer = a - b
        else:
            answer = a * b
        return prompt, answer

    # level == 2
    num = random.randint(11, 29)
    return str(num), num * num


def ask_int_answer(prompt: str) -> int:
    print(prompt)
    while True:
        raw = input("> ").strip()
        try:
            return int(raw)
        except ValueError:
            print("Incorrect format.")


def save_result(score: int, total: int, level: int) -> None:
    print("Would you like to save your result to the file? Enter yes or no.")
    choice = input("> ").strip()
    if choice in ("yes", "YES", "y", "Yes"):
        print("What is your name?")
        name = input("> ").strip()
        description = LEVEL_DESCRIPTIONS[level]
        line = f"{name}: {score}/{total} in level {level} ({description}).\n"
        with open("results.txt", "a", encoding="utf-8") as f:
            f.write(line)
        print('The results are saved in "results.txt".')


def main() -> None:
    level = ask_level()
    total_questions = 5
    score = 0

    for _ in range(total_questions):
        prompt, correct_answer = generate_question(level)
        user_answer = ask_int_answer(prompt)
        if user_answer == correct_answer:
            print("Right!")
            score += 1
        else:
            print("Wrong!")

    print(f"Your mark is {score}/{total_questions}.")
    save_result(score, total_questions, level)


if __name__ == "__main__":
    main()
