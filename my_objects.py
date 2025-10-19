class MyCalculator:
    @staticmethod
    def add(a, b):
        return a + b
    
    @staticmethod
    def multiply(a, b):
        return a * b
    
    @staticmethod
    def is_even(a):
        return a % 2 == 0
    
if __name__ == "__main__":
    print(MyCalculator.is_even(37))
    print(MyCalculator.add(3, 7))
    print(MyCalculator.multiply(3, 7))


class Dog:
    def __init__(self, name):
        self.name = name
        self.trained = False

    def bark(self):
        print("Woof")

    def intro(self):
        print(f"I am {self.name}.")

    def train(self):
        self.trained = True

    def give_paw(self):
        if self.trained:
            print("Here is my paw.")
        else:
            print("Grrrrrrrr...")

dog1 = Dog("Ben")
dog2 = Dog("Scoobydoo")

# dog1.bark()
# dog1.give_paw()
# dog1.intro()

# dog1.train()

# dog1.give_paw()

# dog2.intro()
# dog2.give_paw()

# print(Dog)
# print(MyCalculator)

my_list = []
for item in range(0, 10):
    my_list.append(item)

print(my_list)

my_list_comp = [num for num in range(0, 10) if num % 2 == 0]
print(my_list_comp)

my_num = 12
result = "even" if my_num % 2 == 0 else "odd"
print(result)
