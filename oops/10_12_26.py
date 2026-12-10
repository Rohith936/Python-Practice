'''
class Score:
    def __init__(self,pct):
        self.pct=pct
    @property
    def pct(self):
        return self._pct
    @pct.setter
    def pct(self,v):
        if not 0<=v<=100:
            raise ValueError('0-100 only')
        self._pct=v
s=Score(80)
print(s.pct)

class Circle:
    def __init__(self,r):
        self.radius=r
    @property
    def radius(self):
        return self._r
    @radius.setter
    def radius(self,v):
        if v<=0:
            raise ValueError('radius must be positive')
        self._r=v
    def area(self):
        return round(3.14159*self._r**2,2)
c=Circle(5)
print(c.area())
'''
