names = ["johN", "ALICE", "bob", "Eve", "ChaRlie"]
marks = [[30, 40, 50], [66, 77, 55], [33, 78, 90], [87, 97, 57], [47, 88, 44]]
for name, mark in zip(names, marks):
    percentage = sum(mark) / len(mark)
    if percentage > 80:
        grade = "S"
    elif percentage < 40:
        grade = "F"
    elif percentage >= 40 and percentage < 60:
        grade = "B"
    elif percentage >= 60 and percentage < 80:
        grade = "A"
    print(f"{name.title()} has scored {percentage:.2f}% and grade is {grade}")