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

# This is the entry point for the script.
# It loads questions from the specified JSON file and runs the quiz.
if __name__ == "__main__":
    file_path = "data/PresetQuestions.json"
    questions = load_questions(file_path)
    run_quiz(questions)
