if __name__ == "__main__":
    from Clases.Automovil import Automovil
    from Clases.Vehiculo import Vehiculo
    from Clases.Moto import Moto

    def hacer_ruido(objeto): #'Polimorfismo, no importa el objeto, se usa la misma función con el
        objeto.ruido()       #sonido correspondiente'

    v1 = Automovil("Chevy pop", 2026, "Rojo")
    print (v1.imprimir())

    a1 = Vehiculo("Chevy pop", 2026, "Azul", 4, 5)
    print (a1.imprimirVehiculo())
    hacer_ruido(a1)

    m1 = Moto("Yamaha", 2026, "Gris")
    print (m1.imprimir())
    hacer_ruido(m1)

else:
    print("El archivo NO debe ser importado")