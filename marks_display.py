names = ["Ram", "Shyam", "Sita", "Gita"]
marks = [85, 40, 78, 92]
pos = 1
for name, mark in zip(names, marks):
    if mark > 40:
        print(f"{pos}. {name} has scored: {mark}")
    pos += 1