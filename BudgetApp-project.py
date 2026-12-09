
class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description=""):
        self.ledger.append({
            "amount": amount,
            "description": description
        })

    def withdraw(self, amount, description=""):
        if not self.check_funds(amount):
            return False
        self.ledger.append({
            "amount": -amount,
            "description": description
        })
        return True

    def get_balance(self):
        return sum(item["amount"] for item in self.ledger)

    def transfer(self, amount, category):
        if not self.check_funds(amount):
            return False
        self.withdraw(amount, "Transfer to " + category.name)
        category.deposit(amount, "Transfer from " + self.name)
        return True

    def check_funds(self, amount):
        return amount <= self.get_balance()

    def __str__(self):
        output = self.name.center(30, "*") + "\n"

        for item in self.ledger:
            description = item["description"][:23]
            amount = f"{item['amount']:.2f}"
            output += f"{description:<23}{amount:>7}\n"

        output += "Total: " + f"{self.get_balance():.2f}"
        return output


def create_spend_chart(categories):
    chart = "Percentage spent by category\n"

    total = sum(
        -item["amount"]
        for category in categories
        for item in category.ledger
        if item["amount"] < 0
    )

    percentages = []

    for category in categories:
        spent = sum(
            -item["amount"]
            for item in category.ledger
            if item["amount"] < 0
        )

        percentage = int(spent / total * 100) if total else 0
        percentages.append((percentage // 10) * 10)

    for level in range(100, -1, -10):
        chart += f"{level:>3}| "
        for percentage in percentages:
            chart += "o  " if percentage >= level else "   "
        chart += "\n"

    chart += "    " + "-" * (len(categories) * 3 + 1)

    names = [category.name for category in categories]
    max_length = max(len(name) for name in names)

    for i in range(max_length):
        chart += "\n     "
        for name in names:
            chart += (name[i] if i < len(name) else " ") + "  "

    return chart
