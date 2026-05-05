"""
Ishita is a curious girl and one day she decided to check whether teh number is round or not.
So she wants to write an algorithm to determine if a number N is round or not.
A round number is a number defined by the following process:
-First starting with an positive integer, replace the number by the sum of the squares of the squares of its digits.
-Repeat the process until the number equals 1 (where it will state), or it loops endlessly in a cycle which does not include 1.
-Those numbers for which this process ends in 1 are round numbers.
Return true if N is rounded number false if not.
"""
def is_round_number(N):
    def get_next(n):
        total_sum = 0
        while n > 0:
            digit = n % 10
            total_sum += digit ** 4
            n //= 10
        return total_sum
    slow = N
    fast = get_next(N)
    while fast != 1 and slow != fast:
        slow = get_next(slow)
        fast = get_next(get_next(fast))
    return fast == 1
def main():
    N = int(input("Enter a positive integer: "))
    if is_round_number(N):
        print(f"{N} is a round number.")
    else:
        print(f"{N} is not a round number.")
if __name__ == "__main__":
    main()