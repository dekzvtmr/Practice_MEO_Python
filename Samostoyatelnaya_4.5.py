import tkinter as tk
import random

# Список интересных фактов
facts = [
    "Бананы радиоактивны и излучают небольшое количество гамма-излучения.",
    "Человек может обойтись без пищи до 2 месяцев, а без воды — всего несколько дней.",
    "Голубые киты ежедневно потребляют около 4 тонн пищи.",
    "Пчёлы могут распознавать лица людей.",
    "Существует 6 000 видов бананов, а не только один."
]

# Переменная со ссылкой на GitHub-репозиторий
git_hub = "https://github.com/dekzvtmr/Practice_MEO_Python"

def show_random_fact():
    # Выбирает случайный факт из списка и отображает его в метке
    fact = random.choice(facts)
    label_fact.config(text=fact)

# Создание главного окна
root = tk.Tk()
root.title("Случайные факты")
root.geometry("500x200")
root.resizable(False, False)

# Метка для отображения факта
label_fact = tk.Label(
    root,
    text="Нажмите кнопку, чтобы увидеть факт",
    wraplength=480,
    font=("Arial", 12),
    justify="center"
)
label_fact.pack(pady=30)

# Кнопка для показа факта
button_show = tk.Button(
    root,
    text="Показать факт",
    command=show_random_fact,
    font=("Arial", 11),
    bg="#4CAF50",
    fg="white",
    padx=20,
    pady=5
)
button_show.pack()

# Запуск главного цикла обработки событий
root.mainloop()