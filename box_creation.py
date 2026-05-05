m = int(input("Enter the length of side of the square: "))
for i in range(m):
    for j in range(m):
        if i == 0 or i == m - 1 or j == 0 or j == m - 1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()