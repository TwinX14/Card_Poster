
import tkinter as tk
import json as js

root = tk.Tk()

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
    else:
        root.configure(bg="#06004A")
        btn_style.config(bg="#06004A", fg="white")
    return current_custome



btn_style = tk.Button(root, text="🔆", font=("Arial", 20), bg="#06004A", fg="white", command=change_custome)
btn_style.config(bd=0, padx=0, pady=0)
btn_style.place(x=20, y=20)

root.configure(bg="#06004A")
root.title("Task manager")
root.state("zoomed")

def get():
    value = entry.get()
    with open("tasks.json", "w", encoding="utf-8") as f:
        js.dump(value, f, ensure_ascii=False)

    entry.delete(0, tk.END)


btn_save = tk.Button(root, text="Enter", font=("Arial", 8, "bold"), width=5, height=2, bg="light gray", fg="black", command=get)
btn_save.place(x=500, y=300)

entry = tk.Entry(root, font=("B koodak", 20, "bold"), width=15, bg="light gray", fg="black")
entry.pack(padx=10, pady=300)



root.mainloop()
