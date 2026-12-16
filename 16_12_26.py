#16/12/26 -> dict
'''
d={'name':'Asha','score':92}
print(d['name'])
print(d['score'])
print(d.get('age'))
print(d.get('age'),0)
'''

class main:
    a=19
    name='Rohith'
    @classmethod
    def classed(cls):
        return f'{cls.name} is {cls.a}'
    @staticmethod
    def staticed(nam,age):
        return f'{nam} is {age}'
    
obj=main()
print(obj.classed())
print(obj.staticed('Rohith',19))

