# This file contains the logic for handling the storage of quiz questions and user data.    
# The goal is to be able to create and store new questions in the NewUserQuestions file.
# We also want to be able to retrieve and load questions from the NewUserQuestions file.
import json

# defines the function to create a new question dictionary
# The function takes an id, question, options, and answer, and returns a dictionary representing the question.
def create_question(id, question, options, answer):
    return {
        "id": id,
        "question": question,
        "options": options,
        "answer": answer
    }

# defines the function to save a list of questions to a JSON file
# The function takes a file path and a list of questions, and writes them to the specified JSON file.
def save_questions(file_path, questions):
    with open(file_path, 'w') as f:
        json.dump(questions, f, indent=4)

# defines the function to load a list of questions from a JSON file
# The function takes a file path, reads the JSON file, and returns a list of questions.
def load_questions(file_path):
    with open(file_path, 'r') as f:
        questions = json.load(f)
    return questions


