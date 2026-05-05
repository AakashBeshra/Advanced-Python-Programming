# Write a code for flame program to find the relation between boy and a girl
def flame(name1, name2):
    name1 = name1.lower()
    name2 = name2.lower()
    for char in name1:
        if char in name2:
            name1 = name1.replace(char, '', 1)
            name2 = name2.replace(char, '', 1)
    count = len(name1) + len(name2)
    relationships = ['Friends', 'Love', 'Affection', 'Marriage', 'Enemy', 'Siblings']
    index = (count % 6) - 1
    return relationships[index]
def main():
    name1 = input("Enter the name of the boy or man: ")
    name2 = input("Enter the name of the girl or woman: ")
    result = flame(name1, name2)
    print(f"The relationship between {name1} and {name2} is: {result}")
if __name__ == "__main__":
    main()