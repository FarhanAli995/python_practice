# class cal:
#     def __init__(self):
#         self.num1 = float(input("Enter first number: "))
#         self.num2 = float(input("Enter second number: "))

        
#     def menu(self):
#         print("1. Add")
#         print("2. Subtract")
#         print("3. Multiply")
#         print("4. Divide")
#         print("5. Exit")
        
#         choice = int(input("Enter your choice: "))
        
#         if choice == 1:
#             return self.add()
#         elif choice == 2:
#             return self.sub()
#         elif choice == 3:
#             return self.mul()
#         elif choice == 4:
#             return self.div()
#         elif choice == 5:
#             return "Exiting..."
#         else:
#             return "Invalid choice"
        
#     def add(self):
#         return self.num1 + self.num2
    
#     def sub(self):
#         return self.num1 - self.num2
    
#     def mul(self):
#         return self.num1 * self.num2
    
#     def div(self):
#         if self.num2 == 0:
#             return "Division by zero is not allowed"
#         return self.num1 / self.num2
# calculator = cal() 
# calculator.menu()

from abc import ABC,abstractmethod
class car(ABC):
    def show(self):
        print("every a car has four wheels!")
    @abstractmethod
    
    def speed(self):
        pass

class maruti(car):
    def speed(self):
        print("maruti car speed is 100km/hr")

class bmw(car):
    def speed(self):
        print("bmw car speed is 200km/hr")

obj = maruti()
obj.show()
obj.speed()

ff = bmw()
ff.speed()