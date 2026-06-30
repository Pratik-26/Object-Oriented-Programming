# ---------------------------------------
# Activity 2 : Vehicle Class
# ---------------------------------------

# Create Vehicle class
class Vehicle:

    # Constructor
    def __init__(self, max_speed, mileage):

        self.max_speed = max_speed
        self.mileage = mileage


# Create object
modelX = Vehicle(240, 18)

# Display values
print("Model Max Speed:", modelX.max_speed)
print("Model Mileage:", modelX.mileage)