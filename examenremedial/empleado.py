class empleado:
    def __init__(self, id, nombre, salario):
        self.set_id(id)
        self.set_nombre(nombre)
        self.set_salario(salario)

    def set_id(self, id):
        self._id = id

    def set_nombre(self, nombre):
        self._nombre = nombre

    def set_salario(self, salario):
        self._salario = salario

    def get_id(self):
        return self._id

    def get_nombre(self):
        return self._nombre

    def get_salario(self):
        return self._salario

    def calcular_salario(self):
        return self.get_salario()

    def imprimir(self):
        texto = f'''

ID: {self.get_id()}
Nombre: {self.get_nombre()}
Salario Base: {self.get_salario()}
'''
        return texto
