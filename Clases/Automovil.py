class Automovil:
    def __init__(self, marca, modelo, color):#'init' es una palabra reservada para crear constructores
        self.set_marca(marca)
        self.set_modelo(modelo)
        self.set_color(color)


#setters, funciones para modificar los valores de los atributos y verificar la información
    def set_marca(self,marca):
        self._marca=marca

    def set_modelo(self,modelo):
        if modelo >= 2025:
            self._modelo=modelo

    def set_color(self,color):
        self._color=color

#las funciones inician con 'set', como es funcion lleva parentesis, además de llevar los dos puntos al final,
#como pertenece a una clase debe llevar la palabra self para poder acceder a los atributos

#getters, funciones para obtener/mostrar y dar formato a los valores de los atributos
    def get_marca(self):
        return self._marca

    def get_modelo(self):
        return self._modelo

    def get_color(self):
        return self._color

#Inician con 'get' seguido del atributo al que se quiere acceder

#funciones
    def imprimir(self):##def es una función
        texto= f'''
        Marca: {self.get_marca()}
        Modelo: {self.get_modelo()}
        Color: {self.get_color()}
        '''
        return texto
        
'''
automovil1=Automovil("Chevy pop", 2025, "Rojo")
automovil2=Automovil("ferrari", 2025, "Azul")
#automovil1._marca="Ferrari", Esta no es una manera decuada para cambiar los valores de un atributo
print(automovil1.get_marca())
#automovil1.set_marca("Ferrari")
print(automovil1.imprimir())
print(automovil2.imprimir())
'''
#ctrl+N(abrir nuevo archivo), ctrl+k m(seleccionar lenguaje), ctrl+s(guardar archivo o cambios)