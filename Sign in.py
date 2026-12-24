
import tkinter as tk
import json as js

root = tk.Tk()


def Unused_Style():
    pass
    #-------Unused_Style-------#

    # img1 = tk.PhotoImage(file="C:/Users/Parsa System/Pictures/sun.png")
    # img2 = tk.PhotoImage(file="C:/Users/Parsa System/Pictures/moon.png")
    # img1 = img1.subsample(4, 4)
    # img2 = img2.subsample(4,4)
    # current_image = [img1]

    # def change_image():
    #     current_image[0] = img2 if current_image[0] == img1 else img1
    #     btn_style.config(image=current_image[0])
    #     if current_image[0] == img2:
    #         root.configure(bg="#F5F5F5")
    #     else:
    #         root.configure(bg="#06004A")
    #     return current_image

    # btn_style = tk.Button(root, image=img1, command=change_image)
    # btn_style.config(bd=0, padx=0, pady=0)
    # btn_style.place(x=20, y=20)

    #-------------------#


#-------Style-------#

current_custome = ["🔆"]


def change_custome():
    current_custome[0] = "🌙" if current_custome[0] == "🔆" else "🔆"
    btn_style.config(text=current_custome[0])

    if current_custome[0] == "🌙":
        root.configure(bg="#F5F5F5")
        btn_style.config(bg="#F5F5F5", fg="black")
        titr_label.config(bg="#F5F5F5", fg="black")
        error_label.config(bg="#F5F5F5", fg="black")
    else:
        root.configure(bg="#06004A")
        btn_style.config(bg="#06004A", fg="white")
        titr_label.config(bg="#06004A", fg="white")
        error_label.config(bg="#06004A", fg="white")

    return current_custome


btn_style = tk.Button(
    root, text="🔆", font=("Arial", 20),
    bg="#06004A", fg="white", command=change_custome
)
btn_style.config(bd=0, padx=0, pady=0)
btn_style.place(x=20, y=20)

root.configure(bg="#06004A")
root.title("Task manager")
root.state("zoomed")


def write():
    password = pass_entry.get()
    username = name_entry.get()

    try:
        passwords = load()
        can_pass = passwords.get(username) == password

        if can_pass:
            error_label.config(
                text="Login successful!",
                bg="green"
            )
        else:
            error_label.config(
                text="Username or password is incorrect❌",
                bg="red"
            )

    except FileNotFoundError:
        error_label.config(
            text="Programing error(passwords.json not found!)",
            bg="light coral"
        )

    except (js.JSONDecodeError, AttributeError):
        error_label.config(
            text="Programing error(Invalid JSON file!)",
            bg="light coral"
        )


def load():
    with open("passwords.json", "r", encoding="utf-8") as i:
        return js.load(i)


titr_label = tk.Label(
    root, text="Sign In",
    font=("Arial", 70, "bold"),
    fg="white", bg="#06004A"
)
titr_label.pack(padx=10, pady=100)


name_entry = tk.Entry(
    root, font=("B koodak", 20, "bold"),
    width=15, bg="light gray", fg="black"
)
name_entry.pack(padx=10, pady=20)


pass_entry = tk.Entry(
    root, font=("B koodak", 20, "bold"),
    width=15, bg="light gray", fg="black",
    show="*"
)
pass_entry.pack(padx=20, pady=20)


btn_save = tk.Button(
    root, text="Enter",
    font=("Arial", 15, "bold"),
    width=40, height=4,
    bg="green", fg="black",
    activebackground="light green",
    command=write
)
btn_save.pack(padx=10, pady=80)


error_label = tk.Label(
    root, text="",
    font=("Arial", 20, "bold"),
    fg="white", bg="#06004A"
)
error_label.pack(padx=10, pady=6)


root.mainloop()
