# This file contains the logic for handling the storage of new quiz questions.   
# The goal is to be able to create and store new questions in the NewUserQuestions file.
# We also want to be able to retrieve and load questions from the NewUserQuestions file.
import json
from logic import load_questions
from pathlib import Path
import time

# Pathway to the locally saved user questions
DATA_FOLDER = Path(__file__).resolve().parent / "data"
USER_FILE = DATA_FOLDER / "NewUserQuestions.json"
SCORES_FILE = DATA_FOLDER / "Scores.json"

# This function is used to retreive pre-existing questions and validates the JSON Storage.
# This function also reads from the NewUserQuestions.json
def load_user_questions():

    if not USER_FILE.exists():
        return []

    if USER_FILE.stat().st_size == 0:
        return[]

    try:
        with open(USER_FILE, "r", encoding="utf-8") as file:
            questions = json.load(file)

        if not isinstance(questions,list):
            raise ValueError("Question storage must contain a list!")

        return questions

    except json.JSONDecodeError:
        raise ValueError("The user questions file contains invalid JSON")

# This function is used to save all new questions while also preventing duplicate IDs and preserving pre-existing questions
# This function calls to load_user_questions
def save_user_questions(new_questions):
    DATA_FOLDER.mkdir(parents=True, exist_ok=True)

    existing_questions = load_user_questions()
    # Makes a collection of all the used ids
    existing_ids = {q["id"] for q in existing_questions}

    # Makes a collection of the ids from new questions
    new_ids = [q["id"] for q in new_questions]

    # Prevents the possibility of dublicate ids being generated
    if len(new_ids) != len(set(new_ids)):
        raise ValueError("Duplicate ids have been detected")

    # Prevents conflicts with already saved questions
    if any(qid in existing_ids for qid in new_ids):
        raise ValueError("Question Id exists")

    existing_questions.extend(new_questions)

    with open(USER_FILE, "w", encoding="utf-8") as file:
        json.dump(existing_questions, file, indent=4)

# This function is used to validate new genres and prevent conflicts with pre-existing genres
# This function calls to load_user_questions
def create_genre(genre):
    if not isinstance(genre, str):
        raise TypeError("Genre must be a string.")
    genre = genre.strip()
    if not genre:
        raise ValueError("Please input a genre.")
    existing_questions = load_user_questions()
    if any(
        q.get("genre", "").lower() == genre.lower()
        for q in existing_questions
    ):
        raise ValueError("Genre already exists.")

    # Prevent custom genres from conflicting with preset genres
    if genre.lower() in ("animal", "animals", "animal quiz",
                         "geography", "geography quiz"):
        raise ValueError("This genre already exists in the preset quizzes.")

    return {"genre": genre}

# This function generates the unique genre prefixes or reuses an existing prefix
# This function uses existing questions and load_questions()
def create_genre_code(genre, existing_questions):
    genre = genre.strip().upper()
    if not genre or not genre[0].isalpha():
        raise ValueError("Genre must begin with a letter.")
    # Reuse the code already assigned to this genre
    for question in existing_questions:
        if question.get("genre", "").casefold() == genre.casefold():
            question_id = question["id"]
            return question_id[1:].rstrip("0123456789")
    # Get existing codes from user and preset questions
    all_questions = existing_questions.copy()
    preset_file = DATA_FOLDER / "PresetQuestions.json"
    if preset_file.exists():
        all_questions.extend(load_questions(preset_file))
    used_codes = set()
    for question in all_questions:
        question_id = question["id"]
        if question_id.startswith("q"):
            code = question_id[1:].rstrip("0123456789")
            used_codes.add(code)

    # Find the first available prefix
    for length in range(1, len(genre) + 1):
        code = genre[:length]

        if code not in used_codes:
            return code

    raise ValueError("No available genre code.")

# This function is used to generate a unique ID for a particular genre
# This function calls create_genre_code()
def create_id(genre, existing_questions):
    genre = genre.strip()

    if not genre:
        raise ValueError("Genre cannot be empty.")

    code = create_genre_code(genre, existing_questions)

    numbers = []

    for question in existing_questions:
        # Only count questions from the matching genre
        if question.get("genre", "").casefold() == genre.casefold():

            question_id = question["id"]
            prefix = f"q{code}"

            if question_id.startswith(prefix):
                suffix = question_id[len(prefix):]

                if suffix.isdigit():
                    numbers.append(int(suffix))

    next_number = max(numbers, default=0) + 1

    return f"q{code}{next_number:03d}"

# This function retrieves previously recorded quiz results
# this function reads from Scores.json
def load_scores():
    if not SCORES_FILE.exists() or SCORES_FILE.stat().st_size == 0:
        return []
    try:
        with open(SCORES_FILE, "r", encoding="utf-8") as file:
            scores = json.load(file)
        return scores if isinstance(scores, list) else []
    except json.JSONDecodeError:
        return []

# This function calculates the percentage, records the date and stores quiz results.
# This function calls load_scores()
def save_score(genre, score, total, results):
    DATA_FOLDER.mkdir(parents=True, exist_ok=True)
    scores = load_scores()
    scores.append({
        "genre": genre,
        "score": score,
        "total": total,
        "percentage": round((score / total) * 100, 1) if total > 0 else 0,
        "date": time.strftime("%m/%d/%Y"),
        "results": results
    })
    with open(SCORES_FILE, "w", encoding="utf-8") as file:
        json.dump(scores, file, indent=4)

