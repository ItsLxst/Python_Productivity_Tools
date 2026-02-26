from tkinter import *
from tkinter import messagebox
from random import choice,randint,shuffle
import pyperclip
import json
# ---------------------------- CONSTANTS --------------------------------------- #
WHITE = "#FFFFFF"       # Background (Clean Shirt)
BLOOD_RED = "#9b0000"   # Accents (Eyes/Uniform)
BLACK = "#232323"       # Text (Hair)
FONT_NAME = "Arial"
# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def generate_password():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    password_letter = [choice(letters) for _ in range(randint(8, 10))]
    password_symbol = [choice(symbols) for _ in range(randint(2, 4))]
    password_number = [choice(numbers) for _ in range(randint(2, 4))]

    password_list = password_letter + password_symbol + password_number
    shuffle(password_list)

    password = "".join(password_list)
    password_entry.insert(0, password)
    pyperclip.copy(password)
# ---------------------------- SAVE PASSWORD ------------------------------- #
def save_data():

    website = website_entry.get()
    email = email_username_entry.get()
    password = password_entry.get()
    new_data = {
        website :{
        "email": email,
        "password": password
        }
    }

    if len(website) == 0 or len(password) == 0 or len(email) == 0:
        messagebox.showerror("Error", "Please fill all the fields")
    else:
        try:
            with open("data.json", "r") as data_file:
                # Reading old data
                data = json.load(data_file)

        except FileNotFoundError:
            with open("data.json", "w") as data_file:
                json.dump(new_data, data_file, indent=4)
        else:
            # Update old data with new data
            data.update(new_data)
            # Save the updated data
            with open("data.json", "w") as data_file:
                json.dump(data, data_file, indent=4)
        finally:
            website_entry.delete(0, END)
            password_entry.delete(0, END)
# ---------------------------- SEARCHING JSON ------------------------------- #
def find_password():
    website = website_entry.get()

    if len(website) == 0:
        messagebox.showerror("Error", "Please enter a website name to search")
        return

    try:
        with open("data.json", "r") as data_file:
            data = json.load(data_file)
    except FileNotFoundError:
        messagebox.showerror("Error", "File not found.")
    else:
        if website in data:
            email = data[website]["email"]
            password = data[website]["password"]
            messagebox.showinfo(website, f"Email: {email}\nPassword: {password}")
        else:
            messagebox.showerror("Error", f"No detail for {website}.")
# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Yumeko Password Manager")
window.config(padx=20, pady=20, bg=WHITE)

canvas = Canvas(width=200, height=200, highlightthickness=0, bg=WHITE)
yumeko_img = PhotoImage(file="logo.png")
canvas.create_image(100, 100, image=yumeko_img)
canvas.grid(row=0,column=1)

website_label = Label(text="Website:",font=(FONT_NAME,15),fg=BLACK,bg=WHITE)
website_label.grid(row=1,column=0)

website_entry = Entry(width=35,highlightthickness=0,fg=BLACK,bg=WHITE)
website_entry.focus()
website_entry.grid(row=1,column=1,sticky="EW")

email_username_label = Label(text="Email/Username:",font=(FONT_NAME,15),fg=BLACK,bg=WHITE)
email_username_label.grid(row=2,column=0)

email_username_entry = Entry(width=35,highlightthickness=0,fg=BLACK,bg=WHITE)
email_username_entry.insert(0, "lost@hotmail.com")
email_username_entry.grid(row=2,column=1,sticky="EW")

password_label = Label(text="Password:",font=(FONT_NAME,15),fg=BLACK,bg=WHITE)
password_label.grid(row=3,column=0)

password_entry = Entry(width=21,highlightthickness=0,fg=BLACK,bg=WHITE)
password_entry.grid(row=3,column=1,sticky="EW")

password_generate = Button(text="Generate Password", highlightbackground=WHITE, fg=BLOOD_RED, bg=WHITE,command=generate_password)
password_generate.grid(row=3, column=2)

search_button = Button(text="Search", highlightbackground=WHITE, fg=BLOOD_RED, bg=WHITE, command=find_password)
search_button.grid(row=1, column=2, sticky="EW")

add_button = Button(text="Add", width=36, highlightbackground=WHITE, fg=BLOOD_RED, bg=WHITE,command=save_data)
add_button.grid(row=4, column=1, sticky="EW")

window.mainloop()