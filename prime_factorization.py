def prime_factorization(a):
    if a <= 1:
        return []
    
    for i in range(2, a + 1):
        if a % i == 0:
            return [i] + prime_factorization(a // i)
    
    return [a]


a = int(input("Enter a number: "))
result = ", ".join(map(str, prime_factorization(a)))
print(result)