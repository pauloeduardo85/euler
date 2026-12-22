nome = "0102_triangles.txt"
def area(x1,y1,x2,y2,x3,y3):
	area = 0.5 * ((x1*(y2-y3))+(x2*(y3-y1))+(x3*(y1-y2)))
	if (area < 0):
		area = area * -1
	return area
def teste(x1,y1,x2,y2,x3,y3):
	areaabc = area(x1,y1,x2,y2,x3,y3)
	areapab = area(x1,y1,x2,y2,0,0)
	areapbc = area(0,0,x2,y2,x3,y3)
	areapca = area(x1,y1,0,0,x3,y3)
	teste1=areapab != 0 and areapbc != 0 and areapca !=0
	teste2=areaabc == areapab + areapbc + areapca
	return teste1 and teste2
contador = 0
with open(nome, 'r') as file:
    for line in file:
        cleaned_line = line.strip().split(",")
        numeros = [int(x) for x in cleaned_line]
        t = teste(numeros[0],numeros[1],numeros[2],numeros[3],numeros[4],numeros[5])
        print(t) 
#print(teste(-340,495,-153,-910,835,-947))
#print(teste(-175,41,-421,-714,574,-645))
#python 102.py | grep True|wc -l
