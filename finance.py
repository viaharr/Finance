from storage import save_data
from datetime import datetime


class FinanceManager:

    def __init__(self, data):
        self.data = data

    def add(self, type_, category, amount):

        self.data.append({
            "type": type_,
            "category": category,
            "amount": amount,
            "date": datetime.now().strftime("%d.%m.%Y %H:%M")
        })

        save_data(self.data)

    def delete(self, index):

        del self.data[index]
        save_data(self.data)

    def clear(self):

        self.data.clear()
        save_data(self.data)

    def balance(self):

        income = sum(x["amount"] for x in self.data if x["type"] == "Доход")
        expense = sum(x["amount"] for x in self.data if x["type"] == "Расход")

        return income, expense, income - expense

    def search(self, text):

        return [
            x for x in self.data
            if text.lower() in x["category"].lower()
        ]
