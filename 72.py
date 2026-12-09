from fractions import Fraction
from collections.abc import Generator

def farey_sequence(n: int, descending: bool = False) -> Generator[Fraction, None, None]:
    """Generate the nth Farey sequence in ascending or descending order."""
    contador=0
    a, b, c, d = 0, 1, 1, n
    if descending:
        a, c = 1, n - 1
        
    contador+=1
    while (c <= n and not descending) or (a > 0 and descending):
        k = (n + b) // d
        a, b, c, d = c, d, k * c - a, k * d - b
        contador+=1
    return contador
d = 10**6
seq = farey_sequence(d)
print(seq-2)
