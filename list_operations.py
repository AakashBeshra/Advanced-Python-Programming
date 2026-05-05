consonants = []
letters = "abcdefghijklmnopqrstuvwxyz"
for letter in letters:
    if letter not in "aeiou":
        consonants.append(letter)
print(consonants)