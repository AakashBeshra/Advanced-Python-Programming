""" 
A poultry farm has group of hens and cows.. 
need to find num of cows & hens separately,
if total legs & total heads together given:
"""
"""
testcase 1:
legs: 16
heads: 6
cows = 2
hens = 4

testcase 2:
legs: 7
heads: 3
Output: No solution
"""
legs = int(input("Enter num of legs: "))
heads = int(input("Enter total heads: "))
flag = False
for cows in range(0, heads+1):
    hens=heads-cows
    cal_legs=cows*4 + hens*2
    if cal_legs == legs:
        flag = True
        break
if flag:
    print("Cows: ", cows)
    print("Hens: ", hens)
else:
    print("No Solution")