pe = []
co = []
for a in range(1,5):
	for b in range(1,5):
		for c in range(1,5):
			for d in range(1,5):
				for e in range(1,5):
					for f in range(1,5):
						for g in range(1,5):
							for h in range(1,5):
								for i in range(1,5):
									pe.append(a+b+c+d+e+f+g+h+i)
for a in range(1,7):
	for b in range(1,7):
		for c in range(1,7):
			for d in range(1,7):
				for e in range(1,7):
					for f in range(1,7):
						co.append(a+b+c+d+e+f)
conta=0
for i in pe:
	for j in co:
		if i > j:
			conta+=1
print(conta/(len(pe)*len(co)))
