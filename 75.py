from math import gcd, isqrt

def generate_triples_euclid(max_c):
    triples = []
    triples_sum = []
    # m^2 + n^2 <= max_c, so m cannot exceed sqrt(max_c)
    for m in range(2, isqrt(max_c) + 1):
        # Start n at 1 if m is even, or 2 if m is odd, stepping by 2 
        # ensures m and n always have opposite parity
        start_n = 1 if m % 2 == 0 else 2
        for n in range(start_n, m, 2):
            if gcd(m, n) == 1:
                a = m * m - n * n
                b = 2 * m * n
                c = m * m + n * n
                
                if c > max_c:
                    break
                
                # Ensure a < b for consistent ordering
                if a > b:
                    a, b = b, a
                
                # Generate all multiples (k*a, k*b, k*c) up to max_c
                k = 1
                while k * c <= max_c:
                    triples.append((k * a, k * b, k * c))
                    triples_sum.append(k * a+k * b+k * c)
                    k += 1
                    
    #return sorted(triples, key=lambda x: x[2])
    #return triples_sum

# Example usage:
for i in generate_triples_euclid(1500000):
	print(i)
