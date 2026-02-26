import pandas as pd
from tkinter import *
import random

BACKGROUND_COLOR = "#B1DDC6"
LANG_NAME_FONT = ("Ariel",40,"italic")
WORD_FONT = ("Ariel",60,"bold")

try:
    data = pd.read_csv("data/words_to_learn.csv")
except FileNotFoundError:
    data = pd.read_csv("data/french_words.csv")

word_to_learn = data.to_dict(orient="records")


window = Tk()
window.title("Flash Card Quiz")
window.config(padx=50, pady=50, bg=BACKGROUND_COLOR)

def flip_card():
    flash_card.itemconfig(front,image=flash_card_back)
    flash_card.itemconfig(language_name, text="English", fill="white")
    flash_card.itemconfig(card_word,text=current_card["English"],fill="white")


def next_card():
    global current_card, flip_timer
    window.after_cancel(flip_timer)

    current_card = random.choice(word_to_learn)

    flash_card.itemconfig(front, image=flash_card_front)
    flash_card.itemconfig(card_word, text=current_card["French"], fill="black")
    flash_card.itemconfig(language_name, text="French", fill="black")

    flip_timer = window.after(3000, func=flip_card)

def is_known():
    word_to_learn.remove(current_card)

    data = pd.DataFrame(word_to_learn)
    data.to_csv("data/words_to_learn.csv", index=False)
    next_card()

flip_timer = window.after(3000, func=flip_card)

flash_card = Canvas(width=800, height=526, highlightthickness=0,bg=BACKGROUND_COLOR)
flash_card_front = PhotoImage(file="./images/card_front.png")
flash_card_back = PhotoImage(file="./images/card_back.png")
front = flash_card.create_image(400,263,image=flash_card_front)
language_name =flash_card.create_text(400,150,font=LANG_NAME_FONT,text="French")
card_word = flash_card.create_text(400, 263, font=WORD_FONT, text="word")
flash_card.grid(row=0,column=0,columnspan=2)

wrong_img = PhotoImage(file="./images/wrong.png")
wrong_button = Button(image=wrong_img,highlightthickness=0,bg=BACKGROUND_COLOR,bd=0,activebackground=BACKGROUND_COLOR,command=next_card)
wrong_button.grid(row=1,column=0)

right_img = PhotoImage(file="./images/right.png")
right_button = Button(image=right_img,highlightthickness=0,bg=BACKGROUND_COLOR,bd=0,activebackground=BACKGROUND_COLOR,command=is_known)
right_button.grid(row=1,column=1)

next_card()
window.mainloop()