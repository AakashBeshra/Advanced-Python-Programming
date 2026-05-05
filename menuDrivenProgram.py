"""
1. Square
2. Rectangle
3. Circle
4. Triangle
5. exit
Enter your choice: 1
Enter the side of the square: 4
Area of the square: 16
1. Square
2. Rectangle
3. Circle
4. Triangle
5. exit
Enter your choice: 2
Enter the length of the rectangle: 5
Enter the breadth of the rectangle: 3
Area of the rectangle: 15
1. Square
2. Rectangle
3. Circle
4. Triangle
5. exit
Enter your choice: 3
Enter the radius of the circle: 2
Area of the circle: 12.566370614359172
1. Square
2. Rectangle
3. Circle
4. Triangle
5. exit
Enter your choice: 4
Enter the base of the triangle: 4
Enter the height of the triangle: 5
Area of the triangle: 10.0
1. Square
2. Rectangle
3. Circle
4. Triangle
5. exit
Enter your choice: 5
Exiting the program. Goodbye!


Rules: 
1. The Square function must not have any arguments and no return type
2. The Rectangle function must have arguments but no return type
3. The Circle function must have no arguments but a return type
4. The Triangle function must have arguments and a return type

And don't use any inbuilt functions except print and input and do not use any libraries. Implement the logic manually.
"""
def square():
    side = int(input("Enter the side of the square: "))
    area = side * side
    print(f"Area of the square: {area}")
def rectangle(length, breadth):
    area = length * breadth
    print(f"Area of the rectangle: {area}")
def circle():
    radius = int(input("Enter the radius of the circle: "))
    area = 3.141592653589793 * radius * radius
    return area
def triangle(base, height):
    area = 0.5 * base * height
    return area
def main():
    while True:
        print("1. Square")
        print("2. Rectangle")
        print("3. Circle")
        print("4. Triangle")
        print("5. exit")
        choice = int(input("Enter your choice: "))
        if choice == 1:
            square()
        elif choice == 2:
            length = int(input("Enter the length of the rectangle: "))
            breadth = int(input("Enter the breadth of the rectangle: "))
            rectangle(length, breadth)
        elif choice == 3:
            area = circle()
            print(f"Area of the circle: {area}")
        elif choice == 4:
            base = int(input("Enter the base of the triangle: "))
            height = int(input("Enter the height of the triangle: "))
            area = triangle(base, height)
            print(f"Area of the triangle: {area}")
        elif choice == 5:
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")
if __name__ == "__main__":
    main()