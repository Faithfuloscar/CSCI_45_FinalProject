# This file contains the logic for handling the storage of new quiz questions.   
# The goal is to be able to create and store new questions in the NewUserQuestions file.
# We also want to be able to retrieve and load questions from the NewUserQuestions file.
import json

from logic import load_questions

"""
# defines the function to create a new question dictionary
# The function takes an id, question, options, and answer, and returns a dictionary representing the question.
def create_question(id, question, options, answer):
    return {
        "id": id,
        "question": question,
        "options": options,
        "answer": answer
    }
"""

# defines the function to create a new genre dictionary
# The function will create the genre to be used in the NewUserQuestions file. It will take a genre and return a dictionary representing the genre.
# must also ensure that the genre is a string and not empty. If it is not a string or is empty, it will raise a ValueError.
# the function will check if the genre is available in both the NewUserQuestions file and the PresetQuestions file. 
# If it is not available, it will return an error message. 
def create_genre(genre):
    if not isinstance(genre, str):
        raise TypeError("Genre must be a word.")
    if not genre:
        raise ValueError("Please input a genre.")
    if any(q['id'][1] == genre[0].upper() for q in load_questions("data/NewUserQuestions.json")):
        raise ValueError("Genre was already used.")
    if any(q['id'][1] == genre[0].upper() for q in load_questions("data/PresetQuestions.json")):
        raise ValueError("Genre already exists thanks to the developers.")
    return {
        "genre": genre
    }

# defines the function used to create a id based off the genre of the question and the number of questions already in the NewUserQuestions file.
# The function takes a genre and a list of existing questions, and returns a new id for the question. The format of the id is "q[genre][number]", 
# where [genre] is the first character of the genre and [number] is the count of existing questions in that genre plus one.
# if the first character of the genre is not a letter, it will return an error message.
# if the first character of the genre is a letter, it will check it's available and return the id in the format "q[genre][number]".
# if it is not available, it will add the second letter of the genre to the id and check again until it finds an available id.
# the function will raise a ValueError if the id is used in either the NewUserQuestions file or the PresetQuestions file. 
def create_id(genre, existing_questions):
    if not genre[0].isalpha():
        raise ValueError("Invalid genre. The first character must be a letter.")
    count = sum(1 for q in existing_questions if q['id'][1] == genre[0].upper())
    new_id = f"q{genre[0].upper()}{count + 1}"
    while any(q['id'] == new_id for q in existing_questions):
        if len(genre) > 1:
            new_id = f"q{genre[0].upper()}{genre[1].upper()}{count + 1}"
        else:
            raise ValueError("No available ID for the given genre.")
    return new_id

"""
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
"""