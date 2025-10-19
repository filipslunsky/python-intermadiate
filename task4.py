class Cat:
    def __init__(self, name):
        self.name = name
        self.hungry = True
    
    def cuddle(self):
        if self.hungry:
            print("Scratch!!!")
        else:
            print("Purrrrrr...")
    
    def feed(self):
        self.hungry = False

cat1 = Cat("Hello")
cat2 = Cat("Kitty")

cat1.cuddle()
cat1.feed()
cat1.cuddle()
cat2.cuddle()

print(type(cat1) == Cat)