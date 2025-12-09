import os
import random

QUIZ_FILE = "quiz.txt"
SCORES_FILE = "scores.txt"

def load_questions():
    if not os.path.exists(QUIZ_FILE):
        print(f"Error: {QUIZ_FILE} not found.")
        return []

    questions = []
    with open(QUIZ_FILE, "r", encoding="utf-8") as f:
        for line in f:
            if not line.strip():
                continue
            parts = line.strip().split(";")
            if len(parts) == 6:
                questions.append({
                    "question": parts[0],
                    "options": parts[1:5],
                    "answer": parts[5]
                })
    return questions

def save_score(name, score, total):
    with open(SCORES_FILE, "a", encoding="utf-8") as f:
        f.write(f"{name};{score}/{total}\n")

def show_top_scores():
    if not os.path.exists(SCORES_FILE):
        print("\nNo past scores found.")
        return

    scores_list = []
    with open(SCORES_FILE, "r", encoding="utf-8") as f:
        for line in f:
            if ";" in line:
                name, score_str = line.strip().split(";")
                try:
                    earned, total = map(int, score_str.split("/"))
                    percentage = (earned / total) * 100
                    scores_list.append((name, earned, total, percentage))
                except ValueError:
                    continue

    scores_list.sort(key=lambda x: x[3], reverse=True)

    print("\n=== TOP 3 SCORES ===")
    for i, (name, earned, total, pct) in enumerate(scores_list[:3], 1):
        print(f"{i}. {name}: {earned}/{total} ({pct:.1f}%)")
    print("====================")

def run_quiz():
    questions = load_questions()
    if not questions:
        print("No questions loaded.")
        return

    random.shuffle(questions)
    
    score = 0
    total_questions = len(questions)

    print("Welcome to the Quiz Game!")
    print("Type A, B, C, D or 1, 2, 3, 4 to answer.\n")

    for i, q in enumerate(questions, 1):
        print(f"Question {i}: {q['question']}")
        options = q['options']
        print(f"  1) {options[0]}")
        print(f"  2) {options[1]}")
        print(f"  3) {options[2]}")
        print(f"  4) {options[3]}")

        while True:
            user_input = input("Your answer: ").strip().upper()
            
            valid_map = {
                "1": "1", "2": "2", "3": "3", "4": "4",
                "A": "1", "B": "2", "C": "3", "D": "4"
            }

            if user_input in valid_map:
                selected_index = valid_map[user_input]
                break
            print("Invalid input. Please enter 1-4 or A-D.")

        if selected_index == q['answer']:
            print("Correct!\n")
            score += 1
        else:
            correct_idx = int(q['answer']) - 1
            print(f"Wrong! The correct answer was: {options[correct_idx]}\n")

    print(f"Quiz finished! You scored {score} out of {total_questions}.")

    name = input("Enter your name/nickname: ").strip()
    if not name:
        name = "Anonymous"

    save_score(name, score, total_questions)
    print(f"Score saved for {name}.")

    show_top_scores()

if __name__ == "__main__":
    run_quiz()