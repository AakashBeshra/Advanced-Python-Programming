def print_m_pattern(size):
    for row in range(size):
        for col in range(size):
            if col == 0 or col == size - 1 or (row == col and row <= size // 2) or (row + col == size - 1 and row <= size // 2):
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()
print_m_pattern(size=21)