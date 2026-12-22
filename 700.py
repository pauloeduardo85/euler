import sys
'''
Consider the sequence 1504170715041707n mod 4503599627370517.

An element of this sequence is defined to be an Eulercoin if it is strictly smaller
 than all previously found Eulercoins.

For example, the first term is 1504170715041707 which is the first Eulercoin. 
The second term is 3008341430083414 which is greater than 1504170715041707 
so is not an Eulercoin. However, the third term is 8912517754604 which is
 small enough to be a new Eulercoin.

The sum of the first 2 Eulercoins is therefore 1513083232796311.

Find the sum of all Eulercoins.
'''
def NextCoin(n):
	return (1504170715041707 * n) % 4503599627370517
n = 1
a = NextCoin(1)
b = 0
while b != a:
	n+=1
	b = NextCoin(n)
print(n)
