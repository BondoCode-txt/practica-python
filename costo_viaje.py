distancia_viaje = int(input("ingrese la distancia de su viaje en km:"))
rendimiento_vehiculo = int(input("ingrese el rendimiento de su vehiculo en km/l"))
precio_litro = int(input("ingrese el precio de 1 litro de gasolina"))
valor_peaje = float(input("ingrese el valor del peaje"))

litros_necesarios = distancia_viaje / rendimiento_vehiculo
costo_combustible = precio_litro * litros_necesarios
costo_total = costo_combustible + valor_peaje

print(f"los litros de combustibles necesarios para completar el viaje son: {litros_necesarios}")
print(f"el costo del combustible sera: {costo_combustible}")
print(f"el costo total del viaje sera: {costo_total}")



