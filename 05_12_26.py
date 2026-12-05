#__int__ -> is a cunstructor it runs automatically when you create an object, and uses self to store the starting attributes 
class BankAcoount:
    def __init__(self, owner, balance=0):
        self.owner=owner
        self.balance=balance
        print('HELLO')
acc=BankAcoount('Ravi')
print(acc.owner,acc.balance)
