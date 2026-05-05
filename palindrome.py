# Write a code to check if a string is a palindrome or not by returning Boolean value in just three lines of code
def is_palindrome(s: str) -> bool:
    cleaned = ''.join(c.lower() for c in s if c.isalnum())
    return cleaned == cleaned[::-1]
test_string = input("Enter a string to check if it's a palindrome: ")
print(is_palindrome(test_string))