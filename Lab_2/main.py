
import tkinter as tk
from tkinter import ttk, messagebox


# Алгоритм Кнута — Морриса — Пратта

def prefix_function(s):
    pi = [0] * len(s)

    for i in range(1, len(s)):
        j = pi[i - 1]

        while j > 0 and s[i] != s[j]:
            j = pi[j - 1]

        if s[i] == s[j]:
            j += 1

        pi[i] = j

    return pi


def find_substrings(S, T):
    if not T:
        return []

    pi = prefix_function(T)
    result = []
    j = 0

    for i in range(len(S)):
        while j > 0 and S[i] != T[j]:
            j = pi[j - 1]

        if S[i] == T[j]:
            j += 1

        if j == len(T):
            result.append(i - len(T) + 1)
            j = pi[j - 1]

    return result


# Функция обработки нажатия кнопки

def search():
    S = entry_s.get()
    T = entry_t.get()

    if not S or not T:
        messagebox.showwarning(
            "Предупреждение",
            "Введите обе строки!"
        )
        return

    if not S.islower() or not T.islower():
        messagebox.showwarning(
            "Предупреждение",
            "Используйте только маленькие латинские буквы!"
        )
        return

    if not S.isalpha() or not T.isalpha():
        messagebox.showwarning(
            "Предупреждение",
            "Допускаются только латинские буквы!"
        )
        return

    result = find_substrings(S, T)

    if result:
        result_label.config(
            text="Индексы: " + ", ".join(map(str, result)),
            fg="#16A34A"
        )

        count_label.config(
            text=f"Найдено вхождений: {len(result)}"
        )
    else:
        result_label.config(
            text="Совпадений не найдено",
            fg="#DC2626"
        )

        count_label.config(text="Найдено вхождений: 0")


# Создание окна

root = tk.Tk()
root.title("Поиск подстроки — алгоритм КМП")
root.geometry("550x420")
root.resizable(False, False)
root.configure(bg="#F1F5F9")


# Заголовок

title = tk.Label(
    root,
    text="ПОИСК ПОДСТРОКИ",
    font=("Arial", 20, "bold"),
    bg="#F1F5F9",
    fg="#1E293B"
)
title.pack(pady=20)


subtitle = tk.Label(
    root,
    text="Алгоритм Кнута — Морриса — Пратта",
    font=("Arial", 11),
    bg="#F1F5F9",
    fg="#64748B"
)
subtitle.pack(pady=5)


# Поле исходной строки

label_s = tk.Label(
    root,
    text="Введите исходную строку S:",
    font=("Arial", 11, "bold"),
    bg="#F1F5F9"
)
label_s.pack(pady=(20, 5))

entry_s = tk.Entry(
    root,
    font=("Arial", 13),
    width=40,
    justify="center"
)
entry_s.pack(ipady=6)


# Поле искомой подстроки

label_t = tk.Label(
    root,
    text="Введите искомую подстроку T:",
    font=("Arial", 11, "bold"),
    bg="#F1F5F9"
)
label_t.pack(pady=(15, 5))

entry_t = tk.Entry(
    root,
    font=("Arial", 13),
    width=40,
    justify="center"
)
entry_t.pack(ipady=6)


# Кнопка поиска

search_button = tk.Button(
    root,
    text="НАЙТИ ВХОЖДЕНИЯ",
    font=("Arial", 12, "bold"),
    bg="#2563EB",
    fg="white",
    activebackground="#1D4ED8",
    activeforeground="white",
    relief="flat",
    cursor="hand2",
    command=search
)
search_button.pack(pady=25, ipadx=20, ipady=8)


# Поле результата

result_label = tk.Label(
    root,
    text="Результат появится здесь",
    font=("Arial", 13, "bold"),
    bg="#F1F5F9",
    fg="#334155",
    wraplength=500
)
result_label.pack(pady=5)


count_label = tk.Label(
    root,
    text="Найдено вхождений: 0",
    font=("Arial", 11),
    bg="#F1F5F9",
    fg="#64748B"
)
count_label.pack(pady=5)


# Пример для проверки

def insert_example():
    entry_s.delete(0, tk.END)
    entry_t.delete(0, tk.END)

    entry_s.insert(0, "ababbababa")
    entry_t.insert(0, "aba")

    search()


example_button = tk.Button(
    root,
    text="Загрузить пример",
    font=("Arial", 10),
    command=insert_example,
    cursor="hand2"
)
example_button.pack(pady=10)


# Запуск приложения

root.mainloop()
