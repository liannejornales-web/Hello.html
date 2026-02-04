import tkinter as tk
import random

root = tk.Tk()
root.title("Hello...")
root.geometry("420x300")
root.configure(bg="#ffc0cb")

canvas = tk.Canvas(root, width=420, height=300, bg="#ffc0cb", highlightthickness=0)
canvas.place(x=0, y=0)

hearts = []

def create_heart():
    x = random.randint(0, 400)
    y = 320
    size = random.randint(14, 22)
    heart = canvas.create_text(x, y, text="💖", font=("Arial", size))
    hearts.append(heart)

def float_hearts():
    if random.random() < 0.3:
        create_heart()

    for heart in hearts[:]:
        canvas.move(heart, 0, -1)
        if canvas.coords(heart)[1] < -10:
            canvas.delete(heart)
            hearts.remove(heart)

    root.after(50, float_hearts)

messages = [
    "I've kind of liked you for a long time now",
    "I didn't say anything before because I didn't want to make this weird..",
    "But I realized I'd rather be honest than keep it to myself.",
    "You mean more to me than you probably know.",
    "So… I wanted to ask something special.."
]

current_step = 0

def next_message():
    global current_step
    current_step += 1

    if current_step < len(messages):
        label.config(text=messages[current_step])
    else:
        show_final_question()

def show_final_question():
    label.config(text="Will you be my valentine? <3")
    ok_button.pack_forget()
    yes_no_frame.pack(pady=20)

def yes_clicked():
    label.config(
        text="Screenshot this and send it to me.\n"
             "Thank you so much, see you soon! <3"
    )
    yes_no_frame.pack_forget()

def no_clicked():
    label.config(
        text="I understand and I respect your answer.\n"
             "Thank you for being honest with me.\n"
             "I wish you nothing but happiness! :>"
    )
    yes_no_frame.pack_forget()

label = tk.Label(
    root,
    text=messages[0],
    wraplength=350,
    font=("Arial", 12),
    bg="#ffc0cb",
    justify="center"
)
label.pack(pady=30)

ok_button = tk.Button(
    root,
    text="OK",
    width=10,
    command=next_message
)
ok_button.pack(pady=10)

yes_no_frame = tk.Frame(root, bg="#ffc0cb")

yes_btn = tk.Button(
    yes_no_frame,
    text="Yes",
    width=10,
    command=yes_clicked
)
yes_btn.grid(row=0, column=0, padx=10)

no_btn = tk.Button(
    yes_no_frame,
    text="No",
    width=10,
    command=no_clicked
)
no_btn.grid(row=0, column=1, padx=10)

float_hearts()
root.mainloop()