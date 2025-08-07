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

choice = int(input("Option (1-5):"))

if choice == 1:
    shape_name = "triangle"
    base   = float(input("\nEnter the base: "))
    height = float(input("Enter the height: "))
    area = area_triangle(base, height)

elif choice == 2:
    shape_name = "rectangle"
    length = float(input("\nEnter the length: "))
    width  = float(input("Enter the width: "))
    area = area_rectangle(length, width)

elif choice == 3:
    shape_name = "square"
    side = float(input("\nEnter the side length: "))
    area = area_square(side)

elif choice == 4:
    shape_name = "circle"
    radius = float(input("\nEnter the radius: "))
    area = area_circle(radius)

elif choice == 5:
    print("\nGoodbye!")
    exit()

else:
    print("\nInvalid option. Please run the program again.")
    exit()


# ----   FINAL OUTPUT -----



print("\n" + "-" * 30)
print("The area of your", shape_name, "is:", area, "square units")
print("-" * 30 + "\n")

print("Thank you for using the calculator!")
