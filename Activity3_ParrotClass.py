# ---------------------------------------
# Activity 3 : Parrot Class
# ---------------------------------------

class Parrot:

    # Class Variable
    species = "Bird"

    # Constructor
    def __init__(self, name, age):

        self.name = name
        self.age = age


# Create Objects
blu = Parrot("Blu", 10)
woo = Parrot("Woo", 15)

# Access Class Variable
print("Blu is a", blu.species)
print("Woo is also a", woo.species)

print()

# Access Instance Variables
print(blu.name, "is", blu.age, "years old")
print(woo.name, "is", woo.age, "years old")