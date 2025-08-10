from Clases.Vehiculo import Vehiculo
from BD.autoBD import actualizar_auto

def procesar_modificar_auto(request, id):
    marca = request.form["marca"]
    modelo = int(request.form["modelo"])
    color = request.form["color"]
    numero_puertas = int(request.form["numero_puertas"])
    numero_pasajeros = int(request.form["numero_pasajeros"])

    auto_modificado = Vehiculo(marca, modelo, color, numero_puertas, numero_pasajeros)
    actualizar_auto(id, auto_modificado)
    return f"Auto modificado correctamente.<br><a href='/mostrar_autos'>Volver</a>"