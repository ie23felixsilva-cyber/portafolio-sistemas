turbinas = [
	{"unidad": "T-01", "modelo": "GE Frame 6", "temperatura": 85.5},
	{"unidad": "T-02", "modelo": "SGT-400", "temperatura": 91.2},
	{"unidad": "T-03", "modelo": "Centaur 40", "temperatura": 80.0},
	{"unidad": "T-04", "modelo": "Allison 545", "temperatura": 95.0}

]

limite = 90
contador = 0

for turbina in turbinas:
	if turbina["temperatura"] >  limite:
		contador = contador + 1
		print("ALERTA en", turbina["unidad"], "-", turbina["temperatura"], "-", turbina["modelo"])
	else: 
		print(turbina["unidad"], "normal")
print("Total de alertas:", contador)



