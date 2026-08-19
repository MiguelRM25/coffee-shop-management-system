import mysql.connector              #CONEXIÓN CREADA PARA UNIRLOS A OTROS CÓDIGOS PARA LA RELACIÓN Y CONEXIÓN DE LA BASE DE DATOS

def obtener_conexion():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="salchipapa45**__",
        database="Cafeteria"
    )