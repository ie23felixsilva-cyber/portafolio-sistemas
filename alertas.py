temperaturas = [82.1, 85.5, 90.2, 88.7, 91.4]
limite = 88
contador = 0

for lectura in temperaturas:
	if lectura > limite:
		contador = contador +1
		print("ALERTA:", lectura)
	else: 
		print("Normal:", lectura)

print("Total de alertas:", contador)
