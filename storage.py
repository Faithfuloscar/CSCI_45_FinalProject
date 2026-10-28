# This file contains the logic for handling the storage of quiz questions and user data.    
# The goal is to be able to create and store new questions in the NewUserQuestions file.
# We also want to be able to retrieve and load questions from the NewUserQuestions file.
import json

def create_question(id, question, options, answer):
    return {
        "id": id,
        "question": question,
        "options": options,
        "answer": answer
    }

def save_questions(file_path, questions):
    with open(file_path, 'w') as f:
        json.dump(questions, f, indent=4)

def load_questions(file_path):
    with open(file_path, 'r') as f:
        questions = json.load(f)
    return questions


