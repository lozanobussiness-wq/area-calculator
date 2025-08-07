import math

# ---- Functions that calculate each area ----

def area_square(side):
    return side*side

def area_rectangle(length, width):
    return length*width

def area_triangle(height, base):
    return (height*base)/2

def area_circle(radius):
    return math.pi * radius * radius

# ----  MAIN PROGRAM -----


# ----  INITIAL INPUT -----

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print("    SIMPLE AREA CALCULATOR    ")
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~\n")

print("Please choose a shape:")
print(" 1) Triangle")
print(" 2) Rectangle")
print(" 3) Square")
print(" 4) Circle")
print(" 5) Quit\n")



# ----  LOGIC -----





# ----  OUTPUT -----
shape_name = 0
area = 0


print("\n" + "-" * 30)
print("The area of your", shape_name, "is:", area, "square units")
print("-" * 30 + "\n")

print("Thank you for using the calculator!")
