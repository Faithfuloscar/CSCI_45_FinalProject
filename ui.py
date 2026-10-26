import tkinter as tk
from tkinter import messagebox


class TriviaGame:
    def __init__(self, root):
        self.root = root
        
        self.root.title("Trivia Game")
        self.root.geometry("850x500")
        self.root.configure(bg="#a0d6eb")
        
        self.current_genre = None
        self.questions = []
        self.current_question_index = 0
        self.score = 0
        self.selected_option = tk.StringVar()
        
        self.create_main_menu()

    def create_main_menu(self):
        
        main_label = tk.Label(self.root, text="Trivia Game", font=('Arial', 20, "bold"), bg="#a0d6eb")
        main_label.pack(padx=20, pady=10)

        buttonframe = tk.Frame(self.root, bg="#a0d6eb")
        buttonframe.columnconfigure(0, weight=1)
        buttonframe.columnconfigure(1, weight=1)
        buttonframe.columnconfigure(2, weight=1)

        btn1 = tk.Button(buttonframe, text="Play", font=('Arial', 20), bg="#4eb94e", fg="white", command=print("placeholder for play button"))
        btn1.grid(row=0, column=1, sticky=tk.W+tk.E, padx=10, pady=5)

        btn2 = tk.Button(buttonframe, text="Editor", font=('Arial', 20), bg="#927777", fg="white", command=print("placeholder for editor button"))
        btn2.grid(row=1, column=1, sticky=tk.W+tk.E, padx=10, pady=5)

        btn3 = tk.Button(buttonframe, text="Results", font=('Arial', 20), bg="#5be9e9", command=print("placeholder for results button"))
        btn3.grid(row=2, column=1, sticky=tk.W+tk.E, padx=10, pady=5)

        btn4 = tk.Button(buttonframe, text="Exit", font=('Arial', 20), bg="#ec4569", fg="white", command=self.root.quit)
        btn4.grid(row=3, column=1, sticky=tk.W+tk.E, padx=10, pady=5)

        buttonframe.pack(padx=40, pady=50)

