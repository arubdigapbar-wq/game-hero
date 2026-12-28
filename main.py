import tkinter as tk
from tkinter import messagebox
from models import Hero
from config import START_HP

hero = Hero("Aru", START_HP, 20)


def update_info():
    name_label.config(text="Кейіпкер: " + hero._name)
    hp_label.config(text=f"Денсаулық: {hero._hp}")
    power_label.config(text=f"Күші: {hero._power}")

    if hero._hp == 0:
        status_label.config(text="Кейіпкер жеңілді!", fg="red")
        damage_button.config(state="disabled")
    else:
        status_label.config(text="Шайқасқа дайын!", fg="green")


def take_damage():
    hero.take_damage(20)
    update_info()

    if hero._hp == 0:
        messagebox.showinfo("Ойын аяқталды", "Кейіпкер жеңілді!")


window = tk.Tk()
window.title("Game Hero")
window.geometry("420x350")
window.configure(bg="#202938")
window.resizable(False, False)

title = tk.Label(
    window, text="GAME HERO",
    font=("Arial", 24, "bold"),
    bg="#202938", fg="white"
)
title.pack(pady=25)

name_label = tk.Label(
    window, font=("Arial", 14),
    bg="#202938", fg="white"
)
name_label.pack(pady=10)

hp_label = tk.Label(
    window, font=("Arial", 14),
    bg="#202938", fg="#4ade80"
)
hp_label.pack(pady=10)

power_label = tk.Label(
    window, font=("Arial", 14),
    bg="#202938", fg="white"
)
power_label.pack(pady=10)

damage_button = tk.Button(
    window,
    text="Зақым келтіру (-20 HP)",
    font=("Arial", 12, "bold"),
    bg="#dc3545",
    fg="white",
    command=take_damage
)
damage_button.pack(pady=20)

status_label = tk.Label(
    window, font=("Arial", 12),
    bg="#202938"
)
status_label.pack(pady=10)

update_info()
window.mainloop()