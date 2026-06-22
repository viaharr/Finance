import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

from storage import load_data
from finance import FinanceManager


def start():

    data = load_data()
    manager = FinanceManager(data)

    root = tk.Tk()

    root.title("💰 Учет личных финансов")
    root.geometry("720x650")
    root.configure(bg="#f3f4f6")

    font = ("Segoe UI", 11)

    tk.Label(
        root,
        text="Учет личных финансов",
        font=("Segoe UI", 18, "bold"),
        bg="#f3f4f6"
    ).pack(pady=15)

    frame = tk.Frame(root, bg="#f3f4f6")
    frame.pack()

    tk.Label(frame, text="Сумма", bg="#f3f4f6").grid(row=0, column=0)

    amount = tk.Entry(frame, width=20)
    amount.grid(row=0, column=1)

    tk.Label(frame, text="Категория", bg="#f3f4f6").grid(row=1, column=0)

    combo = ttk.Combobox(frame)

    combo["values"] = (
        "Зарплата",
        "Еда",
        "Транспорт",
        "Покупки",
        "Развлечения",
        "Другое"
    )

    combo.current(0)

    combo.grid(row=1, column=1)

    stats = tk.Label(root,
                     text="",
                     font=("Segoe UI", 12, "bold"),
                     bg="#f3f4f6")

    stats.pack(pady=10)

    tree = ttk.Treeview(
        root,
        columns=("Тип", "Категория", "Сумма", "Дата"),
        show="headings",
        height=15
    )

    tree.heading("Тип", text="Тип")
    tree.heading("Категория", text="Категория")
    tree.heading("Сумма", text="Сумма")
    tree.heading("Дата", text="Дата")

    tree.column("Тип", width=80)
    tree.column("Категория", width=150)
    tree.column("Сумма", width=80)
    tree.column("Дата", width=180)

    tree.pack()

    def refresh(items=None):

        tree.delete(*tree.get_children())

        if items is None:
            items = data

        for x in items:

            tree.insert(
                "",
                tk.END,
                values=(
                    x["type"],
                    x["category"],
                    x["amount"],
                    x["date"]
                )
            )

        inc, exp, bal = manager.balance()

        stats["text"] = (
            f"Доходы: {inc} ₽   "
            f"Расходы: {exp} ₽   "
            f"Баланс: {bal} ₽"
        )

    def add_income():

        try:

            manager.add(
                "Доход",
                combo.get(),
                int(amount.get())
            )

            refresh()

        except:

            messagebox.showerror(
                "Ошибка",
                "Введите сумму"
            )

    def add_expense():

        try:

            manager.add(
                "Расход",
                combo.get(),
                int(amount.get())
            )

            refresh()

        except:

            messagebox.showerror(
                "Ошибка",
                "Введите сумму"
            )

    def delete():

        try:

            index = tree.index(tree.selection()[0])

            manager.delete(index)

            refresh()

        except:
            pass

    def clear():

        manager.clear()
        refresh()

    tk.Button(
        root,
        text="➕ Доход",
        bg="#7bed9f",
        command=add_income,
        width=15
    ).pack(pady=4)

    tk.Button(
        root,
        text="➖ Расход",
        bg="#ff6b81",
        command=add_expense,
        width=15
    ).pack(pady=4)

    tk.Button(
        root,
        text="Удалить запись",
        command=delete
    ).pack()

    tk.Button(
        root,
        text="Очистить историю",
        command=clear
    ).pack(pady=5)

    search = tk.Entry(root)

    search.pack(pady=10)

    def find(event):

        text = search.get()

        if text == "":
            refresh()

        else:
            refresh(manager.search(text))

    search.bind("<KeyRelease>", find)

    refresh()

    root.mainloop()
