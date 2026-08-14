horas_trabajadas = int(input("ingrese la cantidad de horas trabajadas:"))
valor_horas = float(input("ingrese el valor de 1 hora de su trabajo:"))

auxilio_transporte = 200.000
salario_bruto = horas_trabajadas * valor_horas
salud = salario_bruto * 0.04
pension = salario_bruto * 0.04
salario_neto = salario_bruto - salud - pension + auxilio_transporte

print(f"su salario bruto es: {salario_bruto}")
print(f"su descuento de salud es: {salud}")
print(f"su descuento de pension es:{pension}")
print(f"su salario neto final es: {salario_neto}")
