from BD.autoBD import buscar_autos

def pantalla_buscar_autos(consulta):
    resultado = buscar_autos(consulta)
    tabla = f'''
    <h1>Buscar por modelo: "{consulta}"</h1>
    <form action="/buscar_auto" method="post">
        <input type="text" name="consulta" placeholder="Buscar modelo..." value="{consulta}">
        <input type="submit" value="Buscar">
    </form>
    <br>
    <table border="1">
        <tr>
            <th>id</th><th>Marca</th><th>Modelo</th><th>Color</th><th>Puertas</th><th>Pasajeros</th><th>Acciones</th>
        </tr>
    '''
    for auto in resultado:
        tabla += f'''
        <tr>
            <td>{auto[0]}</td>
            <td>{auto[1]}</td>
            <td>{auto[2]}</td>
            <td>{auto[3]}</td>
            <td>{auto[4]}</td>
            <td>{auto[5]}</td>
            <td>
                <a href="/modificar_auto/{auto[0]}">Editar</a> |
                <a href="/eliminar_auto/{auto[0]}" onclick="return confirm('¿Seguro?');">Eliminar</a>
            </td>
        </tr>
        '''
    tabla += "</table><br><a href='/mostrar_autos'>Volver</a>"
    return tabla