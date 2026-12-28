
import tkinter as tk
from models import Hero

player1 = Hero("Көк батыр", 100, 20)
player2 = Hero("Қызыл батыр", 100, 20)

root = tk.Tk()
root.title("HERO BATTLE")
root.configure(bg="#20243a")
root.state("zoomed")
root.resizable(True, True)
turn = 1
busy = False

title = tk.Label(
    root, text="HERO BATTLE",
    font=("Arial", 25, "bold"),
    fg="white", bg="#20243a"
)
title.pack(pady=12)

canvas = tk.Canvas(
    root, width=700, height=220,
    bg="#292f49", highlightthickness=0
)
canvas.pack(pady=8)

# Көк кейіпкер
canvas.create_oval(100, 35, 155, 90,
                   fill="#55aaff", outline="", tags="blue")
canvas.create_rectangle(108, 90, 147, 155,
                        fill="#55aaff", outline="", tags="blue")
canvas.create_line(115, 105, 80, 140,
                   fill="white", width=8, tags="blue")
canvas.create_line(140, 105, 175, 140,
                   fill="white", width=8, tags="blue")
canvas.create_line(118, 155, 105, 195,
                   fill="white", width=8, tags="blue")
canvas.create_line(138, 155, 155, 195,
                   fill="white", width=8, tags="blue")
canvas.create_text(127, 20, text="КӨК",
                   fill="white", font=("Arial", 11, "bold"),
                   tags="blue")

# Қызыл кейіпкер
canvas.create_oval(545, 35, 600, 90,
                   fill="#ff5c70", outline="", tags="red")
canvas.create_rectangle(553, 90, 592, 155,
                        fill="#ff5c70", outline="", tags="red")
canvas.create_line(560, 105, 525, 140,
                   fill="white", width=8, tags="red")
canvas.create_line(585, 105, 620, 140,
                   fill="white", width=8, tags="red")
canvas.create_line(563, 155, 550, 195,
                   fill="white", width=8, tags="red")
canvas.create_line(583, 155, 600, 195,
                   fill="white", width=8, tags="red")
canvas.create_text(572, 20, text="ҚЫЗЫЛ",
                   fill="white", font=("Arial", 11, "bold"),
                   tags="red")

info = tk.Label(
    root, text="", font=("Arial", 15, "bold"),
    fg="white", bg="#20243a"
)
info.pack(pady=8)

status = tk.Label(
    root, text="Көк батырдың кезегі!",
    font=("Arial", 13, "bold"),
    fg="#ffd166", bg="#20243a"
)
status.pack(pady=5)

def update_info():
    info.config(
        text=f"🔵 Көк: {player1._hp} HP       "
             f"🔴 Қызыл: {player2._hp} HP"
    )

def animate_attack(tag, direction, damage):
    global busy

    steps = 6
    distance = 12

    def move_forward(step):
        if step < steps:
            canvas.move(tag, direction * distance, 0)
            root.after(30, lambda: move_forward(step + 1))
        else:
            if turn == 1:
                player2.take_damage(damage)
            else:
                player1.take_damage(damage)

            update_info()
            status.config(text="СОҚҚЫ!")

            root.after(150, move_back)

    def move_back():
        def step_back(step):
            if step < steps:
                canvas.move(tag, -direction * distance, 0)
                root.after(30, lambda: step_back(step + 1))
            else:
                finish_turn()

        step_back(0)

    def finish_turn():
        global turn, busy

        if player1._hp <= 0:
            status.config(text="ҚЫЗЫЛ БАТЫР ЖЕҢДІ!")
            busy = False
            return

        if player2._hp <= 0:
            status.config(text=" КӨК БАТЫР ЖЕҢДІ!")
            busy = False
            return

        turn = 2 if turn == 1 else 1

        if turn == 1:
            status.config(text="Көк батырдың кезегі!")
        else:
            status.config(text="Қызыл батырдың кезегі!")

        busy = False

    move_forward(0)

def attack(damage):
    global busy

    if busy or player1._hp <= 0 or player2._hp <= 0:
        return

    busy = True

    if turn == 1:
        status.config(text="Көк батыр шабуыл жасап жатыр...")
        animate_attack("blue", 1, damage)
    else:
        status.config(text="Қызыл батыр шабуыл жасап жатыр...")
        animate_attack("red", -1, damage)

def restart():
    global player1, player2, turn, busy

    player1 = Hero("Көк батыр", 100, 20)
    player2 = Hero("Қызыл батыр", 100, 20)

    turn = 1
    busy = False

    canvas.move("blue", 0, 0)
    canvas.move("red", 0, 0)

    update_info()
    status.config(text="Көк батырдың кезегі!")

buttons_title = tk.Label(
    root, text="ШАБУЫЛ ТҮРІН ТАҢДА:",
    font=("Arial", 12, "bold"),
    fg="white", bg="#20243a"
)
buttons_title.pack(pady=8)

buttons = tk.Frame(root, bg="#20243a")
buttons.pack()

tk.Button(
    buttons, text="Жеңіл соққы (-10)",
    command=lambda: attack(10),
    font=("Arial", 12, "bold"),
    bg="#55aaff", fg="white",
    width=19, height=2
).pack(side="left", padx=8)

tk.Button(
    buttons, text="Күшті соққы (-25)",
    command=lambda: attack(25),
    font=("Arial", 12, "bold"),
    bg="#55aaff", fg="white",
    width=19, height=2
).pack(side="left", padx=8)

tk.Button(
    root, text="ҚАЙТА БАСТАУ",
    command=restart,
    font=("Arial", 12, "bold"),
    bg="#ffd166", fg="#20243a",
    width=20, height=2
).pack(pady=15)

update_info()
root.mainloop()
