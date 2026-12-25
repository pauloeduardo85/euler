import math
v = list(range(0,10))
for a1 in v:
	for a2 in v:
		for a3 in v:
			for a4 in v:
				for a5 in v:
					for a6 in v:
						for a7 in v:
							for a8 in v:
								for a9 in v:
									s = "1{0}2{1}3{2}4{3}5{4}6{5}7{6}8{7}9{8}0".format(a1,a2,a3,a4,a5,a6,a7,a8,a9)
									s = float(s)
									if math.sqrt(s).is_integer():
										print(s,math.sqrt(s))
