import copy

#carregar a matrix
mtx = []
nome = "81_matrix_sample.txt"
#nome = "82_matrix.txt"
with open(nome, 'r') as file:
    for line in file:
        cleaned_line = line.strip().split(",")
        numeros = [int(x) for x in cleaned_line]      
        mtx.append(numeros)
cache = copy.deepcopy(mtx)
for i in range(0,len(cache)):
	for j in range(0,len(cache[i])):
		cache[i][j] = -1
#print(cache)
#print(mtx)
