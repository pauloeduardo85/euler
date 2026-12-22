def returnAnterior(a,b,N):
	bestNum = 0
	bestDenom = 1
	#N = 8
	#a = 3
	#b = 7
	for currDenom in range(2,N+1):
		currNum = (a*currDenom-1) // b
		if bestNum*currDenom < currNum*bestDenom:
			bestNum=currNum
			bestDenom=currDenom
	return[bestNum,bestDenom]
v=[1,2]
contador = 0
while v != [1,3]:
	v = returnAnterior(v[0],v[1],12000)
	print(v)
	contador+=1
print(contador-1)

