# def feed_duck(duck):
#     duck.eat()

class Duck:
    def quack(self):
        print("Quack!")
    def eat(self):
        print("eat")

# feed_duck(Duck())

class Duck:
    def swim(self):
        print("Duck swimming")

class Fish:
    def swim(self):
        print("Fish swimming")

# Add one more class here
class Crocodile:
    def swim(self):
        print("Crocodile swimming")

animals = [Duck(), Fish(), Crocodile()]

for a in animals:
    a.swim()

