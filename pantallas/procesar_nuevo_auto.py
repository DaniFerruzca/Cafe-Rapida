from Clases.Vehiculo import Vehiculo
from BD.autoBD import insertar_auto
def procesar_nuevo_auto(request):
    marca = request.form["marca"]
    modelo = int(request.form["modelo"])
    color = request.form["color"]
    numero_puertas = int (request.form["numero_puertas"])
    print(numero_puertas)
    numero_pasajeros = int (request.form["numero_pasajeros"])
    
    a1 = Vehiculo(marca,modelo,color,numero_puertas,numero_pasajeros)
    insertar_auto(a1)

#request     permite recuperar datos del formulario