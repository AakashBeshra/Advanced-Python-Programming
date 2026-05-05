x = "AAACCDDDDAAD"
res = ""
c = 0
for i in range(len(x)-1):
    if x[i] == x[i+1]:
        c += 1
    else:
        res += x[i] + str(c+1)
        c = 0
res += x[-1] + str(c+1)
print(res)