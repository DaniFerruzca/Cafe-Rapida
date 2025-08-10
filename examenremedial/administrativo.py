from examenremedial.empleado import empleado

class administrativo(empleado):
    def __init__(self, id, nombre, salario, empleados_a_cargo=0):
        super().__init__(id, nombre, salario)
        self.set_empleados_a_cargo(empleados_a_cargo)

    def set_empleados_a_cargo(self, cantidad):
        self._empleados_a_cargo = cantidad

    def get_empleados_a_cargo(self):
        return self._empleados_a_cargo

    def calcular_salario(self):
        return super().calcular_salario() + 2000

    def imprimir(self):
        texto = f'''

ID: {self.get_id()}
Nombre: {self.get_nombre()}
Salario Base: {self.get_salario()}
Empleados a Cargo: {self.get_empleados_a_cargo()}
Salario Total: {self.calcular_salario()}
'''
        return texto
