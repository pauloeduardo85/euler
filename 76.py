def generate_pairs(number):
	ret = []
	if number % 2 == 0:
		limite = number//2 - 1
	else:
		limite = number//2
	for i in range(number - 1, limite, -1):
		ret.append([i,number-i])
	return ret
n = 7
for i in range(2,n+1):
	print(generate_pairs(i))
	
	

