from tkinter import *
from tkinter import messagebox

from flashcard_class import Flashcard

window = Tk()
window.title("Spanish Flashcards")
window.config(bg="linen", padx=40, pady=40)

MAX_CARDS = 1000
BG = "linen"
ACCENT = "firebrick"
TEXT = "gray10"

setup_frame = Frame(window, bg=BG)
setup_frame.pack()

Label(setup_frame, text=f"How many cards? (1–{MAX_CARDS})",
      bg=BG, fg=TEXT, font=("Arial", 14, "bold")).pack()
card_entry = Entry(setup_frame)
card_entry.pack()
card_entry.focus()

def start_flashcards():
    raw = card_entry.get().strip()
    try:
        amount = int(raw)
    except ValueError:
        messagebox.showerror("Invalid input", "Please enter a whole number.")
        return
    if not 1 <= amount <= MAX_CARDS:
        messagebox.showerror("Out of range", f"Enter a number between 1 and {MAX_CARDS}.")
        return
    setup_frame.destroy()
    launch_deck(amount)

Button(setup_frame, text="Start", command=start_flashcards,
       bg="steelblue", fg="white", activebackground="steelblue",
       font=("Arial", 12, "bold"), padx=16, pady=6).pack(pady=10)

current = 0
total = 0
flashcard = None
counter_var = StringVar()

def launch_deck(amount):
    global total, current, flashcard
    total = amount
    current = 0
    counter_var.set(f"{current + 1}/{total}")

    counter_label = Label(window, textvariable=counter_var,
                          bg=BG, fg=ACCENT, font=("Arial", 16, "bold"))
    counter_label.pack(pady=(0, 10))

    flashcard = Flashcard(total)

    btn_frame = Frame(window, bg=BG)
    btn_frame.pack(pady=10, padx=10)

    Button(btn_frame, text="Previous", command=prev_card,
           bg="steelblue", fg="white", activebackground="steelblue",
           font=("Arial", 12, "bold"),
           padx=20, pady=10).pack(side=LEFT, padx=40)
    Button(btn_frame, text="Next", command=next_card,
           bg="steelblue", fg="white", activebackground="steelblue",
           font=("Arial", 12, "bold"),
           padx=20, pady=10).pack(side=LEFT, padx=40)


def next_card():
    global current
    if current + 1 < total:
        current += 1
        counter_var.set(f"{current + 1}/{total}")
        flashcard.next()
    else:
        messagebox.showinfo("Done", "You've reached the last card.")

def prev_card():
    global current
    if current > 0:
        current -= 1
        counter_var.set(f"{current + 1}/{total}")
        flashcard.prev()

window.mainloop()