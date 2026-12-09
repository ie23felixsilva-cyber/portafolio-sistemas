turbina = {
	"modelo": "GE Frame 6",
	"unidad": "T-01",
	"temperatura": 85.5,
	"activo": True
}

print(turbina)
print("Modelo:", turbina["modelo"])

turbina["temperatura"] = 90.2
print("Nueva temperatura:", turbina["temperatura"])

turbina["presion"] = 12.4
print(turbina)

turbina["horas_operacion"] = 341
print(turbina)

print("Unidad:", turbina["unidad"])

turbina["activo"] = False
print("Nuevo estado:", turbina["activo"])
print(turbina)
