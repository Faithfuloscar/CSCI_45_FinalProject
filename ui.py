import tkinter as tk
from tkinter import messagebox
# using Pillow to display images
from PIL import Image, ImageTk, ImageOps
from pathlib import Path
# This imports from the file logic.py
import logic
import storage
import random

#This is the main window which tells it how big it will be the color of the background and the title
class TriviaGame:
    def __init__(self, root):
        self.root = root

        self.Menu_bg = "#386FA4"
        self.base_width = 850
        self.base_height = 700
        
        self.root.title("Trivia Game")
        self.root.geometry(f"{self.base_width}x{self.base_height}")
        self.root.minsize(650,550)
        self.root.configure(bg=self.Menu_bg)
        
        self.create_main_menu()

#below this is going to allow for the window to be clear so it can go to the next window.
    def clear_screen(self):
        self.root.unbind("<Configure>")

        for widget in self.root.winfo_children():
            widget.destroy()

# This function creates the main menu
    def create_main_menu(self):
        self.clear_screen()
        self.root.configure(bg=self.Menu_bg)

        main_Label = tk.Label(self.root, text="Trivia Game", font=('Arial', 40, "bold"), bg=self.Menu_bg, fg="#E9CF5B")
        main_Label.pack(padx=20, pady=10)

        buttonframe = tk.Frame(self.root, bg=self.Menu_bg)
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

#This is a button so you are able to reset data / Turns back to original form

        reset_btn = tk.Button(
            self.root,
            text="Reset All Data",
            font=('Arial', 12, 'bold'),
            bg='red',
            fg='white',
            command=self.reset_all_data
        )
        reset_btn.place(relx=0.0, rely=1.0, anchor="sw", x=20, y=-20)

    def reset_all_data(self):
        confirm = messagebox.askyesno(
            "Reset All Data",
            "Are you sure you want to delete all custom quizzes, and saved scores?\n\nThis cannot be undone."
        )
        if not confirm:
            return

        base_dir = Path(__file__).resolve().parent
        scores_file = base_dir / "data" / "Scores.json"
        user_questions_file = base_dir / "data" / "NewUserQuestions.json"
        images_dir = base_dir / "images"

        if scores_file.exists():
            scores_file.write_text("[]", encoding="utf-8")

        if user_questions_file.exists():
            user_questions_file.write_text("[]", encoding="utf-8")

        preset_images = {"Animal_Background.jpg", "Nature_Background.jpg"}
        if images_dir.exists():
            for img_file in images_dir.iterdir():
                if img_file.is_file() and img_file.name not in preset_images:
                    try:
                        img_file.unlink()
                    except OSError:
                        pass

        messagebox.showinfo("Reset Complete", "All custom quizzes and saved scores have been cleared.")

# This function creates the quiz screen
    def create_quiz_screen(self):
        self.clear_screen()
        self.root.configure(bg="#386FA4")
        self.quiz_frame =tk.Frame(
            self.root,
            bg="#386FA4"
        )
        self.quiz_frame.pack(pady=20)

#This is a tracker to tell the person what question they are on during the Quiz
        self.questions_counter_label = tk.Label(
            self.root,
            text="",
            font=('arial', 14, 'bold'),
            bg=self.quiz_bg,
            fg=self.quiz_fg
        )
        self.questions_counter_label.place(relx=1.0, rely=1.0,anchor="se", x=-20, y=-20)

# This function creates the buttons in images
    def create_image_button(self, parent, text, image_name, command):
        image_path = Path(__file__).resolve().parent / "images" / image_name

        with Image.open(image_path) as image:
            resized_image = ImageOps.fit(
                image,
                (300, 100),
                method=Image.Resampling.LANCZOS
            )

        button_image = ImageTk.PhotoImage(resized_image)

        button = tk.Button(
            parent,
            image=button_image,
            text=text,
            compound="center",
            font=("Arial", 20, "bold"),
            fg="#F8E9C9",
            command=command
        )

        button.image = button_image

        return button

#creates the genre menu so you can select each of the different genres
    def create_genre_menu(self):
        self.clear_screen()

        title_Label = tk.Label(self.root, text="Select a Quiz Genre", font=("Arial", 40, "bold"),bg="#386FA4", fg="#E9CF5B")
        title_Label.pack(pady=20)

        genre_frame = tk.Frame(self.root, bg="#386Fa4")
        genre_frame.pack(pady=20)

        # loading the questions that users have created
        user_questions = storage.load_user_questions()

        # used to collect the unique genre names
        custom_genres = sorted({
            question["genre"]
            for question in user_questions
            if question.get("genre")
        })

        # button for animal quiz TODO: change the color to animal related image or something like that
        animal_btn = self.create_image_button(
            genre_frame,
            "Animal Quiz",
            "Animal_Background.jpg",
            # this command will start the animal quiz when the button is clicked
            command=lambda: self.start_quiz("Animal Quiz")
        )
        animal_btn.pack(pady=5)

        # button for geography quiz TODO: change the color to geography related image or something like that
        geography_btn = self.create_image_button(
            genre_frame,
            "Geography Quiz",
            "Nature_Background.jpg",
            # this command will start the geography quiz when the button is clicked
            command=lambda: self.start_quiz("Geography Quiz")
        )
        geography_btn.pack(pady=5)

        # This is to create a button for each custom quiz
        for genre in custom_genres:
            custom_btn = tk.Button(
                genre_frame, 
                text=f"{genre} Quiz",
                font=('Arial', 16, "bold"),
                background= "#927777",
                foreground="#F8E9C9",
                width=25,
                height=2,
                command=lambda g=genre: self.start_quiz(g)
            )
            custom_btn.pack(pady=5)

        # this is to create a back button to the main menu
        back_btn = tk.Button(
            genre_frame,
            text="Back To Main Menu",
            font=('Arial', 14),
            bg="#ec4569",
            width=25,
            height=2,
            command=self.create_main_menu
        )
        back_btn.pack(pady=25)

    # this function will start the quiz based on the genre and load the questions based of Genre ID.
    def start_quiz(self, genre):
        self.current_genre = genre
        self.current_question_index = 0
        self.score = 0
        self.quiz_results = []
        self.quiz_bg = "#386FA4"
        self.quiz_fg = "#F8E9C9"

        # Load preset questions
        file_path = (
            Path(__file__).resolve().parent
            / "data"
            / "PresetQuestions.json"
        )

        questions = logic.load_questions(file_path)

        # Select questions for the chosen genre
        if genre == "Animal Quiz":
            self.questions = [
                q for q in questions if q["id"][1] == "A"
            ]

        elif genre == "Geography Quiz":
            self.questions = [
                q for q in questions if q["id"][1] == "G"
            ]
        # Else option to for the new questions made by users
        else:
            user_questions = storage.load_user_questions()

            self.questions = [
                q for q in user_questions
                if q.get("genre", "").casefold() == genre.casefold()
            ]

#Used to make questiions in random order
        random.shuffle(self.questions)

        # Create quiz interface and display first question
        self.create_quiz_screen()
        self.show_question()

    # this function will show the question and the options for the user to select from.
    def show_question(self):
        if self.current_question_index < len(self.questions):
            question = self.questions[self.current_question_index]

            self.questions_counter_label.config(
                text=f"Question {self.current_question_index + 1} / {len(self.questions)}"
            )
            # Remove only the previous question widgets
            for widget in self.quiz_frame.winfo_children():
                widget.destroy()

            # Display the current question
            question_label = tk.Label(
                self.quiz_frame,
                text=question['question'],
                font=('Arial', 35, 'bold'),
                bg=self.quiz_bg,
                fg=self.quiz_fg,
                wraplength=750
            )
            question_label.pack(pady=20)

            # Frame to hold the answer buttons
            options_frame = tk.Frame(
                self.quiz_frame,
                bg=self.quiz_bg
            )
            options_frame.pack(pady=10)

            # Store answer buttons for color feedback
            self.answer_buttons = []

#Makes all of the answers in different order
            shuffled_options = question['options'].copy()
            random.shuffle(shuffled_options)

            for option in shuffled_options:
                option_btn = tk.Button(
                    options_frame,
                    text=option,
                    font=('Arial', 14),
                    bg="#e9cf5b",
                    width=35,
                    height=2,
                    wraplength=380,
                    command=lambda opt=option: self.check_answer(opt)
                )

                self.answer_buttons.append(option_btn)
                option_btn.pack(pady=5)

        else:
            self.show_final_score()
    
    # this function will check if the answer is correct and update the score accordingly.
    def check_answer(self, selected_option):
        current_q = self.questions[self.current_question_index]
        correct_answer = current_q['answer']
        is_correct = (selected_option == correct_answer)

        self.quiz_results.append(
            {
            "question": current_q['question'],
            "selected": selected_option,
            "correct": correct_answer,
            "is_correct": is_correct
        }
        )

        # this will check if the answer is correct and update the score accordingly
        if is_correct:
            self.score += 1

        # this will prevent the user from clicking multiple choices
        for btn in self.answer_buttons:
            btn.config(command=lambda: None)

            if btn.cget("text") == selected_option:
                if selected_option == correct_answer:
                    btn.config(bg="green")
                else:
                    btn.config(bg="red")
        self.root.after(500, self.next_question)

    def next_question(self):
        self.current_question_index += 1
        self.show_question()

    # this function will show the final score after the quiz is completed.
    def show_final_score(self):
        self.clear_screen()

# Saves the scores to Scores.json
        storage.save_score(
            self.current_genre,
            self.score,
            len(self.questions),
            self.quiz_results
        )

        score_label = tk.Label(self.root, text=f"Your Score: {self.score}/{len(self.questions)}", font=('Arial', 20, "bold"), bg="#386FA4", fg='white')
        score_label.pack(pady=20)

        # This will display if the user passed or failed based on a 70% passing score
        passing_score = 0.7 * len(self.questions)

        if self.score >= passing_score:
            result_label = tk.Label(self.root, text="Congratulations! You passed!", font=('Arial', 16, "bold"), bg="#386FA4", fg="#55FF7F")
        else:
            result_label = tk.Label(self.root, text="Sorry, you failed better luck next time.", font=('Arial', 16, "bold"), bg="#386FA4", fg="red")
        result_label.pack(pady=10)

#This is a button so you can jump to view all of your scores
        Score_jump_btn = tk.Button(
            self.root,
            text="View Your Scores",
            font=('Arial', 14),
            bg="Pink",
            command=self.create_score_menu
        )
        Score_jump_btn.pack(pady=5)
        
        # This button will take the user back to the main menu after viewing their score
        back_btn = tk.Button(
            self.root,
            text="Back To Main Menu",
            font=('Arial', 14),
            bg="#ec4569",
            command=self.create_main_menu
        )
        back_btn.pack(pady=5)

# these below are place holders and will be used in the future of development:
# you will be able to put in information into the boxes to make your own quiz.

# Below editor menu notes
#New note 11/12/26, The editor seems to be almost done but I want to add a way to set a custom color for the text and background
# also might need to make sure that genre ids dont conflict / Other than that it seems complete.

# Notes: There is still more to be worked on with the editor but I have a good amount of it in but I still want to add more to it.
# Still more to fix with the editor, I added stuff as a place holder and will change it at a later time.
# Adding notes for each thing will be made later

    def create_editor_menu(self):
        self.clear_screen()

        main_Label = tk.Label(
            self.root, 
            text="Quiz Creator", 
            font=('Arial', 20, "bold"), 
            bg="#386FA4", 
            fg="white"
            )
        main_Label.pack(padx=20, pady=10)

        editor_frame = tk.Frame(
            self.root, 
            bg="#386FA4")
        editor_frame.pack(pady=20)

        #Input genre name
        genre_label = tk.Label(
            editor_frame, 
            text="Enter Genre Name:", 
            font=('Arial', 16, "bold"), 
            bg="#386FA4", 
            fg="white")
        genre_label.pack(pady=5)

        genre_entry = tk.Entry(editor_frame, font=('Arial', 16), width=30)
        genre_entry.pack(pady=10)

        next_btn_frame = tk.Frame(editor_frame, bg="#386FA4")
        next_btn_frame.pack(pady=10)
#Button to go next
        next_btn = tk.Button(
            next_btn_frame, 
            text="Add Questions", 
            font=('Arial', 16), 
            bg="#4eb94e", 
            fg="white",
            command=lambda: self.lock_in_genre(genre_entry.get())
        )
        next_btn.pack(side=tk.LEFT, padx=10)

#Back to the main menu button
        back_btn = tk.Button(
            next_btn_frame, 
            text="Back To Main Menu", 
            font=('Arial', 14), 
            bg="#ec4569", 
            fg="white", 
            command=self.create_main_menu
        )
        back_btn.pack(side=tk.LEFT, padx=10)

#takess the genre that you filled in and and you start adding questions to it and if you leave it blank it give you a warning.
    def lock_in_genre(self, genre_name):
        if not genre_name.strip():
            messagebox.showerror("Error", "Please input a genre name!")
            return
        
        self.current_editing_genre = genre_name.strip()
        self.current_list_questions = []
        
        self.create_question_builder_menu()

#this is the window so that you can start building you own quiz
    def create_question_builder_menu(self):
        self.clear_screen()

        title_text = f"Adding Questions to Genre: {self.current_editing_genre}"
        title_Label = tk.Label(self.root, 
            text=title_text, 
            font=("Arial", 18, "bold"), 
            bg="#386FA4",
            fg='white'
        )
        title_Label.pack(pady=10)

        main_container = tk.Frame(self.root,bg="#386FA4")
        main_container.pack(
            fill=tk.BOTH, 
            expand=True, 
            padx=20, 
            pady=20
            )

        builder_frame = tk.Frame(main_container, bg="#386FA4")
        builder_frame.pack(side=tk.LEFT,
            fill=tk.BOTH, 
            expand=False, 
            padx=20, 
            pady=20
        )

#Input Questions Area
        tk.Label(builder_frame,
            text="Enter Question:",
            font=('Arial', 16), 
            bg="#386FA4",
            fg='white'
            ).pack()
        question_entry = tk.Entry(
            builder_frame, 
            font=('Arial', 14), 
            width=40
        )
        question_entry.pack(pady=5, fill=tk.X)

#Input Options Area
        tk.Label(builder_frame, 
        text="Enter Options with comma separating each:", 
        font=('Arial', 16), 
        bg="#386FA4",
        fg='white'
        ).pack(anchor=tk.W)
        options_entry = tk.Entry(builder_frame, 
            font=('Arial', 14), 
            width=40
        )
        options_entry.pack(pady=5, fill=tk.X)

#Input Answer Area
        tk.Label(builder_frame, 
            text="Enter Correct Answer:", 
            font=('Arial', 16), 
            bg="#386FA4",
            fg='white'
        ).pack()
        answer_entry = tk.Entry(builder_frame, 
            font=('Arial', 14), 
            width=40
        )
        answer_entry.pack(pady=5, fill=tk.X)

#This displays the number of questions that have been added into the genre.
        status_label = tk.Label(builder_frame, 
            text="Questions Added: 0", 
            font=('Arial', 14), 
            bg="#386FA4", 
            fg="red"
        )
        status_label.pack(pady=5)

        btn_frame = tk.Frame(builder_frame, 
            bg="#386FA4")
        btn_frame.pack(pady=10, fill=tk.X)

# The below things are what gets shown on the right side of the editor menu so you can see what was already added.
        right_panel = tk.Frame(main_container, bg="#386FA4")
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=20)

        preview_label = tk.Label(right_panel, 
            text="Preview of Questions Added:", 
            font=('Arial', 14, "bold"), 
            bg="#386FA4",
            fg='white'
        )
        preview_label.pack(anchor=tk.W)

        right_frame = tk.Frame(right_panel, bg="#386FA4")
        right_frame.pack(fill=tk.BOTH, expand=True, pady=10)

        canvas = tk.Canvas(right_frame, bg="#386FA4")
        scrollbar = tk.Scrollbar(right_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg="#386FA4")

# This allows the user to scoll throught the question
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas_window = canvas.create_window((2, 2), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.bind(
            "<Configure>",
            lambda e: canvas.itemconfig(canvas_window, width=e.width - 4)
        )
        scrollbar.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)

        def on_mousewheel(event):
            if scrollable_frame.winfo_reqheight() > canvas.winfo_height():
                canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

        canvas.bind("<Enter>", lambda e: canvas.bind_all("<MouseWheel>", on_mousewheel))
        canvas.bind("<Leave>", lambda e: canvas.unbind_all ("<MouseWheel>"))

#This is how you will be able to delete questions that you have add in the genre
        def delete_question(index):
            del self.current_list_questions[index]
            status_label.config(text=f"Removed question {index + 1}")
            refresh_preview_list()

        def refresh_preview_list():
            for widget in scrollable_frame.winfo_children():
                widget.destroy()

            if not self.current_list_questions:
                tk.Label(
                    scrollable_frame,
                    text="No questions added yet.",
                    font=('Arial', 12, 'bold'),
                    bg="#386FA4",
                    fg="white"
                ).pack(pady=20)
                canvas.yview_moveto(0)
                return

            for idx, question in enumerate(self.current_list_questions):
                q_item = tk.Frame(scrollable_frame, bg="#386FA4", bd=1, relief=tk.SOLID, padx=5, pady=5)
                q_item.pack(fill=tk.X, expand=True, pady=2,padx=5)

                del_btn = tk.Button(
                    q_item, 
                    text="✕", 
                    font=('Arial', 10, 'bold'), 
                    bg="#ec4569", 
                    fg="white", 
                    bd=0, 
                    padx=5,
                    command=lambda idx=idx: delete_question(idx)
                )
                del_btn.pack(side=tk.RIGHT, padx=5)


                formatted_options = ", ".join(question['options'])
                txt = f"Q{idx+1}: {question['question']}\nOptions: {formatted_options}\nAns: {question['answer']}"
                lbl = tk.Label(q_item, 
                    text=txt, 
                    font=('Arial', 10, 'bold'), 
                    bg="#cadfe7", 
                    justify=tk.LEFT, 
                    anchor="w",
                    wraplength=165
                )
                lbl.pack(side=tk.LEFT, fill=tk.X, expand=True)

        refresh_preview_list()
                
        #The user puts their info inside the boxes and checks if it was done correctly
        def add_to_genre():
            question_text = question_entry.get().strip()
            options_text = options_entry.get().strip()
            ans_text = answer_entry.get().strip()

            if not question_text or not options_text or not ans_text:
                messagebox.showerror("Error", "Please fill in all fields before adding a question!")
                return

            options_list = [opt.strip() for opt in options_text.split(',')]
            if len(options_list) != 4 or any(not opt for opt in options_list):
                messagebox.showerror(
                    "Error",
                    "Please enter exactly four non-empty answer choices."
                 )
                return

            if ans_text not in options_list:
                messagebox.showerror(
                    "Error",
                    "The correct answer must match one of the four options."
                )
                return
            
            # Gets the previously saved questions and the questions currently being created
            existing_questions = (
                storage.load_user_questions()
                + self.current_list_questions
            )
            # Generates a unique id based on the genre
            new_question_id = storage.create_id(
                self.current_editing_genre,
                existing_questions
            )
            # Creates the new question dictionary
            new_questions = {
                "id": new_question_id,
                "genre": self.current_editing_genre,
                "question": question_text,
                "options": options_list,
                "answer": ans_text
            }

            self.current_list_questions.append(new_questions)

            question_entry.delete(0, tk.END)
            options_entry.delete(0, tk.END)
            answer_entry.delete(0, tk.END)
            status_label.config(text=f"Added question {len(self.current_list_questions)}")

            refresh_preview_list()

            self.root.update_idletasks()
            canvas.yview_moveto(1.0)

#This is the button to add a question in the Editor Menu
        add_btn = tk.Button(
            btn_frame,
            text="Add Question",
            font=('Arial', 14),
            bg="#4eb94e", 
            fg="white", 
            command=add_to_genre
        )
        add_btn.pack(side=tk.LEFT, padx=10)

#This is the button which saves all the questions in the Editor Menu
        save_btn = tk.Button(
            btn_frame, 
            text="Save All Questions", 
            font=('Arial', 14), 
            bg="#5be9e9", 
            fg="white", 
            command=self.finalize_genre_save
        )
        save_btn.pack(side=tk.LEFT, padx=10)

#This will let you go back but it is a safety net so you can verify before going back
        def confirm_go_back_genre():
            if self.current_list_questions:
                answer = messagebox.askyesno(
                    "Confirm Go Back",
                    "Are you sure you want to go back? Any unsaved questions will be lost."
            )
                if not answer:
                    return
            self.create_editor_menu()

#Back to the genre menubutton
        back_btn = tk.Button(
            btn_frame, 
            text="Go Back", 
            font=('Arial', 14), 
            bg="#ec4569", 
            fg="white", 
            command=confirm_go_back_genre
        )
        back_btn.pack(side=tk.LEFT, padx=10)

    # This is how we are going to save the questions that are added from the Editor Menu
    def finalize_genre_save(self):
        if not self.current_list_questions:
            messagebox.showwarning(
                "Warning",
                "You didn't add any questions to save yet!"
            )
            return
        try:
            # Checks whether the genre is valid and unused
            storage.create_genre(self.current_editing_genre)

            # Saves all created questions to the JSON file
            storage.save_user_questions(self.current_list_questions)

            # 
            messagebox.showinfo(
                "Success",
                f"Successfully saved {len(self.current_list_questions)} "
                f"questions to '{self.current_editing_genre}'!"
            )

            self.create_main_menu()

        except (ValueError, TypeError, OSError) as error:
            messagebox.showerror("Error", str(error))


# this is how you be able to view your score of the different genres and quizzes you have done.

    def create_score_menu(self):
        self.clear_screen()
        self.root.configure(bg="#386FA4")

        main_Label = tk.Label(
            self.root, 
            text="Viewing Your Scores", 
            font=('Arial', 20, "bold"), 
            bg="#386FA4",
            fg="white"
            )
        
        main_Label.pack(padx=20, pady=10)

        text_Label = tk.Label(
            self.root, 
            text="Click On A Quiz Genre To View it", 
            font=('Arial', 16, "bold"), 
            bg="green",
            fg="white"
            )
        
        text_Label.pack(padx=5, pady=5)

        score_frame = tk.Frame(self.root, 
            bg="#386FA4",
            highlightbackground="white",
            highlightcolor="white",
            highlightthickness=2
            )
        score_frame.pack(fill=tk.BOTH, expand=True, padx=140, pady=(10, 40))

#Below had a lot with the scrolling up and down when their is a lot of genres quizes etc
        canvas = tk.Canvas(score_frame, bg="#386FA4", highlightthickness=0)
        scrollbar = tk.Scrollbar(score_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg="#386FA4")

        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas_window = canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.bind("<Configure>", lambda e: canvas.itemconfig(canvas_window, width=e.width))

        scrollbar.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)

        def on_mousewheel(event):
            if scrollable_frame.winfo_reqheight() > canvas.winfo_height():
                canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

        canvas.bind("<Enter>", lambda e: canvas.bind_all("<MouseWheel>", on_mousewheel))
        canvas.bind("<Leave>", lambda e: canvas.unbind_all("<MouseWheel>"))

        scores = storage.load_scores()

#This filler when their is no quizzes done yet
        if not scores:
            tk.Label(
                scrollable_frame,
                text="No scores saved yet. Play a quiz first!",
                font=('Arial', 14, "bold"),
                bg="#386FA4",
                fg="white"
            ).pack(pady=40)
        else:
            grouped_scores = {}
            for entry in scores:
                genre = entry.get("genre", "Unknown Quiz")
                grouped_scores.setdefault(genre, []).append(entry)

            for genre, attempts in grouped_scores.items():
                count = len(attempts)
                attempt_word = "Attempt" if count == 1 else "Attempts"
                latest = attempts[-1]

                btn_text = (
                    f"{genre}\n"
                    f"Attempts: {count} {attempt_word}  |  Latest Score: {latest['score']}/{latest['total']} ({latest['percentage']}%)"
                )

                quiz_btn = tk.Button(
                    scrollable_frame,
                    text=btn_text,
                    font=('Arial', 13, "bold"),
                    fg="black",
                    bg="#ffd700",
                    activebackground="#E9CF5B",
                    pady=10,
                    cursor="hand2",
                    command=lambda g=genre, a=attempts: self.show_genre_attempts(g, a)
                )
                quiz_btn.pack(fill=tk.X, pady=6, padx=10)
#back button 
        def go_back():
            canvas.unbind_all("<MouseWheel>")
            self.create_main_menu()

        back_btn = tk.Button(
            self.root,
            text="Back To Main Menu",
            font=('Arial', 14),
            bg="#ec4569",
            fg="white",
            command=go_back
        )
        back_btn.pack(pady=15)

    def show_genre_attempts(self, genre, attempts):
        self.root.unbind_all("<MouseWheel>")
        self.clear_screen()
        self.root.configure(bg="#386FA4")

#This had your attempts counting for the genres.
        tk.Label(
            self.root,
            text=f"{genre} — {len(attempts)} {'Attempt' if len(attempts) == 1 else 'Attempts'}",
            font=('Arial', 20, "bold"),
            bg="#386FA4",
            fg="#E9CF5B"
        ).pack(pady=(15, 10))

        list_frame = tk.Frame(
            self.root,
            bg="#386FA4",
            highlightbackground="white",
            highlightthickness=2
        )
        list_frame.pack(fill=tk.BOTH, expand=True, padx=140, pady=(10, 40))

#More scroll menus
        canvas = tk.Canvas(list_frame, bg="#386FA4", highlightthickness=0)
        scrollbar = tk.Scrollbar(list_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg="#386FA4")

        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas_window = canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.bind("<Configure>", lambda e: canvas.itemconfig(canvas_window, width=e.width))

        scrollbar.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)

        def on_mousewheel(event):
            if scrollable_frame.winfo_reqheight() > canvas.winfo_height():
                canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

        canvas.bind("<Enter>", lambda e: canvas.bind_all("<MouseWheel>", on_mousewheel))
        canvas.bind("<Leave>", lambda e: canvas.unbind_all("<MouseWheel>"))

#This is what is displayed such as scores, percentage, how many questions you got right, and the date 
        total_attempts = len(attempts)
        for idx, entry in enumerate(reversed(attempts)):
            attempt_num = total_attempts - idx
            passed = entry['percentage'] >= 70
            status = "PASSED" if passed else "FAILED"
            btn_text = (
                f"Attempt #{attempt_num} — {entry['score']}/{entry['total']} Questions Correct "
                f"({entry['percentage']}%) [{status}]\n"
                f"Date: {entry.get('date')}"
            )

            attempt_btn = tk.Button(
                scrollable_frame,
                text=btn_text,
                font=('Arial', 10, "bold"),
                bg="#ffd700",
                activebackground="#E9CF5B",
                pady=8,
                cursor="hand2",
                command=lambda e=entry, g=genre, a=attempts: self.show_score_details(e, g, a)
            )
            attempt_btn.pack(fill=tk.X, pady=5, padx=10)

        def back_to_quizzes():
            canvas.unbind_all("<MouseWheel>")
            self.create_score_menu()

        tk.Button(
            self.root,
            text="Back To Quizzes",
            font=('Arial', 14),
            bg="#ec4569",
            fg="white",
            command=back_to_quizzes
        ).pack(pady=15)

#This goes more in depth and shows lots of info about what is correct and incorrect on the quiz
    def show_score_details(self, entry, genre=None, attempts=None):
        self.root.unbind_all("<MouseWheel>")
        self.clear_screen()
        self.root.configure(bg="#386FA4")

        passed = entry['percentage'] >= 70
        status = "PASSED" if passed else "FAILED"

        tk.Label(
            self.root,
            text=f"{entry['genre']} — {entry['score']}/{entry['total']} ({entry['percentage']}%) [{status}]",
            font=('Arial', 18, "bold"),
            bg="#386FA4",
            fg="#E9CF5B"
        ).pack(pady=(15, 5))

        tk.Label(
            self.root,
            text=f"Date: {entry.get('date')}",
            font=('Arial', 12),
            bg="#386FA4",
            fg="white"
        ).pack(pady=(0, 10))

        details_frame = tk.Frame(
            self.root,
            bg="#386FA4",
            highlightbackground="white",
            highlightthickness=2
        )
        details_frame.pack(fill=tk.BOTH, expand=True, padx=60, pady=10)

#Below more scrolling content
        canvas = tk.Canvas(details_frame, bg="#386FA4", highlightthickness=0)
        scrollbar = tk.Scrollbar(details_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg="#386FA4")

        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas_window = canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.bind("<Configure>", lambda e: canvas.itemconfig(canvas_window, width=e.width))

        scrollbar.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)

        def on_mousewheel(event):
            if scrollable_frame.winfo_reqheight() > canvas.winfo_height():
                canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

        canvas.bind("<Enter>", lambda e: canvas.bind_all("<MouseWheel>", on_mousewheel))
        canvas.bind("<Leave>", lambda e: canvas.unbind_all("<MouseWheel>"))

        results = entry.get("results", [])
        if not results:
            tk.Label(
                scrollable_frame,
                text="No question details saved for this older attempt.",
                font=('Arial', 13, "bold"),
                bg="#386FA4",
                fg="white"
            ).pack(pady=40)
        else:
            for idx, item in enumerate(results, start=1):
                is_correct = item.get("is_correct", False)
                card_bg = "#d4f7d4" if is_correct else "#ec4569"
                mark = "Correct" if is_correct else "Incorrect"

                card = tk.Frame(scrollable_frame, bg=card_bg, bd=1, relief=tk.SOLID, padx=12, pady=8)
                card.pack(fill=tk.X, padx=10, pady=5)

#Shows your answer and correct answer and question
                card_text = (
                    f"Q{idx}: {item.get('question', '')}  [{mark}]\n"
                    f"Your Answer: {item.get('selected', '')}\n"
                    f"Correct Answer: {item.get('correct', '')}"
                )
                tk.Label(
                    card,
                    text=card_text,
                    font=('Arial', 11, "bold"),
                    bg=card_bg,
                    fg="#1D1C1C",
                    justify=tk.LEFT,
                    anchor="w",
                    wraplength=630
                    ).pack(fill=tk.X)


        def back_to_attempts():
            canvas.unbind_all("<MouseWheel>")
            if genre and attempts is not None:
                self.show_genre_attempts(genre, attempts)
            else:
                self.create_score_menu()
#Go back button
        tk.Button(
            self.root,
            text="Go Back",
            font=('Arial', 14),
            bg="#ec4569",
            fg="white",
            command=back_to_attempts
        ).pack(pady=10)