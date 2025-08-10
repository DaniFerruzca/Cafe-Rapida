from BD.autoBD import obtener_auto_por_id

def pantalla_modificar_auto(id):
    auto = obtener_auto_por_id(id)
    if not auto:
        return "<h1>Auto no encontrado</h1><a href='/mostrar_autos'>Volver</a>"

    return f'''
    <h1>Modificar Auto</h1>
    <form action="/procesar_modificar_auto/{id}" method="post">
        Marca: <input type="text" name="marca" value="{auto[1]}"><br>
        Modelo: <input type="text" name="modelo" value="{auto[2]}"><br>
        Color: <input type="text" name="color" value="{auto[3]}"><br>
        Numero de puertas: <input type="number" name="numero_puertas" value="{auto[4]}"><br>
        Numero de pasajeros: <input type="number" name="numero_pasajeros" value="{auto[5]}"><br>
        <input type="submit" value="Guardar cambios">
    </form>
    <a href="/mostrar_autos">Volver</a>
    '''