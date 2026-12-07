import copy
import sys
#carregar a matrix
mtx = []
with open('81_matrix_sample.txt', 'r') as file:
#with open('82_matrix.txt', 'r') as file:
    for line in file:
        cleaned_line = line.strip().split(",")
        numeros = [int(x) for x in cleaned_line]      
        mtx.append(numeros)
cache = copy.deepcopy(mtx)
for i in range(0,len(cache)):
	for j in range(0,len(cache[i])):
		cache[i][j] = -1
def MenorDeDois(x,y):
	if x < y:
		return x
	return y
def Minimo(i,j,d):
	if cache[i][j] != -1:
		return cache[i][j]
	if j==len(mtx)-1:
		cache[i][j]=mtx[i][j]
		return cache[i][j]
	if i==len(mtx)-1 and d == False: #direcao descendo
		cache[i][j]=mtx[i][j]+Minimo(i,j+1,None)
		return cache[i][j]
	if i==len(mtx)-1 and d == None: #direcao lateral
		cache[i][j]=mtx[i][j]+MenorDeDois(Minimo(i-1,j,True),Minimo(i,j+1,None))
		return cache[i][j]
	if i==0 and d == True: #direcao subindo
		cache[i][j]=mtx[i][j]+Minimo(i,j+1,None)
		return cache[i][j] 
	if i==0 and d == None: #direcao lateral
		cache[i][j]=mtx[i][j]+MenorDeDois(Minimo(i+1,j,False),Minimo(i,j+1,None))
		return cache[i][j]
	if i!=0 and d == True: #direcao subindo
		cache[i][j]=mtx[i][j]+MenorDeDois(Minimo(i,j+1,None),Minimo(i-1,j,True))
		return cache[i][j]
	if i!=0 and d == False: #direcao descendo
		cache[i][j]=mtx[i][j]+MenorDeDois(Minimo(i+1,j,False),Minimo(i,j+1,None))
		return cache[i][j]
	if i!=0 and d == None: #direcao lateral
		menor = MenorDeDois(Minimo(i-1,j,True),Minimo(i+1,j,False))
		menor = MenorDeDois(menor,Minimo(i,j+1,None))
		cache[i][j]=mtx[i][j]+menor
		return cache[i][j]
	return cache[i][j]
menor = 10**7
for i in range(0,len(mtx[0])):
	if Minimo(i,0,None) < menor:
		menor = Minimo(i,0,None)
print(menor)
