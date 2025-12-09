import tkinter as tk 
import winsound  # 🔊 For sound effects
from tkinter import messagebox
import random
import pygame
from PIL import Image, ImageTk

pygame.mixer.init()

# 30 True/False Questions
tf_questions = [
    {"question": "Java is an object-oriented programming language.", "correct_answer": "True"},
    {"question": "The 'main' method in Java must be public and static.", "correct_answer": "True"},
    {"question": "Java supports multiple inheritance using classes.", "correct_answer": "False"},
    {"question": "The keyword 'final' prevents a variable from being changed.", "correct_answer": "True"},
    {"question": "Java uses pointers like C++.", "correct_answer": "False"},
    {"question": "Java code is compiled into bytecode.", "correct_answer": "True"},
    {"question": "The JVM stands for Java Virtual Machine.", "correct_answer": "True"},
    {"question": "Java arrays are dynamic in size.", "correct_answer": "False"},
    {"question": "The '==' operator compares object content in Java.", "correct_answer": "False"},
    {"question": "Java has automatic garbage collection.", "correct_answer": "True"},
    {"question": "The 'this' keyword refers to the current object.", "correct_answer": "True"},
    {"question": "Java supports operator overloading.", "correct_answer": "False"},
    {"question": "Interfaces in Java can contain default methods.", "correct_answer": "True"},
    {"question": "Java is platform-dependent.", "correct_answer": "False"},
    {"question": "The 'break' statement exits a loop immediately.", "correct_answer": "True"},
    {"question": "Java's 'String' is a primitive data type.", "correct_answer": "False"},
    {"question": "Java supports method overloading.", "correct_answer": "True"},
    {"question": "The 'super' keyword refers to the parent class.", "correct_answer": "True"},
    {"question": "Java's 'switch' statement can use strings.", "correct_answer": "True"},
    {"question": "Java does not support recursion.", "correct_answer": "False"},
    {"question": "The 'continue' statement skips the current loop iteration.", "correct_answer": "True"},
    {"question": "Java's 'try-catch' is used for exception handling.", "correct_answer": "True"},
    {"question": "Java classes can be declared inside methods.", "correct_answer": "True"},
    {"question": "Java has a built-in GUI library called Swing.", "correct_answer": "True"},
    {"question": "The keyword 'static' means the method belongs to the object.", "correct_answer": "False"},
    {"question": "Java supports lambda expressions.", "correct_answer": "True"},
    {"question": "Java's 'ArrayList' allows duplicate elements.", "correct_answer": "True"},
    {"question": "Java's 'HashSet' allows duplicate elements.", "correct_answer": "False"},
    {"question": "Java's 'Scanner' class is used for output.", "correct_answer": "False"},
    {"question": "Java's 'System.out.println()' is used for printing to console.", "correct_answer": "True"}
]

# 30 Multiple Choice Questions
mc_questions = [
    {
        "question": "Which keyword is used to inherit a class in Java?",
        "options": ["implements", "extends", "inherits", "super"],
        "correct_answer": "extends"
    },
    {
        "question": "Which method is the entry point of a Java program?",
        "options": ["start()", "main()", "run()", "init()"],
        "correct_answer": "main()"
    },
    {
        "question": "Which of the following is NOT a primitive data type in Java?",
        "options": ["int", "float", "boolean", "String"],
        "correct_answer": "String"
    },
    {
        "question": "Which keyword is used to create an object?",
        "options": ["class", "new", "this", "object"],
        "correct_answer": "new"
    },
    {
        "question": "What does JVM stand for?",
        "options": ["Java Variable Method", "Java Virtual Machine", "Java Verified Module", "Java View Manager"],
        "correct_answer": "Java Virtual Machine"
    },
    {
        "question": "Which access modifier makes a member visible only within its own class?",
        "options": ["public", "private", "protected", "default"],
        "correct_answer": "private"
    },
    {
        "question": "Which collection class allows duplicate elements?",
        "options": ["Set", "Map", "List", "Enum"],
        "correct_answer": "List"
    },
    {
        "question": "Which exception is thrown when dividing by zero?",
        "options": ["IOException", "ArithmeticException", "NullPointerException", "RuntimeException"],
        "correct_answer": "ArithmeticException"
    },
    {
        "question": "Which loop guarantees at least one execution?",
        "options": ["for", "while", "do-while", "foreach"],
        "correct_answer": "do-while"
    },
    {
        "question": "Which keyword is used to prevent inheritance?",
        "options": ["static", "final", "private", "abstract"],
        "correct_answer": "final"
    },
    {
        "question": "Which method is used to compare strings in Java?",
        "options": ["==", "equals()", "compare()", "match()"],
        "correct_answer": "equals()"
    },
    {
        "question": "Which package contains Scanner class?",
        "options": ["java.io", "java.util", "java.lang", "java.text"],
        "correct_answer": "java.util"
    },
    {
        "question": "Which keyword is used to handle exceptions?",
        "options": ["throw", "try", "catch", "finally"],
        "correct_answer": "catch"
    },
    {
        "question": "Which of the following is a wrapper class?",
        "options": ["int", "Integer", "float", "boolean"],
        "correct_answer": "Integer"
    },
    {
        "question": "Which keyword is used to define an interface?",
        "options": ["class", "interface", "abstract", "extends"],
        "correct_answer": "interface"
    },
    {
        "question": "Which method is used to read user input?",
        "options": ["System.in.read()", "Scanner.nextLine()", "BufferedReader.read()", "InputStream.read()"],
        "correct_answer": "Scanner.nextLine()"
    },
    {
        "question": "Which keyword is used to refer to the parent class?",
        "options": ["this", "super", "parent", "base"],
        "correct_answer": "super"
    },
    {
        "question": "Which of the following is used to declare a constant?",
        "options": ["static", "final", "const", "immutable"],
        "correct_answer": "final"
    },
    {
        "question": "Which class is used to create a thread?",
        "options": ["Runnable", "Thread", "Process", "Executor"],
        "correct_answer": "Thread"
    },
    {
        "question": "Which keyword is used to throw an exception?",
        "options": ["catch", "throw", "throws", "try"],
        "correct_answer": "throw"
    },
    {
        "question": "Which keyword is used to define a subclass?",
        "options": ["extends", "inherits", "implements", "subclass"],
        "correct_answer": "extends"
    },
    {
        "question": "Which method is used to start a thread?",
        "options": ["run()", "start()", "execute()", "begin()"],
        "correct_answer": "start()"
    },
    {
        "question": "Which keyword is used to implement an interface?",
        "options": ["extends", "inherits", "implements", "interface"],
        "correct_answer": "implements"
    },
    {
        "question": "Which class is used for formatted output?",
        "options": ["System.out", "Formatter", "PrintWriter", "Scanner"],
        "correct_answer": "Formatter"
    },
    {
        "question": "Which keyword is used to define an abstract method?",
        "options": ["abstract", "virtual", "interface", "method"],
        "correct_answer": "abstract"
    },
    {
        "question": "Which keyword is used to exit from a loop?",
        "options": ["exit", "stop", "break", "return"],
        "correct_answer": "break"
    },
    {
        "question": "Which class is used to store key-value pairs?",
        "options": ["List", "Set", "Map", "Array"],
        "correct_answer": "Map"
    },
    {
        "question": "Which keyword is used to refer to the current object?",
        "options": ["this", "self", "me", "object"],
        "correct_answer": "this"
    },
    {
        "question": "Which keyword is used to import a package?",
        "options": ["include", "import", "use", "package"],
        "correct_answer": "import"
    }
]

# function to center window and lock it
def center_window(window, width, height):
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()

    x = (screen_width // 2) - (width // 2)
    y = (screen_height // 2) - (height // 2)

    window.geometry(f"{width}x{height}+{x}+{y}")
    window.resizable(False, False)

class WelcomeScreen:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("LOGIC CLASH")
        # TANGGALIN YUNG PADDING!
        # self.root.config(padx=20, pady=20, bg="#fba002")

        center_window(self.root, 500, 400)
        
        # CREATE CANVAS for background - FULL SIZE
        canvas = tk.Canvas(self.root, width=500, height=400, highlightthickness=0)
        canvas.place(x=0, y=0)
        
        # Load music
        try:
            pygame.mixer.music.load("Summertimesaga.mp3")
            pygame.mixer.music.set_volume(0.1)
            pygame.mixer.music.play(-1)
        except:
            print("Music file not found!")

        # Load background image - FULL SIZE
        try:
            bg_image = Image.open("bg2.jpg")
            bg_image = bg_image.resize((500, 400))  # FULL window size
            self.bg_photo = ImageTk.PhotoImage(bg_image)
            canvas.create_image(0, 0, image=self.bg_photo, anchor="nw")  # Top-left anchor
        except Exception as e:
            canvas.config(bg="#fba002")
            print(f"Image not found: {e}")

        # Text on canvas - CENTERED
        canvas.create_text(
            250, 160,  # Center position (500/2, 400/2.5)
            text="WELCOME TO LOGIC CLASH QUIZ",
            fill="white",
            font=("Algerian", 18, "bold")
        )

        # Button - CENTERED
        self.sign_in_btn = tk.Button(
            self.root,
            text="Sign In",
            font=("Arial", 14,"bold"),
            width=20,
            bg="#313b2f",
            fg="white",
            command=self.go_to_login
        )
        self.sign_in_btn.place(relx=0.5, rely=0.89, anchor="center")

        self.root.mainloop()

    def go_to_login(self):
        self.root.destroy()
        Name()

class Name:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("LOGIC CLASH - Sign In")
        center_window(self.root, 500, 400)

        # CREATE CANVAS for background
        canvas = tk.Canvas(self.root, width=500, height=400, highlightthickness=0)
        canvas.place(x=0, y=0)
        
        # Load background image
        try:
            bg_image = Image.open("bg2.jpg")
            bg_image = bg_image.resize((500, 400))
            self.bg_photo = ImageTk.PhotoImage(bg_image)
            canvas.create_image(0, 0, image=self.bg_photo, anchor="nw")
        except Exception as e:
            canvas.config(bg="#fba002")
            print(f"Image not found: {e}")

        # Sign In Label - USING CANVAS TEXT
        canvas.create_text(250, 40, text="🧩🤯LOGIC CLASH⚔️🧠", fill="white", font=("algerian", 16,"bold"))

        # Name Label - USING CANVAS TEXT
        canvas.create_text(250, 100, text="Enter Your Name:", fill="white", font=("Arial", 14,))
        self.name_entry = tk.Entry(self.root, font=("Arial", 14), width=30)
        self.name_entry.place(relx=0.5, rely=0.32, anchor="center")

        # Course Label - USING CANVAS TEXT
        canvas.create_text(250, 180, text="Course/Section:", fill="white", font=("Arial", 14))
        self.course_entry = tk.Entry(self.root, font=("Arial", 14), width=30)
        self.course_entry.place(relx=0.5, rely=0.52, anchor="center")

        # Year Level Label - USING CANVAS TEXT
        canvas.create_text(250, 260, text="Year Level:", fill="white", font=("Arial", 14))
        self.year_entry = tk.Entry(self.root, font=("Arial", 14), width=30)
        self.year_entry.place(relx=0.5, rely=0.72, anchor="center")

        # Start Button
        tk.Button(self.root, text="Start Quiz", font=("Arial", 14,"bold"), width=20, bg="#313b2f", fg="white", command=self.start_quiz).place(relx=0.5, rely=0.87, anchor="center")

        self.root.mainloop()

    def start_quiz(self):
        name = self.name_entry.get().strip()
        course = self.course_entry.get().strip()
        year = self.year_entry.get().strip()

        # Validation
        if not name or not course or not year:
            messagebox.showwarning("Error", "Please fill in all fields before starting.")
            return
    
        if not all(c.isalpha() or c.isspace() or c == '.'for c in name):
            messagebox.showwarning("Invalid Name", "Name should only contain letters and spaces and period, no numbers allowed!")
            return
        
        random.shuffle(tf_questions)
        random.shuffle(mc_questions)
        selected_tf = tf_questions[:15]
        selected_mc = mc_questions[:15]
        
        self.root.destroy()
        LetsBegin(name, course, year, selected_tf, selected_mc)

class LetsBegin:
    def __init__(self, name, course, year, selected_tf, selected_mc):
        self.root = tk.Tk()
        self.root.title("Let's Begin")
        # REMOVE: self.root.config(bg="#fba002", padx=20, pady=20)
        center_window(self.root, 500, 400)

        # CREATE CANVAS for background
        canvas = tk.Canvas(self.root, width=500, height=400, highlightthickness=0)
        canvas.place(x=0, y=0)
        
        # Load background image
        try:
            bg_image = Image.open("bg2.jpg")
            bg_image = bg_image.resize((500, 400))
            self.bg_photo = ImageTk.PhotoImage(bg_image)
            canvas.create_image(0, 0, image=self.bg_photo, anchor="nw")
        except Exception as e:
            canvas.config(bg="#fba002")
            print(f"Image not found: {e}")

        # Text on canvas - CENTERED
        canvas.create_text(
            250, 160,  # Center position (500/2, 400/2.5)
            text="WELCOME TO LOGIC CLASH QUIZ",
            fill="white",
            font=("Algerian", 18, "bold"))
        # Begin Button
        tk.Button(
            self.root, 
            text="Begin", 
            font=("Arial", 14), 
            width=20, 
            bg="#313b2f", 
            fg="white",
            command=lambda: [self.root.destroy(), TrueFalseQuiz(selected_tf, name, course, year, selected_mc)]
        ).place(relx=0.5, rely=0.89, anchor="center")

        self.root.mainloop()

class TrueFalseQuiz:
    def __init__(self, questions, name, course, year, selected_mc):
        self.name = name
        self.course = course
        self.year = year
        self.selected_mc = selected_mc

        self.window = tk.Tk()
        self.window.title("LOGIC CLASH - True/False")
        center_window(self.window, 500, 400)

        # CREATE CANVAS for background - FULL WINDOW
        bg_canvas = tk.Canvas(self.window, width=500, height=400, highlightthickness=0)
        bg_canvas.place(x=0, y=0)
        
        try:
            bg_image = Image.open("bg2.jpg")
            bg_image = bg_image.resize((500, 400))
            self.bg_photo = ImageTk.PhotoImage(bg_image)
            bg_canvas.create_image(0, 0, image=self.bg_photo, anchor="nw")
        except Exception as e:
            bg_canvas.config(bg="#fba002")
            print(f"Image not found: {e}")

        self.questions = questions
        self.index = 0
        self.score = 0
        self.answered = [False] * len(questions)
        self.skipped_indexes = []
        self.timer_job = None

        # ==================== ALTERNATIVE: Don't use Frame, place directly on window ====================
        
        # Heading - Place directly on window
        self.heading_label = tk.Label(self.window, text="🧩🤯LOGIC CLASH⚔️🧠", fg="black", font=("algerian", 20, "bold"))
        self.heading_label.place(relx=0.5, rely=0.08, anchor="center")

        # Timer and Score
        self.timer_label = tk.Label(self.window, text="Time left: 15", bg="#f816e5", fg="white", font=("Arial", 12, "bold"))
        self.timer_label.place(relx=0.15, rely=0.17, anchor="center")

        self.score_label = tk.Label(self.window, text="Score: 0", bg="#f816e5", fg="white", font=("Arial", 12, "bold"))
        self.score_label.place(relx=0.85, rely=0.17, anchor="center")

        # Question Canvas
        self.canvas = tk.Canvas(self.window, width=400, height=180, bg="white")
        self.text = self.canvas.create_text(200, 90, width=380, text="", font=("Arial", 16, "italic"))
        self.canvas.place(relx=0.5, rely=0.45, anchor="center")

        # True Button
        self.true_btn = tk.Button(self.window, text="True", width=12, bg="#4CAF50", fg="white", font=("Arial", 12, "bold"), command=lambda: self.check("True"))
        self.true_btn.place(relx=0.3, rely=0.75, anchor="center")

        # False Button
        self.false_btn = tk.Button(self.window, text="False", width=12, bg="#f44336", fg="white", font=("Arial", 12, "bold"), command=lambda: self.check("False"))
        self.false_btn.place(relx=0.7, rely=0.75, anchor="center")

        # Skip Button
        self.skip_btn = tk.Button(self.window, text="⏭️ Skip", width=12, bg="#313b2f", fg="white", font=("Arial", 12, "bold"), command=self.skip)
        self.skip_btn.place(relx=0.5, rely=0.88, anchor="center")

        self.display()
        self.window.mainloop()

    # Rest of your methods stay the same...
    def start_timer(self, time_left=15):
        if hasattr(self, "timer_job") and self.timer_job is not None:
            self.window.after_cancel(self.timer_job)

        self.time_left = time_left
        self.update_timer()

    def update_timer(self):
        if self.time_left > 0:
            self.timer_label.config(text=f"Time left: {self.time_left}")
            self.time_left -= 1
            self.timer_job = self.window.after(1000, self.update_timer)
        else:
            self.timer_label.config(text="Time's up!")
            self.time_up_wrong()

    def disable_buttons(self):
        self.true_btn.config(state="disabled")
        self.false_btn.config(state="disabled")
        self.skip_btn.config(state="disabled")

    def enable_buttons(self):
        self.true_btn.config(state="normal")
        self.false_btn.config(state="normal")
        self.skip_btn.config(state="normal")

    def display(self):
        if self.index < len(self.questions):
            if self.answered[self.index]:
                self.index += 1
                self.display()
                return
            q = self.questions[self.index]["question"]
            self.canvas.itemconfig(self.text, text=f"{self.index + 1}.  {q}")
            self.enable_buttons()
            self.start_timer(15)
        elif self.skipped_indexes:
            self.index = self.skipped_indexes.pop(0)
            self.display()
        else:
            self.end_quiz()

    def check(self, answer):
        correct = self.questions[self.index]["correct_answer"]
        if answer == correct:
            self.score += 1
            self.score_label.config(text=f"Score: {self.score}")
            self.canvas.config(bg="lightgreen")
            winsound.Beep(1000, 400)
        else:
            self.canvas.config(bg="salmon")
            winsound.Beep(500, 400)
        
        self.answered[self.index] = True
        self.disable_buttons()
        self.window.after(500, lambda: self.canvas.config(bg="white"))
        self.window.after(800, self.next_question)

    def next_question(self):
        self.index += 1
        self.display()

    def skip(self):
        if not self.answered[self.index] and self.index not in self.skipped_indexes:
            self.skipped_indexes.append(self.index)
        self.index += 1
        self.display()

    def time_up_wrong(self):
        self.canvas.config(bg="salmon")
        winsound.Beep(500, 400)
        self.answered[self.index] = True
        self.disable_buttons()
        self.window.after(500, lambda: self.canvas.config(bg="white"))
        self.window.after(800, self.next_question)

    def end_quiz(self):
        if hasattr(self, "timer_job") and self.timer_job is not None:
            self.window.after_cancel(self.timer_job)
        
        self.disable_buttons()
        self.window.after(1000, lambda: self.launch_next(self.score))

    def launch_next(self, tf_score):
        self.window.destroy()
        MultipleChoiceQuiz(self.selected_mc, tf_score, self.name, self.course, self.year)
# Multiple choice
class MultipleChoiceQuiz:
    def __init__(self, questions, tf_score, name, course, year):
        self.name = name
        self.course = course
        self.year = year
        self.tf_score = tf_score
        self.window = tk.Tk()
        self.window.title("LOGIC CLASH - Multiple Choice")
        center_window(self.window, 500, 500)

        # CREATE CANVAS for background
        bg_canvas = tk.Canvas(self.window, width=500, height=500, highlightthickness=0)
        bg_canvas.place(x=0, y=0)
        
        try:
            bg_image = Image.open("bg2.jpg")
            bg_image = bg_image.resize((500, 500))
            self.bg_photo = ImageTk.PhotoImage(bg_image)
            bg_canvas.create_image(0, 0, image=self.bg_photo, anchor="nw")
        except Exception as e:
            bg_canvas.config(bg="#f816e5")
            print(f"Image not found: {e}")

        self.questions = questions
        self.index = 0
        self.score = 0
        self.answered = [False] * len(questions)
        self.skipped_indexes = []
        self.timer_job = None

        # ==================== Place widgets directly on window ====================
        
        # Heading
        self.heading_label = tk.Label(self.window, text="🧩🤯LOGIC CLASH⚔️🧠",  fg="black", font=("Algerian", 20, "bold"))
        self.heading_label.place(relx=0.5, rely=0.06, anchor="center")

        # Timer
        self.timer_label = tk.Label(self.window, text="Time left: 15", bg="#f816e5", fg="white", font=("Arial", 12, "bold"))
        self.timer_label.place(relx=0.15, rely=0.14, anchor="center")

        # Score
        self.score_label = tk.Label(self.window, text="Score: 0", bg="#f816e5", fg="white", font=("Arial", 12, "bold"))
        self.score_label.place(relx=0.85, rely=0.14, anchor="center")

        # Question Canvas
        self.canvas = tk.Canvas(self.window, width=400, height=180, bg="white")
        self.text = self.canvas.create_text(200, 90, width=380, text="", font=("Arial", 16, "italic"), justify="center")
        self.canvas.place(relx=0.5, rely=0.40, anchor="center")

        # Create 4 option buttons
        self.buttons = []
        button_positions = [
            (0.3, 0.65),  # Button 0 - top left
            (0.7, 0.65),  # Button 1 - top right
            (0.3, 0.75),  # Button 2 - bottom left
            (0.7, 0.75)   # Button 3 - bottom right
        ]
        
        for i in range(4):
            btn = tk.Button(
                self.window, 
                text="", 
                width=20, 
                bg="#2196F3", 
                fg="white", 
                font=("Arial", 11, "bold"), 
                command=lambda i=i: self.check(i)
            )
            btn.place(relx=button_positions[i][0], rely=button_positions[i][1], anchor="center")
            self.buttons.append(btn)

        # Skip button
        self.skip_btn = tk.Button(
            self.window, 
            text="⏭️ Skip", 
            width=42, 
            bg="#313b2f", 
            fg="white", 
            font=("Arial", 12, "bold"), 
            command=self.skip
        )
        self.skip_btn.place(relx=0.5, rely=0.88, anchor="center")

        self.display()
        self.window.mainloop()

    # Timer methods
    def start_timer(self, duration=15):
        if hasattr(self, "timer_job") and self.timer_job is not None:
            self.window.after_cancel(self.timer_job)

        self.time_left = duration
        self.update_timer()

    def update_timer(self):
        if self.time_left > 0:
            self.time_left -= 1
            self.timer_label.config(text=f"Time left: {self.time_left}")
            self.timer_job = self.window.after(1000, self.update_timer)
        else:
            self.timer_label.config(text="Time is up!")
            self.time_up_wrong()

    def display(self):
        if self.index < len(self.questions):
            if self.answered[self.index]:
                self.index += 1
                self.display()
                return
            q = self.questions[self.index]
            self.canvas.itemconfig(self.text, text=f"{self.index + 1}. {q['question']}")

            # Display options
            for i, option in enumerate(q["options"]):
                self.buttons[i].config(text=option, state="normal")
            self.start_timer(15)
        elif self.skipped_indexes:
            self.index = self.skipped_indexes.pop(0)
            self.display()
        else:
            self.end_quiz()

    def check(self, i):
        selected = self.questions[self.index]["options"][i]
        correct = self.questions[self.index]["correct_answer"]
        if selected == correct:
            self.score += 1
            self.score_label.config(text=f"Score: {self.score}")
            self.canvas.config(bg="lightgreen")
            winsound.Beep(1000, 400)
        else:
            self.canvas.config(bg="salmon")
            winsound.Beep(500, 400)

        self.answered[self.index] = True
        for btn in self.buttons:
            btn.config(state="disabled")
        self.window.after(500, lambda: self.canvas.config(bg="white"))
        self.window.after(800, self.next_question)

    def next_question(self):
        self.index += 1
        self.display()

    def skip(self):
        if not self.answered[self.index] and self.index not in self.skipped_indexes:
            self.skipped_indexes.append(self.index)
        self.index += 1
        self.display()

    def time_up_wrong(self):
        self.canvas.config(bg="salmon")
        winsound.Beep(500, 400)
        self.answered[self.index] = True
        for btn in self.buttons:
            btn.config(state="disabled")
        self.window.after(500, lambda: self.canvas.config(bg="white"))
        self.window.after(800, self.next_question)

    def end_quiz(self):
        if hasattr(self, "timer_job") and self.timer_job is not None:
            self.window.after_cancel(self.timer_job)
        
        self.window.destroy()
        ResultsScreen(self.name, self.course, self.year, self.tf_score, self.score)

class ResultsScreen:
    def __init__(self, name, course, year, tf_score, mc_score):
        self.name = name
        self.course = course
        self.year = year
        
        self.window = tk.Tk()
        self.window.title("LOGIC CLASH - Results")
        center_window(self.window, 500, 600)
        
        # CREATE CANVAS for background
        bg_canvas = tk.Canvas(self.window, width=500, height=600, highlightthickness=0)
        bg_canvas.place(x=0, y=0)
        
        try:
            bg_image = Image.open("bg2.jpg")
            bg_image = bg_image.resize((500, 600))
            self.bg_photo = ImageTk.PhotoImage(bg_image)
            bg_canvas.create_image(0, 0, image=self.bg_photo, anchor="nw")
        except Exception as e:
            bg_canvas.config(bg="#fba002")
            print(f"Image not found: {e}")
        
        # Calculate scores (each correct answer is worth 2 points)
        tf_final_score = tf_score * 2
        mc_final_score = mc_score * 2
        total_score = tf_final_score + mc_final_score
        percentage = (total_score / 60) * 100
        status = "PASSED" if percentage >= 75 else "FAILED"
        
        # Heading - Place directly on window
        tk.Label(
            self.window,
            text="🧩🤯LOGIC CLASH⚔️🧠",
            fg="black",
            font=("Algerian", 20, "bold")
        ).place(relx=0.5, rely=0.05, anchor="center")
        
        # Results Canvas
        canvas = tk.Canvas(self.window, width=450, height=400, bg="white")
        canvas.place(relx=0.5, rely=0.45, anchor="center")
        
        # Display results
        canvas.create_text(225, 30, text="QUIZ COMPLETE", 
                          font=("Arial", 16, "bold"), fill="#2c3e50")
        
        y_pos = 70
        canvas.create_text(225, y_pos, text=f"Name: {self.name}", 
                          font=("Arial", 11), fill="#34495e")
        y_pos += 25
        canvas.create_text(225, y_pos, text=f"Course/Section: {self.course}", 
                          font=("Arial", 11), fill="#34495e")
        y_pos += 25
        canvas.create_text(225, y_pos, text=f"Year Level: {self.year}", 
                          font=("Arial", 11), fill="#34495e")
        
        y_pos += 35
        canvas.create_line(50, y_pos, 400, y_pos, fill="#bdc3c7", width=2)
        
        y_pos += 30
        canvas.create_text(225, y_pos, text="RESULTS", 
                          font=("Arial", 14, "bold"), fill="#2c3e50")
        
        y_pos += 35
        canvas.create_text(225, y_pos, 
                          text=f"True/False: {tf_score}/15 = {tf_final_score} points", 
                          font=("Arial", 12), fill="#16a085")
        
        y_pos += 30
        canvas.create_text(225, y_pos, 
                          text=f"Multiple Choice: {mc_score}/15 = {mc_final_score} points", 
                          font=("Arial", 12), fill="#16a085")
        
        y_pos += 35
        canvas.create_line(50, y_pos, 400, y_pos, fill="#bdc3c7", width=2)
        
        y_pos += 30
        canvas.create_text(225, y_pos, text=f"TOTAL: {total_score}/60", 
                          font=("Arial", 14, "bold"), fill="#c0392b")
        
        y_pos += 30
        canvas.create_text(225, y_pos, text=f"{percentage:.1f}%", 
                          font=("Arial", 12), fill="#7f8c8d")
        
        y_pos += 40
        status_color = "#27ae60" if percentage >= 75 else "#e74c3c"
        canvas.create_text(225, y_pos, text=status, 
                          font=("Arial", 16, "bold"), fill=status_color)
        
        # Retry Button - Place directly on window
        tk.Button(
            self.window,
            text="🔄 Retry Quiz",
            font=("Arial", 12, "bold"),
            width=18,
            bg="#313b2f",
            fg="white",
            command=self.retry_quiz
        ).place(relx=0.3, rely=0.92, anchor="center")
        
        # Exit Button - Place directly on window
        tk.Button(
            self.window,
            text="🚪 Exit",
            font=("Arial", 12, "bold"),
            width=18,
            bg="#c0392b",
            fg="white",
            command=self.new_player
        ).place(relx=0.7, rely=0.92, anchor="center")
        
        winsound.Beep(1000, 500)
        self.window.mainloop()
    
    def retry_quiz(self):
        # Shuffle and select new 15 questions each
        random.shuffle(tf_questions)
        random.shuffle(mc_questions)
        selected_tf = tf_questions[:15]
        selected_mc = mc_questions[:15]
        
        self.window.destroy()
        LetsBegin(self.name, self.course, self.year, selected_tf, selected_mc)
    
    def new_player(self):
        # Go back to sign in for new player
        self.window.destroy()
        Name()
  
# Start the application
if __name__ == "__main__":
    WelcomeScreen()