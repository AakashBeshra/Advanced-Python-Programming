import math
def is_prime(n: int) -> bool:
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    limit = int(math.sqrt(n))
    i = 5
    while i <= limit:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True
def generate_3d_primes(max_coordinate: int):
    primes = []
    for x in range(-max_coordinate, max_coordinate + 1):
        for y in range(-max_coordinate, max_coordinate + 1):
            for z in range(-max_coordinate, max_coordinate + 1):
                value = x * x + y * y + z * z
                if is_prime(value):
                    primes.append((x, y, z, value))
    return primes
def main():
    try:
        max_coord = int(input("Enter the maximum coordinate range for 3D prime points (e.g. 5): "))
    except ValueError:
        print("Please enter a valid integer.")
        return
    points = generate_3d_primes(max_coord)
    print(f"Found {len(points)} 3D prime points for coordinates in [-{max_coord}, {max_coord}]^3.")
    for x, y, z, value in points[:50]:
        print(f"({x}, {y}, {z}) -> {value}")

    if len(points) > 50:
        print("...")
if __name__ == "__main__":
    main()