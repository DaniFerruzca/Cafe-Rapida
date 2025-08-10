 #creando una lista (se puede modificar)
lista=["Daniel","soy Dani",True, 1.85]

#creando una tupla (no se pueden modificar)
tupla=("Daniel","soy Dani",True, 1.85)

#esto es valido (se cambia el valor de 1.85 por Ferruzca)
lista[3]="Ferruzca"

#esto no es valido
#tupla[3]=""Ferruzca

#creando un conjunto (set)(no se accede a elementos por indice,en un conjunto no puede haber datos dupliados)
conjunto = {"Daniel","soy Dani",True, 1.85,"soy Dani"}

#print(lista[3]) -> no se puede acceer al elemento
#print(tupla)

#creando un diccionario (la estructura es key: valuse y separamos con comas)
diccionario = {
    "nombre " : "Daniel",
    "canal" : "soy Dani",
    "esta_emocionado" : True,
    "altura" : 1.72,
    "dato_duplicado" : "Soy Dani"
}

#print(diccionario["canal"])
#print(lista[3])

tipo_de_dato = type(diccionario) #type (dato) nos devuelve que tipo de dato es

print(tipo_de_dato)