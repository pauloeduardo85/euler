def isPermutation(x,y):
	return sorted([int(d) for d in str(x)]) == sorted([int(d) for d in str(y)])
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
#print(isPermutation(euler_totient(87109),87109))
menor = 10**7
for i in range(2,10**7):
	phi = euler_totient(i)
	if isPermutation(phi,i):
		if i/phi < menor:
			print(i,phi)
			menor = i/phi
print("fim")
