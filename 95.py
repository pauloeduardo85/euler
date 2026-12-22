import math
def get_proper_divisors(n):
  divisors = []
  for i in range(1, math.isqrt(n) + 1):
    if n % i == 0:
      divisors.append(i)
      if i != n // i:
        divisors.append(n // i)
  return sorted(divisors)[:-1] # menos o próprio número
 
#print(get_proper_divisors(220))
#print(sum(get_proper_divisors(220)))
