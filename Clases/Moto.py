from Clases.Automovil import Automovil
class Moto(Automovil):
    def __init__(self, marca=None, modelo=None, color=None):
        super().__init__(marca, modelo, color)
    def ruido(self):
        print("watata")