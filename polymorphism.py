#polymorphism= a child class can redefine a  parent class method to change it's behaviour 

class Vehical:
    def Display(self):
        print(" class vehical method")

class Bus(Vehical):
    def Display(self):
        super().Display()
        print("Bus is road transport mode vehical")

b=Bus()
b.Display()

#Encapsulation= wrapping of data and code together into a single unit
#private = (__)
#protected = (_)
#public = 

class Parent:  
    def __init__(self):
        self.__a=10 # private
        self._b =15

    def Details(self):
        print("value of parent class ",self.__a)
        print("value of parent class ",self._b)


class child(Parent):
    def __init__(self):
        super().__init__()
    def Show(self):
        print("value of parent class ",self._b)
        

obj= child()
obj.Details()
obj.Show()
print(obj._b)


# data abstraction 
# abstract method = without implementing (@)

from abc import ABC,abstractmethod
class Vehical(ABC):
    def __init__(self):
        self.model_name ="creta"
        self.year=2000
        
    @abstractmethod 
    def Details(self):
        pass


class car(Vehical):
    def __init__(self):
        super().__init__()
    
    def Details(self):
        print("model name is ",self.model_name)
        print("model year is ",self.year)

c= car()
c.Details()