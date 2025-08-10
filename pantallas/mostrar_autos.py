from BD.autoBD import mostrar_autos

def pantalla_mostrar_autos():
    resultado = mostrar_autos()
    tabla = '''
    <h1>Lista de Autos</h1>
    <a href="/nuevo_auto"> + Nuevo Auto</a>
    <form action="/buscar_auto" method="post" style="margin-top:10px;">
    <input type="text" name="consulta" placeholder="Buscar por modelo...">
    <input type="submit" value="Buscar">
    </form>
    <br>
    <table border="1">
        <thead>
            <tr>
                <th>id</th>
                <th>Marca</th>
                <th>Modelo</th>
                <th>Color</th>
                <th>Numero de puertas</th>
                <th>Numero de pasajeros</th>
                <th>Acciones</th>
            </tr>
        </thead>
        <tbody>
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
                    <a href="/eliminar_auto/{auto[0]}" onclick="return confirm('¿Seguro que deseas eliminar?');">Eliminar</a>
                </td>
            </tr>
        '''
    tabla += '''
        </tbody>
    </table>
    '''
    return tabla