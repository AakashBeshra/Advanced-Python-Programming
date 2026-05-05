def is_valid_parenthesis(s):
    stack = []
    mapping = {')': '(', '}': '{', ']': '['}
    for char in s:
        if char in mapping:
            if stack and stack[-1] == mapping[char]:
                stack.pop()
            else:
                return False
        else:
            stack.append(char)
    return len(stack) == 0
def main():
    s = input("Enter a string of parentheses: ")
    if is_valid_parenthesis(s):
        print("The parentheses are valid.")
    else:
        print("The parentheses are not valid.")
if __name__ == "__main__":
    main()