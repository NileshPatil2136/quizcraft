import random
from pathlib import Path


def load_questions(path):
    """Read question|answer lines and return a list of dictionaries."""
    questions = []
    with open(path, encoding="utf-8-sig") as file:
        for number, line in enumerate(file, start=1):
            line = line.strip()
            if not line:
                continue  # skip blank lines
            question, separator, answer = line.partition("|")
            if not separator or not question.strip() or not answer.strip():
                print(f"Warning: skipped badly formatted line {number}")
                continue
            questions.append({"question": question.strip(), "answer": answer.strip()})
    return questions


def ask_question(q):
    """Ask one question and return True if the answer is correct."""
    reply = input(f"\n{q['question']}\nYour answer: ").strip().lower()
    accepted = [a.strip().lower() for a in q["answer"].split(",")]
    correct = reply in accepted
    print("Correct!" if correct else "Wrong.")
    return correct


def choose_count(total):
    """Keep asking until the user enters a number from 1 to total."""
    while True:
        text = input(f"\nHow many questions? (1-{total}): ").strip()
        if text.isdecimal() and 1 <= int(text) <= total:
            return int(text)
        print("Please enter a valid number.")


def run_quiz(questions):
    """Play one round and show the score summary."""
    count = choose_count(len(questions))
    random.shuffle(questions)
    wrong = []
    for q in questions[:count]:
        if not ask_question(q):
            wrong.append(q)

    score = count - len(wrong)
    print(f"\nScore: {score}/{count} ({score / count * 100:.0f}%)")
    if wrong:
        print("\nReview these:")
        for q in wrong:
            print(f"- {q['question']}  Answer: {q['answer']}")


def main():
    path = Path(__file__).with_name("questions.txt")
    try:
        questions = load_questions(path)
    except FileNotFoundError:
        print("questions.txt not found. Keep it in the same folder as quiz.py.")
        return
    if not questions:
        print("No valid questions found.")
        return

    while True:
        run_quiz(questions)
        if input("\nPlay again? (y/n): ").strip().lower() != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
