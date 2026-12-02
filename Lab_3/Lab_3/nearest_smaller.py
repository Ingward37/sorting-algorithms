
import tkinter as tk
from tkinter import messagebox


def find_nearest_smaller(arr):
    n = len(arr)
    result = [-1] * n
    stack = []

    for i in range(n - 1, -1, -1):
        while stack and arr[stack[-1]] >= arr[i]:
            stack.pop()

        if stack:
            result[i] = stack[-1]

        stack.append(i)

    return result


def calculate():
    try:
        n = int(entry_n.get())
        arr = list(map(int, entry_array.get().split()))

        if n <= 0:
            messagebox.showerror("Ошибка", "Количество элементов должно быть положительным!")
            return

        if len(arr) != n:
            messagebox.showerror(
                "Ошибка",
                f"Ожидалось {n} чисел, а введено {len(arr)}!"
            )
            return

        result = find_nearest_smaller(arr)

        result_label.config(
            text="Результат:\n" + " ".join(map(str, result))
        )

    except ValueError:
        messagebox.showerror(
            "Ошибка",
            "Введите целое число N и целые числа массива!"
        )


def clear_fields():
    entry_n.delete(0, tk.END)
    entry_array.delete(0, tk.END)
    result_label.config(text="Результат появится здесь")


# Создание окна
root = tk.Tk()
root.title("Ближайший меньший")
root.geometry("600x420")
root.resizable(False, False)
root.configure(bg="#F0F2F5")

# Заголовок
title = tk.Label(
    root,
    text="Поиск ближайшего меньшего элемента",
    font=("Arial", 16, "bold"),
    bg="#F0F2F5",
    fg="#263238"
)
title.pack(pady=25)

# Количество элементов
label_n = tk.Label(
    root,
    text="Количество элементов N:",
    font=("Arial", 12),
    bg="#F0F2F5"
)
label_n.pack()

entry_n = tk.Entry(
    root,
    font=("Arial", 13),
    justify="center",
    width=35
)
entry_n.pack(pady=8)

# Массив
label_array = tk.Label(
    root,
    text="Введите элементы массива через пробел:",
    font=("Arial", 12),
    bg="#F0F2F5"
)
label_array.pack(pady=5)

entry_array = tk.Entry(
    root,
    font=("Arial", 13),
    justify="center",
    width=45
)
entry_array.pack(pady=8)

# Кнопка расчёта
calculate_button = tk.Button(
    root,
    text="Найти ближайшие меньшие",
    font=("Arial", 12, "bold"),
    bg="#3978C5",
    fg="white",
    width=28,
    command=calculate
)
calculate_button.pack(pady=12)

# Кнопка очистки
clear_button = tk.Button(
    root,
    text="Очистить",
    font=("Arial", 11),
    width=20,
    command=clear_fields
)
clear_button.pack(pady=5)

# Результат
result_label = tk.Label(
    root,
    text="Результат появится здесь",
    font=("Arial", 12, "bold"),
    bg="#F0F2F5",
    fg="#263238",
    wraplength=550
)
result_label.pack(pady=20)

root.mainloop()
