def calc_area(length, breadth, shape):
    shape = shape.lower()

    if shape == "rectangle":
        area = length * breadth
    elif shape == "triangle":
        area = 0.5 * length * breadth
    else:
        area = "Invalid shape"

    return area


length = float(input("Enter length: "))
breadth = float(input("Enter breadth: "))
shape = input("Enter shape (rectangle/triangle): ")

result = calc_area(length, breadth, shape)
print("Area:", result)