
class BankAccount:

    def __init__(self, name, balance=0):
        self.set_name(name)
        self.balance = self.check_amount(balance)

    def check_amount(self, balance):
        if isinstance(balance, (int, float)):
            if balance >= 0:
                return balance
            else:
                raise ValueError
        else:
            raise TypeError

    def get_name(self):
        return self.name

    def set_name(self, new_name):
        if isinstance(new_name, str):
            if new_name != '':
                self.name = new_name
            else:
                raise ValueError
        else:
            raise TypeError
    
    def get_balance(self):
        return self.balance

    def withdraw(self, amount):
        val = self.check_amount(amount)
        if val > self.get_balance():
            raise ValueError
        self.balance -= val

    def deposit(self, amount):
        val = self.check_amount(amount)
        self.balance += val

    def __str__(self):
        st = f'Name: {self.name}\nBalance: ${self.get_balance():.2f}'
        return st


if __name__ == "__main__":
    jimothy = BankAccount('Jimothy', 100)
    perry = BankAccount('Perry')
    ferb = BankAccount('Ferb', 11)
    jimothy.set_name('Timothy')
    print(jimothy.get_name())
    accounts = [jimothy, perry, ferb]
    for i in accounts:
        print(i)
        print()