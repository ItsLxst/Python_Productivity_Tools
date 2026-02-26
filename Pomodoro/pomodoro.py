from tkinter import *
import math
# ---------------------------- CONSTANTS ------------------------------- #
CREAM = "#FAF4E4"       # Background color (Warm Paper)
INK_BLUE = "#3E4A58"    # Text color (Dark Grey/Blue)
SAGE_GREEN = "#A8D5BA"  # Work Timer color
SAKURA_PINK = "#FFB5B5" # Break Timer color
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
repeat = 0
timer = None
# ---------------------------- TIMER RESET ------------------------------- #
def timer_reset():
    window.after_cancel(timer)
    canvas.itemconfig(timer_text, text="00:00")
    label_timer.config(text="Timer", fg=SAGE_GREEN)
    canvas.itemconfig(canvas_img, image=study)
    label_checkmark.config(text="")
    global repeat
    repeat = 0
# ---------------------------- TIMER MECHANISM ------------------------------- #
def timer_start():
    global repeat
    repeat += 1
    work_second = WORK_MIN * 60
    short_break_second = SHORT_BREAK_MIN * 60
    long_break_second = LONG_BREAK_MIN * 60

    if repeat % 8 == 0:
        countdown(long_break_second)
        label_timer.config(text="Long Break", fg=SAKURA_PINK)
        canvas.itemconfig(canvas_img, image=break_photo)
    elif repeat % 2 == 0:
        countdown(short_break_second)
        label_timer.config(text="Short Break", fg=SAKURA_PINK)
        canvas.itemconfig(canvas_img, image=break_photo)
    else:
        countdown(work_second)
        label_timer.config(text="Timer", fg=SAGE_GREEN)
        canvas.itemconfig(canvas_img, image=study)
# ---------------------------- COUNTDOWN MECHANISM ------------------------------- #
def countdown(count):

    min_count = math.floor(count / 60)
    seconds_count = count % 60
    if seconds_count < 10:
        seconds_count = f"0{seconds_count}"
    canvas.itemconfig(timer_text, text=f"{min_count}:{seconds_count}")
    if count > 0:
        global timer
        timer = window.after(1000,countdown, count - 1)
    else:
        timer_start()
        mark = ""
        for _ in range(math.floor(repeat / 2)):
            mark += "✓"
        label_checkmark.config(text=mark)
# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Kaoruko Focus Pomodoro")
window.config(padx=100, pady=50, bg=CREAM)


label_timer = Label(text="Timer",font=(FONT_NAME,50),fg=SAGE_GREEN,bg=CREAM)
label_timer.grid(row=0,column=1)

canvas = Canvas(width=400,height=400,bg=CREAM, highlightthickness=0)
study = PhotoImage(file="study.png")
break_photo = PhotoImage(file="break.png")
canvas_img = canvas.create_image(200,200,image=study)
timer_text = canvas.create_text(320,150,text="00:00",fill=INK_BLUE, font=(FONT_NAME, 40, "bold"))
canvas.grid(row=1,column=1)

button_start = Button(text="Start",highlightthickness=0,highlightbackground=CREAM,command=timer_start)
button_start.grid(row=2,column=0)

button_reset = Button(text="Reset",highlightthickness=0,highlightbackground=CREAM,command=timer_reset)
button_reset.grid(row=2,column=2)

label_checkmark = Label(font=(FONT_NAME,50),fg=SAGE_GREEN,bg=CREAM)
label_checkmark.grid(row=3,column=1)

window.mainloop()