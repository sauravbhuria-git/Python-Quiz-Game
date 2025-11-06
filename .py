import tkinter as tk
from tkinter import messagebox

# Quiz Data
quiz_data = [
    {
        "question": "What is the capital of India?",
        "options": ["Mumbai", "New Delhi", "Kolkata", "Chennai"],
        "answer": "New Delhi"
    },
    {
        "question": "Which programming language is known as the 'mother of all languages'?",
        "options": ["C", "Python", "Java", "Pascal"],
        "answer": "C"
    },
    {
        "question": "What does HTML stand for?",
        "options": ["HighText Machine Language", "HyperText Markup Language", "HyperText Machine Learning", "None of these"],
        "answer": "HyperText Markup Language"
    },
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["fun", "function", "def", "lambda"],
        "answer": "def"
    },
    {
        "question": "Which of the following is a Python framework?",
        "options": ["Flask", "React", "Laravel", "Angular"],
        "answer": "Flask"
    }
]

# Global Variables
current_q = 0
score = 0

# Function to load question
def load_question():
    global current_q
    question_label.config(text=quiz_data[current_q]["question"])
    var.set(None)
    for i in range(4):
        option_buttons[i].config(text=quiz_data[current_q]["options"][i])

# Function to check answer
def check_answer():
    global current_q, score
    selected = var.get()
    if selected == quiz_data[current_q]["answer"]:
        score += 1
    current_q += 1

    if current_q < len(quiz_data):
        load_question()
    else:
        show_result()

# Function to show final score
def show_result():
    result = f"Your Score: {score}/{len(quiz_data)}"
    remark = "Excellent! 🎉" if score >= 4 else "Good Effort 👍" if score >= 2 else "Keep Practicing 💪"
    messagebox.showinfo("Quiz Result", f"{result}\n{remark}")
    root.destroy()

# GUI Setup
root = tk.Tk()
root.title("Quiz Application")
root.geometry("500x400")
root.config(bg="#f0f8ff")

title_label = tk.Label(root, text="🎓 Python Quiz Application", font=("Arial", 18, "bold"), bg="#f0f8ff", fg="#333")
title_label.pack(pady=10)

question_label = tk.Label(root, text="", font=("Arial", 14), wraplength=400, justify="center", bg="#f0f8ff")
question_label.pack(pady=20)

var = tk.StringVar()
option_buttons = []
for i in range(4):
    btn = tk.Radiobutton(root, text="", variable=var, value="", font=("Arial", 12), bg="#f0f8ff")
    btn.pack(anchor="w", padx=100)
    option_buttons.append(btn)

next_button = tk.Button(root, text="Next", command=check_answer, font=("Arial", 12, "bold"), bg="#4CAF50", fg="white")
next_button.pack(pady=30)

load_question()
root.mainloop()
