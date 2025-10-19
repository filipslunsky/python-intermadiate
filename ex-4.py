class Dog:
    def __init__(self, name):
        self.name = name
        self.trained = False
    
    def bark(self):
        print(f"Woof, I am {self.name}")
    
    def train(self):
        self.trained = True
    
    def give_paw(self):
        if self.trained:
            print("Here is my paw.")
        else:
            print("Grrrrr...")
    
dog1 = Dog("Scooby")

print(dog1)
dog1.bark()
dog1.give_paw()
dog1.train()
dog1.give_paw()