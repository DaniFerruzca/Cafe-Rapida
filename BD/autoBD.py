from BD.conexion import conectar 

#CRUD
#create, delete, update, delete
#create/insertar
#buscar 

def insertar_auto(a1):
    conexion=conectar()
    cursor=conexion.cursor()
    sql="INSERT INTO autos(marca, modelo, color, numero_puertas, numero_pasajeros) VALUES( %s, %s, %s, %s, %s)"
    datos = (a1.get_marca(), a1.get_modelo(), a1.get_color(), a1.get_numero_puertas(), a1.get_numero_pasajeros())
    cursor.execute(sql,datos)
    conexion.commit()
    cursor.close()
    conexion.close()

#read/mostrar
def mostrar_autos():
    conexion=conectar()
    cursor=conexion.cursor()
    cursor.execute("SELECT * FROM autos")
    resultado=cursor.fetchall()
    cursor.close()
    conexion.close()
    return resultado

def buscar_autos(consulta):
    conexion = conectar()
    cursor = conexion.cursor()
    sql = "SELECT * FROM autos WHERE CAST(modelo AS CHAR) LIKE %s"
    cursor.execute(sql, (f"%{consulta}%",))
    resultado = cursor.fetchall()
    cursor.close()
    conexion.close()
    return resultado


def obtener_auto_por_id(id):
    conexion = conectar()
    cursor = conexion.cursor()
    sql = "SELECT * FROM autos WHERE idautos = %s"
    cursor.execute(sql, (id,))
    auto = cursor.fetchone()
    cursor.close()
    conexion.close()
    return auto


def actualizar_auto(id, auto):
    conexion = conectar()
    cursor = conexion.cursor()
    sql = """UPDATE autos SET marca=%s, modelo=%s, color=%s,
             numero_puertas=%s, numero_pasajeros=%s WHERE idautos=%s"""
    datos = (auto.get_marca(), auto.get_modelo(), auto.get_color(),
             auto.get_numero_puertas(), auto.get_numero_pasajeros(), id)
    cursor.execute(sql, datos)
    conexion.commit()
    cursor.close()
    conexion.close()

def eliminar_auto(id):
    conexion = conectar()
    cursor = conexion.cursor()
    sql = "DELETE FROM autos WHERE idautos = %s"
    cursor.execute(sql, (id,))
    conexion.commit()
    cursor.close()
    conexion.close()

#eliminar,editar,buscar