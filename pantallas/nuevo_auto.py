def nuevo_auto():
    return'''
    <h1>Agregar nuevo auto</h1>  
    <form action="/procesar_nuevo_auto" method="POST">
        <input name="marca" placeholder="marca" /><br/r>
        <input name="modelo" placeholder="modelo" /><br/r>
        <input name="color" placeholder="color" /><br/r>
        <input name="numero_puertas" placeholder="numero_puertas" /><br/r>
        <input name="numero_pasajeros" placeholder="numero_pasajeros" /><br/r>
        <button type="submit">Guardar auto</button>
    </form>
    '''
#<h1>Agregar nuevo auto</h1>                   Esto se usar para poner titulos

#<form> action="/procesar nuevo_auto"          Nos dice a donde va a viajar la informacion y tiene atributos que es action
#</form>
#<input>                                       Es una etiqueta que no require etiqueta de cierre
#name="marca"                                  Es el nombre de la funcion
#placeholder                                   Es una instruccion para capturar datos
#/><br/r>                                      Para dar enter 
#<button type="submit">Guardar auto</button>   Es un boton para guardar lo que el usuario ponga