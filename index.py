from flask import Flask, request
from flask import redirect
from pantallas.nuevo_auto import nuevo_auto
from pantallas.procesar_nuevo_auto import procesar_nuevo_auto
from pantallas.mostrar_autos import pantalla_mostrar_autos
from pantallas.modificar_auto import pantalla_modificar_auto
from pantallas.procesar_modificar_auto import procesar_modificar_auto
from pantallas.eliminar_auto import pantalla_eliminar_auto
from pantallas.buscar_autos import pantalla_buscar_autos

app = Flask(__name__)

@app.route("/")
@app.route("/inicio")
def raiz():
    return "<h1>Agencia de Autos</h1><a href='/mostrar_autos'>Mostrar Autos</a>"

@app.route("/mostrar_autos")
def flask_mostrar_autos():
    return pantalla_mostrar_autos()

@app.route("/nuevo_auto")
def flask_nuevo_auto():
    return nuevo_auto()

@app.route("/procesar_nuevo_auto", methods=["POST"])
def flask_procesar_nuevo_auto():
    procesar_nuevo_auto(request)
    return redirect("/mostrar_autos")


@app.route("/modificar_auto/<int:id>")
def flask_modificar_auto(id):
    return pantalla_modificar_auto(id)

@app.route("/procesar_modificar_auto/<int:id>", methods=["POST"])
def flask_procesar_modificar_auto(id):
    return procesar_modificar_auto(request, id)

@app.route("/eliminar_auto/<int:id>")
def flask_eliminar_auto(id):
    return pantalla_eliminar_auto(id)

@app.route("/buscar_auto", methods=["POST"])
def flask_buscar_auto():
    consulta = request.form["consulta"]
    return pantalla_buscar_autos(consulta)

if __name__ == "__main__":
    app.run()
else:
    print("Este programa no debe importarse")