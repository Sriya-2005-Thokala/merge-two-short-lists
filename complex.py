class complex:
     def __init__(self,real,imag):
        self.real=real
        self.imag=imag
     def display(self):
          print(self.real,"i+",self.imag,"j")
     def __mod__(self,num2):
        newReal=self.real%num2.real
        newImag=self.imag%num2.imag
        return complex(newReal,newImag)
num1=complex(6,3)
num1.display()

num2=complex(2,4)
num2.display()
num3=num1%num2
num3.display()