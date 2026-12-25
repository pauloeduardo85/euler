from functools import reduce
from operator import mul
def get_prime_factors(n):
    factors = []
    
    # Extract all factors of 2
    while n % 2 == 0:
        factors.append(2)
        n //= 2
        
    # Check odd numbers from 3 up to sqrt(n)
    divisor = 3
    while divisor * divisor <= n:
        while n % divisor == 0:
            factors.append(divisor)
            n //= divisor
        divisor += 2
        
    # If n is still greater than 2, the remaining n is prime
    if n > 2:
        factors.append(n)
        
    return list(set(factors))
def rad(number):
	numbers=get_prime_factors(number)
	return reduce(mul, numbers)
v=[[1,1]]
for n in range(2,100001):
	v.append([n,rad(n)])
v = sorted(v, key=lambda x: x[1])
print(v[3])
print(v[5])
print(v[9999])
