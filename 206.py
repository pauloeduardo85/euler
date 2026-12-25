import math
import random
import sys
def match(number):
	s = str(number)
	return s[0]=='1' and s[2]=='2' and s[4]=='3' and s[6]=='4' and s[8]=='5' and s[10]=='6' and s[12]=='7' and s[14]=='8' and s[16]=='9' and s[18]=='0'
minimo = 1020304050607080900
maximo = 1929394959697989990
v = [1,2,3,4,5,6,7,8,9,0]
'''
for a in random.sample(v, len(v)):
	for b in random.sample(v, len(v)):
		for c in random.sample(v, len(v)):
			for d in random.sample(v, len(v)):
				for e in random.sample(v, len(v)):
					for f in random.sample(v, len(v)):
						for g in random.sample(v, len(v)):
							for h in random.sample(v, len(v)):
								for i in random.sample(v, len(v)):
									s='1'+str(a)+'2'+str(b)+'3'+str(c)+'4'+str(d)+'5'+str(e)+'6'+str(f)+'7'+str(g)+'8'+str(h)+'9'+str(i)+'0'
									s=float(s)
									if math.sqrt(s).is_integer():
										print(math.sqrt(s),s)
										sys.exit()
										
'''
minimo = math.floor(math.sqrt(minimo))
maximo = math.ceil(math.sqrt(maximo))
minimo = minimo - (minimo % 10)
for i in range(minimo,maximo,10):
	quadrado = i**2
	if match(quadrado) and len(str(quadrado))==19:
		print(i,i**2)
		sys.exit()
