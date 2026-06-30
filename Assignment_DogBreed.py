# ---------------------------------------
# Assignment : Dog Breed
# ---------------------------------------

class Dog:

    # Class Variable
    animal = "Dog"

    # Constructor
    def __init__(self, breed, colour):

        self.breed = breed
        self.colour = colour


# Create Objects
dog1 = Dog("Golden Retriever", "Golden")
dog2 = Dog("German Shepherd", "Black & Brown")

# Display Details
print("Dog 1")
print("Animal :", dog1.animal)
print("Breed  :", dog1.breed)
print("Colour :", dog1.colour)

print()

print("Dog 2")
print("Animal :", dog2.animal)
print("Breed  :", dog2.breed)
print("Colour :", dog2.colour)