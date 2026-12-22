def euler_totient(n: int) -> int:
    result = n
    p = 2
    
    # Check for all prime factors up to sqrt(n)
    while p * p <= n:
        if n % p == 0:
            # Remove all occurrences of factor p
            while n % p == 0:
                n //= p
            result -= result // p
        p += 1
        
    # If n is still greater than 1, it is a prime factor itself
    if n > 1:
        result -= result // n
        
    return result
limite = 10**6
soma = 0
for i in range(1,limite+1):
	soma += euler_totient(i)
print(soma -1)
