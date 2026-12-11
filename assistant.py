"""Professor Assistant 1.0: creates exams from a question bank."""

import os
import random


def read_question_bank(path):
    """Return a list of (question, answer) pairs read from the file."""
    with open(path, "r", encoding="utf-8") as file:
        # Keep only the lines that are not blank.
        lines = [line.strip() for line in file if line.strip()]

    pairs = []
    # Step by 2: a question is followed by its answer on the next line.
    for i in range(0, len(lines) - 1, 2):
        pairs.append((lines[i], lines[i + 1]))
    return pairs


def select_questions(pairs, count):
    """Randomly pick `count` different pairs using random.randint."""
    remaining = pairs.copy()
    selected = []
    for _ in range(count):
        index = random.randint(0, len(remaining) - 1)
        # pop() removes the pair, so it cannot be chosen twice.
        selected.append(remaining.pop(index))
    return selected


def save_exam(path, selected):
    """Write the selected question and answer pairs to the exam file."""
    with open(path, "w", encoding="utf-8") as file:
        for question, answer in selected:
            file.write(question + "\n")
            file.write(answer + "\n")


def ask_yes_no(prompt):
    """Keep asking until the user types Yes or No. Return True for Yes."""
    while True:
        reply = input(prompt).strip().lower()
        if reply == "yes":
            return True
        if reply == "no":
            return False
        print("Please type Yes or No.")


def ask_question_bank():
    """Keep asking until we get a readable file that has questions."""
    while True:
        path = input("Please Enter the Path to the Question Bank. ").strip()
        try:
            pairs = read_question_bank(path)
        except (OSError, UnicodeDecodeError):
            print("Sorry, I could not read that file. Please try again.")
            continue

        if pairs:
            print("Yes, indeed the path you provided includes questions and answers.")
            return path, pairs
        print("That file has no question-answer pairs. Please try again.")


def ask_number_of_questions(maximum):
    """Keep asking until we get a whole number from 1 to maximum."""
    while True:
        reply = input("How many question-answer pairs do you want to include in your exam? ")
        try:
            count = int(reply)
        except ValueError:
            print("Please enter a whole number.")
            continue

        if 1 <= count <= maximum:
            return count
        print(f"Please enter a number between 1 and {maximum}.")


def create_exam(name):
    """Create one exam from start to finish."""
    bank_path, pairs = ask_question_bank()
    count = ask_number_of_questions(len(pairs))
    selected = select_questions(pairs, count)

    while True:
        exam_path = input("Where do you want to save your exam? ").strip()
        # Protect the question bank from being overwritten.
        if os.path.abspath(exam_path) == os.path.abspath(bank_path):
            print("That is your question bank. Please choose another file name.")
            continue
        try:
            save_exam(exam_path, selected)
            break
        except OSError:
            print("Sorry, I could not save there. Please try another file name.")

    print(f"Congratulations Professor {name}. Your exam is created and saved in {exam_path}.")


def main():
    print("Welcome to professor assistant version 1.0.")
    name = input("Please Enter Your Name: ").strip()
    print(f"Hello Professor. {name}, I am here to help you create exams from a question bank.")

    wants_exam = ask_yes_no(
        "Do you want me to help you create an exam (Yes to proceed | No to quit the program)? "
    )
    while wants_exam:
        create_exam(name)
        wants_exam = ask_yes_no(
            "Do you want me to help you create another exam (Yes to proceed | No to quit the program)? "
        )

    print(f"Thank you professor {name}. Have a good day!")


if __name__ == "__main__":
    main()
