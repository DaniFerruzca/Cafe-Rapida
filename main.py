from examenremedial.administrativo import administrativo
from examenremedial.operativo import operativo

# Crear un objeto de tipo administrativo
print("\nadministrativo:")
a1 = administrativo(101, "Alan Ferruzca", 15000, 4)
print(a1.imprimir())

# Modificar datos
a1.set_nombre("Alan F")
a1.set_salario(16000)
a1.set_empleados_a_cargo(6)
print("\nadministrativo Modificado:")
print(a1.imprimir())

# Crear un objeto de tipo operativo
print("\noperativo:")
o1 = operativo(202, "Daniel Ferruzca", 10000, "Alan F", 10)
print(o1.imprimir())

# Modificar datos
o1.set_nombre("Daniel F")
o1.set_salario(11000)
o1.set_horas_extra(15)
print("\noperativo modificado:")
print(o1.imprimir())
