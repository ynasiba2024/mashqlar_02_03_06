class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, value):
        self.__balance = value

b1 = BankAccount("Ali", 1000)
print(b1.balance)
b1.balance = 1500
print(b1.balance)
