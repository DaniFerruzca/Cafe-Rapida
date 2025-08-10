from examenremedial.empleado import empleado

class operativo(empleado):
    def __init__(self, id, nombre, salario, jefe="", horas_extra=0):
        super().__init__(id, nombre, salario)
        self.set_jefe(jefe)
        self.set_horas_extra(horas_extra)

    def set_jefe(self, jefe):
        self._jefe = jefe

    def set_horas_extra(self, horas):
        self._horas_extra = horas

    def get_jefe(self):
        return self._jefe

    def get_horas_extra(self):
        return self._horas_extra

    def calcular_salario(self):
        return super().calcular_salario() + self.get_horas_extra() * 300

    def imprimir(self):
        texto = f'''
operativo
ID: {self.get_id()}
Nombre: {self.get_nombre()}
Salario Base: {self.get_salario()}
Jefe Directo: {self.get_jefe()}
Horas Extra: {self.get_horas_extra()}
Salario Total: {self.calcular_salario()}
'''
        return texto
