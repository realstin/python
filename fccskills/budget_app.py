class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description=''):
        self.ledger.append({'amount': amount, 'description': description})

    def withdraw(self, amount, description=''):
        if not self.check_funds(amount):
            return False
        self.ledger.append({'amount': -amount, 'description': description})
        return True

    def get_balance(self):
        return sum(item['amount'] for item in self.ledger)

    def check_funds(self, amount):
        return amount <= self.get_balance()
    def transfer(self, amount, category):
        if not self.check_funds(amount):
            return False
        self.withdraw(amount, f'Transfer to {category.name}')
        category.deposit(amount, f'Transfer from {self.name}')
        return True
    def __str__(self):
        title = self.name.center(30, '*')
        lines = []
        for item in self.ledger:
            desc = item['description'][:23]
            amount = f"{item['amount']:.2f}"
            lines.append(f"{desc:<23}{amount:>7}")
        total = f"Total: {self.get_balance()}"
        return '\n'.join([title] + lines + [total])
def create_spend_chart(categories):
    spent = []
    for cat in categories:
        total = sum(-item['amount'] for item in cat.ledger if item['amount'] < 0)
        spent.append(total)

    total_spent = sum(spent)
    percents = [int(s / total_spent * 100) // 10 * 10 for s in spent]

    lines = ['Percentage spent by category']
    for level in range(100, -1, -10):
        row = f"{level:>3}|"
        for p in percents:
            row += ' o ' if p >= level else '   '
        row += ' '
        lines.append(row)

    lines.append('    ' + '-' * (len(categories) * 3 + 1))

    longest = max(len(cat.name) for cat in categories)
    for i in range(longest):
        row = '    '
        for cat in categories:
            row += ' ' + (cat.name[i] if i < len(cat.name) else ' ') + ' '
        row += ' '
        lines.append(row)

    return '\n'.join(lines)
    