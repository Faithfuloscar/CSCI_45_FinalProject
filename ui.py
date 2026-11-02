import tkinter as tk
from tkinter import messagebox
# This imports from the file logic.py
import logic

#This is the main window which tells it how big it will be the color of the background and the title
class TriviaGame:
    def __init__(self, root):
        self.root = root
        
        self.root.title("Trivia Game")
        self.root.geometry("850x500")
        self.root.configure(bg="#a0d6eb")
        
        self.create_main_menu()

#This is going below this is going to allow for the window to be clear so it can go to the next window.

    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def create_main_menu(self):
        self.clear_screen()

        main_Label = tk.Label(self.root, text="Trivia Game", font=('Arial', 20, "bold"), bg="#a0d6eb")
        main_Label.pack(padx=20, pady=10)

        buttonframe = tk.Frame(self.root, bg="#a0d6eb")
        buttonframe.columnconfigure(0, weight=1)
        buttonframe.columnconfigure(1, weight=1)
        buttonframe.columnconfigure(2, weight=1)

#these are the buttons to select each of the following things play, editor, scores, and a quit button

        btn1 = tk.Button(buttonframe, text="Play", font=('Arial', 20), bg="#4eb94e", fg="white", command=self.create_genre_menu)
        btn1.grid(row=0, column=1, sticky=tk.W+tk.E, padx=10, pady=5)

        btn2 = tk.Button(buttonframe, text="Editor", font=('Arial', 20), bg="#927777", fg="white", command=self.create_editor_menu) 
        btn2.grid(row=1, column=1, sticky=tk.W+tk.E, padx=10, pady=5)

        btn3 = tk.Button(buttonframe, text="Scores", font=('Arial', 20), bg="#5be9e9", fg="white", command=self.create_score_menu)
        btn3.grid(row=2, column=1, sticky=tk.W+tk.E, padx=10, pady=5)

        btn4 = tk.Button(buttonframe, text="Exit", font=('Arial', 20), bg="#ec4569", fg="white", command=self.root.quit) #fix later
        btn4.grid(row=3, column=1, sticky=tk.W+tk.E, padx=10, pady=5)

        buttonframe.pack(padx=40, pady=50)

#creates the genre menu so you can select each of the different genres

    def create_genre_menu(self):
        self.clear_screen()

        title_Label = tk.Label(self.root, text="Select a Quiz Genre", font=("Arial", 22, "bold"), bg="#a0d6eb")
        title_Label.pack(pady=20)

        genre_frame = tk.Frame(self.root, bg="#a0d6eb")
        genre_frame.pack(pady=20)

        # button for animal quiz TODO: change the color to animal related image or something like that
        animal_btn = tk.Button(
            genre_frame,
            text="Animal Quiz",
            font=('Arial', 16),
            bg="#5be9e9",
            command=logic.animal_quiz
        )
        animal_btn.pack(pady=10)

        # button for geography quiz TODO: change the color to geography related image or something like that
        geography_btn = tk.Button(
            genre_frame,
            text="Geography Quiz",
            font=('Arial', 16),
            bg="#4eb94e",
            command=logic.geography_quiz
        )
        geography_btn.pack(pady=10)

        back_btn = tk.Button(
            genre_frame,
            text="back to menu",
            font=('Arial', 14),
            bg="#ec4569",
            command=self.create_main_menu
        )
        back_btn.pack(pady=25)


# these below are place holders and will be used in the future of development:
    
# you will be able to put in information into the boxes to make your own quiz.

    def create_editor_menu(self):
        self.clear_screen()

        main_Label = tk.Label(self.root, text="Editor", font=('Arial', 20, "bold"), bg="#a0d6eb")
        main_Label.pack(padx=20, pady=10)

        editor_frame = tk.Frame(self.root, bg="#a0d6eb")
        editor_frame.pack(pady=20)

        back_btn = tk.Button(
            editor_frame,
            text="Back To Main Menu",
            font=('Arial', 14),
            bg="#ec4569",
            command=self.create_main_menu
        )
        back_btn.pack(pady=25)

#this is how you be able to view your score of for the different exams/quizzes .

    def create_score_menu(self):
        self.clear_screen()

        main_Label = tk.Label(self.root, text="Viewing Your Scores", font=('Arial', 20, "bold"), bg="#a0d6eb")
        main_Label.pack(padx=20, pady=10)

        score_frame = tk.Frame(self.root, bg="#a0d6eb")
        score_frame.pack(pady=20)



        back_btn = tk.Button(
            score_frame,
            text="Back To Main Menu",
            font=('Arial', 14),
            bg="#ec4569",
            command=self.create_main_menu
        )
        back_btn.pack(pady=25)
