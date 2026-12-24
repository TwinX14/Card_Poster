
import tkinter as tk

L_BG = "#C9ECF2"
D_BG = "#C9ECF2"
PANEL = "#111B30"
CYAN = "#35E7E0"
DARKBLUE = "#1600D6"
PURPLE = "#B99AFF"
WHITE = "#FFFFFF"
GRAY = "#A3B4CE"

root = tk.Tk()
root.title("کارت‌پستال‌ساز هوشمند")
root.state("zoomed")
root.configure(bg=L_BG)

header = tk.Frame(root, bg=L_BG)
header.pack(fill="x", padx=30, pady=20)

logo = tk.Label(
    header,
    text="کارت‌پستال‌ساز هوشمند",
    font=("0 Tabassom", 25, "bold"),
    bd=15,
    fg=DARKBLUE,
    bg=CYAN
)
logo.pack(side="right")

qs = [
    "نام شما چیست؟",
    "نسبت شما با فرد مخاطب چیست؟",
    "اگر بخواهی او را در یک کلمه توصیف کنی، چه می‌گویی؟",
    "در زندگی از او چه یاد گرفته‌ای؟"
]

answers = {
    "name":"",
    "him":"",
    "word":"",
    "in_life":"",
}


current_question = 0

name_label = tk.Label(
    root,
    text=qs[current_question],
    font=("B Koodak", 30, "bold"),
    fg="red",
    bg=L_BG
)
name_label.place(relx=0.5, rely=0.3, anchor="center")

entry = tk.Entry(
    root,
    font=("B Koodak", 30),
    fg="black",
    justify="center",
    insertbackground="black",
    relief="solid",
    borderwidth=1
)
entry.place(relx=0.5, rely=0.5, anchor="center")


def next_question():
    global current_question

    answer = entry.get()
    answers.append(answer)#     X
    current_question += 1

    if current_question < len(qs):
        name_label.config(text=qs[current_question])
        entry.delete(0, tk.END)
    else:
        name_label.config(text="پاسخ‌ها ثبت شدند!")
        entry.destroy()
        next_btn.destroy()

        print(answers)


next_btn = tk.Button(
    root,
    text="بعدی",
    font=("B Titr", 18),
    bg=CYAN,
    fg=DARKBLUE,
    command=next_question
)
next_btn.place(relx=0.5, rely=0.65, anchor="center")

root.mainloop()
