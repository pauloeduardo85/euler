def get_prime_factors(n):
    factors = []
    while n % 2 == 0:
        factors.append(2)
        n //= 2
    divisor = 3
    while divisor * divisor <= n:
        while n % divisor == 0:
            factors.append(divisor)
            n //= divisor
        divisor += 2
    if n > 2:
        factors.append(n)        
    return list(set(factors))
def triangulo_pascal(n: int) -> list[list[int]]:
    triangulo = []
    for i in range(n):
        linha = [1] * (i + 1)
        for j in range(1, i):
            linha[j] = triangulo[i - 1][j - 1] + triangulo[i - 1][j]
        triangulo.append(linha)
    return triangulo
def SquareFree(n):
	divisores = get_prime_factors(n)
	divisores = list(map(lambda x: x ** 2, divisores))
	for i in divisores:
		if n % i == 0:
			return False
	return True
triangulo = triangulo_pascal(51)
v=[]
for i in triangulo:
	for j in i:
		v.append(j)
v = set(v)
w=[]
for i in v:
	if SquareFree(i):
		w.append(i)
print(sum(w))
