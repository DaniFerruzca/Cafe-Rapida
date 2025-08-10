from BD.autoBD import eliminar_auto

def pantalla_eliminar_auto(id):
    eliminar_auto(id)
    return f"Auto eliminado.<br><a href='/mostrar_autos'>Volver</a>"