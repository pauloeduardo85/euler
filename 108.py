import math
def get_divisors(n):
  divisors = []
  for i in range(1, math.isqrt(n) + 1):
    if n % i == 0:
      divisors.append(i)
      if i != n // i:
        divisors.append(n // i)
  return sorted(divisors)
def getSolutionsForD(d,n):
	x = n+d
	y = n + (n*n/d)
	y = int(y)
	if x > y:
		x,y = y,x
	return [x,y]
def howManySolutions(n):
	divisores = get_divisors(n**2)
	v=[]
	for d in divisores:
		if getSolutionsForD(d,n) not in v:
			v.append(getSolutionsForD(d,n))
	return len(v)
n = 4
while howManySolutions(n) < 1000:
	n+=1
print(howManySolutions(n),n)
print(howManySolutions(n-1),n-1)
