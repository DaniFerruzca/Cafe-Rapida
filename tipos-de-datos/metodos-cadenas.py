cadena1= "Hola soy Dani"
cadena2= "Bienvenido crack"

#devuelve a lista de atributos validos del objeto pasado
#resultado= dir (cadena1) y dir es una funcion de phyton
#print(resultado)


#METODOS:

#ESTRCUTURA DE LOS METODOS
#dato.metodo()

#convierte el texto a MAYUSCULAS
mayus = cadena1.upper()

#convierte el texto a minusculas
minus =cadena1.lower()

#primera letra en mayusculas
primera_letra_meyuscula= cadena1.capitalize()

#buscamos una cadena en otra cadena(devuelve posicion)
#(si no hay coincidencias devuelve -1)
busqueda_find = cadena1.find("a")
 
#buscamos una cadena en otra cadena(devuelve posicion)
#(si no hay coincidencias devuelve una excepcion)
busqueda_index = cadena1.index("z")

print(busqueda_index)