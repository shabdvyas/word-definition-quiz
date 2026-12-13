#!/usr/bin/env python3
"""Word Definition Quiz - test your vocabulary with multiple-choice questions."""

import argparse
import random

WORDS = [
    ("ephemeral", "Lasting for a very short time", ["Lasting forever", "Lasting for a very short time", "Happening every year", "Made of stone"]),
    ("meticulous", "Showing great attention to detail", ["Careless and rushed", "Showing great attention to detail", "Very loud", "Extremely fast"]),
    ("benevolent", "Kind and generous", ["Cruel and selfish", "Kind and generous", "Rich and famous", "Old and wise"]),
    ("ambiguous", "Open to more than one interpretation", ["Perfectly clear", "Open to more than one interpretation", "Very old", "Completely false"]),
    ("resilient", "Able to recover quickly from difficulties", ["Easily broken", "Able to recover quickly from difficulties", "Very heavy", "Always late"]),
    ("eloquent", "Fluent and persuasive in speech", ["Unable to speak", "Fluent and persuasive in speech", "Speaking very quietly", "Using too many words"]),
    ("frugal", "Careful with money; not wasteful", ["Spending recklessly", "Careful with money; not wasteful", "Extremely rich", "Afraid of money"]),
    ("candid", "Truthful and straightforward", ["Secretive and shy", "Truthful and straightforward", "Funny and silly", "Angry and rude"]),
    ("diligent", "Showing steady, careful effort", ["Lazy and careless", "Showing steady, careful effort", "Working only at night", "Very talented"]),
    ("serene", "Calm, peaceful and untroubled", ["Noisy and chaotic", "Calm, peaceful and untroubled", "Very bright", "Extremely cold"]),
    ("obsolete", "No longer used; out of date", ["Brand new", "No longer used; out of date", "Very popular", "Hard to find"]),
    ("vivid", "Producing strong, clear images in the mind", ["Faint and blurry", "Producing strong, clear images in the mind", "Black and white", "Very small"]),
    ("humble", "Modest; not proud or arrogant", ["Boastful and proud", "Modest; not proud or arrogant", "Rich and powerful", "Shy and silent"]),
    ("curious", "Eager to know or learn something", ["Bored and uninterested", "Eager to know or learn something", "Afraid to ask", "Knowing everything"]),
    ("generous", "Willing to give more than expected", ["Selfish with money", "Willing to give more than expected", "Very poor", "Always taking"]),
]

LETTERS = ["A", "B", "C", "D"]


def ask_question(word, correct, options, answer=None):
    """Ask one question. In demo mode `answer` is the pre-chosen letter."""
    print(f"\nWhat does '{word}' mean?")
    for letter, option in zip(LETTERS, options):
        print(f"  {letter}. {option}")
    if answer is None:
        answer = input("Your answer (A-D): ").strip().upper()
    else:
        print(f"Your answer (A-D): {answer}")
    correct_letter = LETTERS[options.index(correct)]
    if answer == correct_letter:
        print("Correct!")
        return True
    print(f"Wrong. The correct answer is {correct_letter}. {correct}")
    return False


def run_quiz(num_questions=5, demo=False):
    """Run a quiz round and return the score."""
    questions = random.sample(WORDS, min(num_questions, len(WORDS)))
    score = 0
    for word, correct, options in questions:
        shuffled = options[:]
        random.shuffle(shuffled)
        if demo:
            # Demo always picks the correct answer.
            answer = LETTERS[shuffled.index(correct)]
        else:
            answer = None
        if ask_question(word, correct, shuffled, answer):
            score += 1
    print(f"\nYour score: {score}/{len(questions)}")
    if score == len(questions):
        print("Perfect score — excellent vocabulary!")
    elif score >= len(questions) // 2:
        print("Good job! Keep learning new words.")
    else:
        print("Keep practising — new words every day will help.")
    return score


def demo():
    print("=== Word Definition Quiz (demo) ===")
    random.seed(42)
    run_quiz(num_questions=3, demo=True)


def interactive():
    print("=== Word Definition Quiz ===")
    while True:
        try:
            count = int(input(f"\nHow many questions? (1-{len(WORDS)}, or 0 to quit): "))
        except ValueError:
            print("Please enter a number.")
            continue
        if count == 0:
            print("Goodbye!")
            break
        if not 1 <= count <= len(WORDS):
            print(f"Enter a number between 1 and {len(WORDS)}.")
            continue
        run_quiz(count)


def main():
    parser = argparse.ArgumentParser(description="Test your vocabulary.")
    parser.add_argument("--questions", type=int, default=5, help="number of questions")
    parser.add_argument("--demo", action="store_true", help="run a non-interactive demo")
    args = parser.parse_args()
    if args.demo:
        demo()
    else:
        interactive()


if __name__ == "__main__":
    main()
