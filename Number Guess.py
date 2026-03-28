import tkinter as tk
import random

def auto_exit():
    result.config(text="Closing in 10 sec... ⏳", fg="white")
    root.after(10000, root.destroy)

# Game variables
number = random.randint(1, 50)
lives = 5
score = 0
time_left = 30

def update_labels():
    lives_label.config(text=f"Lives: {lives}")
    score_label.config(text=f"Score: {score}")
    timer_label.config(text=f"Time: {time_left}")

def check():
    global lives, score, number
    
    try:
        guess = int(entry.get())
        
        if guess == number:
            score += 10
            result.config(text="Correct 🎉", fg="#00ff99")
            next_level()
        else:
            lives -= 1
            if guess < number:
                result.config(text="Too Low ⬇️", fg="#ff4d4d")
            else:
                result.config(text="Too High ⬆️", fg="#ff4d4d")
            
            if lives == 0:
                if lives == 0:
                    result.config(text="Game Over 💀", fg="red")
                    entry.config(state="disabled")
                    auto_exit()
        
        update_labels()
        entry.delete(0, tk.END)
        
    except:
        result.config(text="Enter number!", fg="yellow")

def next_level():
    global number, time_left
    number = random.randint(1, 50 + score)  # harder
    time_left = 30
    update_timer()

def countdown():
    global time_left
    
    if time_left > 0:
        time_left -= 1
        update_labels()
        root.after(1000, countdown)
    else:
        result.config(text="Time Up ⏰", fg="orange")
        entry.config(state="disabled")
        auto_exit()

def update_timer():
    global time_left
    time_left = 30
    countdown()

# UI
root = tk.Tk()
root.title("Guess Game PRO 🎮")
root.geometry("400x400")
root.configure(bg="#121212")

title = tk.Label(root, text="Guess Game PRO 🎮",
                 font=("Arial", 18, "bold"),
                 bg="#121212", fg="white")
title.pack(pady=10)

# Info panel
frame = tk.Frame(root, bg="#121212")
frame.pack()

lives_label = tk.Label(frame, text="Lives: 5", fg="red", bg="#121212", font=("Arial", 12))
lives_label.grid(row=0, column=0, padx=10)

score_label = tk.Label(frame, text="Score: 0", fg="cyan", bg="#121212", font=("Arial", 12))
score_label.grid(row=0, column=1, padx=10)

timer_label = tk.Label(frame, text="Time: 30", fg="yellow", bg="#121212", font=("Arial", 12))
timer_label.grid(row=0, column=2, padx=10)

# Entry
entry = tk.Entry(root, font=("Arial", 16), justify="center")
entry.pack(pady=15)

# Buttons
tk.Button(root, text="Guess", font=("Arial", 12),
          bg="#00cc66", fg="white", width=10,
          command=check).pack()

# Result
result = tk.Label(root, text="", font=("Arial", 14),
                  bg="#121212")
result.pack(pady=20)

update_labels()
update_timer()

root.mainloop()