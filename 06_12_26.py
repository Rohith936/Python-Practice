from abc import ABC,abstractmethod
class Payment(ABC):
    @abstractmethod
    def pay(self):
        print('Total payment details...')
class CreditCard(Payment):
    cc_amount=1000
    def pay(self):
        print(f'Credit card payment:{self.cc_amount}')
class UPI(Payment):
    upi_amount=2000
    def pay(self):
        print(f'UPI payment:{self.upi_amount}')
class NetBanking(CreditCard,UPI):
    def pay(self):
        print(f'Net Banking paymnt:{self.cc_amount+self.upi_amount}')
a=CreditCard()
b=UPI()
c=NetBanking()
print(a.pay())
print(b.pay())
print(c.pay())

n=30
a=[]
b=[]
for i in range(1,n+1):
    if i<=1:
        b.append(i)
    elif i==2:
        a.append(i)
    elif i%2==0:
        b.append(i)
    else:
        for j in range(3,int(i**0.5)+1,2):
            if i%j==0:
                b.append(i)
                break
        else:
            a.append(i)
print(a)
print(b)
print(sum(a))
c=1
for i in b:
    c*=i
print(c)
