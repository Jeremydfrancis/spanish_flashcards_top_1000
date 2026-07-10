from tkinter import *
from data import *
class Flashcard(Button):
    def __init__(self, amount):
        super().__init__()
        self.flipped = False
        self.amount = amount
        self.cards = [get_data(i) for i in range(amount)]
        self.index = 0
        self.configure(width=80, height=20, fg="gray10",
                       highlightthickness=4, highlightbackground="dark sea green",
                       font=("Times New Roman", 14, "bold"),
                       text="", command=lambda: self.flip_over())
        self.pack()
        self.change_word(False)

    def flip_over(self):
        self.flipped = not self.flipped
        self.change_word(self.flipped)

    def change_word(self, flipped):
        card = self.cards[self.index]
        if flipped:
            self.configure(text=card[3], background="powderblue",
                           activebackground="powderblue")
        else:
            self.configure(text=card[1], background="lemonchiffon",
                           activebackground="lemonchiffon")
    def current(self):
        return self.cards[self.index]

    def next(self):
        if self.index < len(self.cards) - 1:
            self.index += 1
        self.flipped = False
        self.change_word(self.flipped)
        return self.current()

    def prev(self):
        if self.index > 0:
            self.index -= 1
        self.flipped = False
        self.change_word(self.flipped)
        return self.current()