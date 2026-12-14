"""Лабораторная работа № 3. Игра «Угадай число»."""

import tkinter as tk
from random import randint
from tkinter import messagebox


def new_game():
    global secret, attempts
    secret = randint(1, 100)
    attempts = 0
    entry.delete(0, tk.END)
    entry.focus_set()
    hint.config(text="Введите число от 1 до 100.")


def check_guess(event=None):
    global attempts
    # Выделяем ответ, чтобы следующая цифра заменила его
    entry.focus_set()
    entry.select_range(0, tk.END)

    try:
        guess = int(entry.get())
    except ValueError:
        hint.config(text="Введите целое число.")
        return

    if guess < 1 or guess > 100:
        hint.config(text="Число должно быть от 1 до 100.")
        return

    # Считаем только попытки с корректным числом
    attempts += 1
    if guess < secret:
        hint.config(text=f"Загаданное число больше {guess}.")
    elif guess > secret:
        hint.config(text=f"Загаданное число меньше {guess}.")
    else:
        messagebox.showinfo("Победа", f"Вы угадали число {secret}!\nПопыток: {attempts}")
        new_game()


window = tk.Tk()
window.title("Угадай число")
window.geometry("420x280")
window.minsize(340, 230)

menu = tk.Menu(window)
game = tk.Menu(menu, tearoff=False)
game.add_command(label="Новая игра", command=new_game)
game.add_command(label="Выход", command=window.destroy)
menu.add_cascade(label="Игра", menu=game)
window.config(menu=menu)

# При изменении размера окна элементы остаются по центру
panel = tk.Frame(window)
panel.pack(expand=True)
tk.Label(panel, text="Угадай число", font=("Segoe UI", 18, "bold")).pack()
hint = tk.Label(panel, font=("Segoe UI", 11))
hint.pack(pady=10)
entry = tk.Entry(panel, width=8, justify="center", font=("Segoe UI", 16))
entry.pack()
entry.bind("<Return>", check_guess)
tk.Button(panel, text="Проверить", width=16, command=check_guess).pack(pady=12)

new_game()
window.mainloop()
