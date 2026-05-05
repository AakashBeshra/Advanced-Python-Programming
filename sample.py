# Write a python code to check valid palindrome
def is_palindrome(s: str) -> bool:
    cleaned = ''.join(c.lower() for c in s if c.isalnum())
    return cleaned == cleaned[::-1]
def main():
    test_string = input("Enter a string to check if it's a palindrome: ")
    if is_palindrome(test_string):
        print(f'"{test_string}" is a valid palindrome.')
    else:
        print(f'"{test_string}" is not a valid palindrome.')

if __name__ == "__main__":
    main()