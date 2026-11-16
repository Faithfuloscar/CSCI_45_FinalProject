# This file contains the logic for handling the quiz questions and user interactions.
# imports the json module for handling JSON files
import json

# defines the function to load questions from a JSON file
# The JSON file is expected to contain a list of questions, each with 'id', 'question', 'options', and 'answer' fields.
def load_questions(file_path):
    with open(file_path, 'r') as f:
        questions = json.load(f)
    return questions

# defines the function to ask a single question and check the user's answer
# Returns True if the user's answer is correct, False otherwise.
def ask_question(question):
    print(question['question'])
    for option in question['options']:
        print(option)
    user_answer = input("Your answer: ")
    return user_answer == question['answer']

# defines the function to run the entire quiz
# Takes a list of questions and asks them one by one, keeping track of the score.
# Prints the final score at the end of the quiz.
def run_quiz(questions):
    score = 0
    for question in questions:
        if ask_question(question):
            score += 1
    print(f"Your final score is {score}/{len(questions)}")

# consolidates all quizzes into a single function for easier access
def all_quizzes():
    geography_quiz()
    animal_quiz()

# defines the function to run a geography-specific quiz
# It loads questions from the specified JSON file, filters them for geography-related questions, and runs the quiz.
# the geography questions have an id with a g as the second character
def geography_quiz():
    from pathlib import Path
    file_path = Path(__file__).parent / "data" / "PresetQuestions.json"
    questions = load_questions(file_path)
    questions = [q for q in questions if q['id'][1] == 'G']
    run_quiz(questions)

# defines the function to run an animal-specific quiz
# It loads questions from the specified JSON file, filters them for animal-related questions, and runs the quiz.
# the animal questions have an id with an a as the second character
def animal_quiz():
    from pathlib import Path
    file_path = Path(__file__).parent / "data" / "PresetQuestions.json"
    questions = load_questions(file_path)
    questions = [q for q in questions if q['id'][1] == 'A']
    run_quiz(questions)