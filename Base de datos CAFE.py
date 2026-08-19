import mysql.connector

conexion = mysql.connector.connect(                         #CREATE THE DATABASE CONNECTION 
    host="localhost",S
    user="root",
    password="salchipapa45**__"
)
cursor = conexion.cursor()                                  #CREATE THE CURSOR OBJECT TO EXECUTE SQL QUERIES

cursor.execute("CREATE DATABASE IF NOT EXISTS Cafeteria")   #CREATE THE DATABASE
cursor.execute("USE Cafeteria")
print("Base de datos creada")

#FROM THIS POINT ON, CREATE THE DATABASE TABLES AND THEIR FIELDS ARE CREATED
cursor.execute("""                                              
    CREATE TABLE IF NOT EXISTS Clientes (
        ID                INT AUTO_INCREMENT PRIMARY KEY,
        Nombres           VARCHAR(30) NOT NULL,
        Apellido_Paterno  VARCHAR(30) NOT NULL,
        Apellido_Materno  VARCHAR(30) NOT NULL,
        Fecha_Nacimiento  DATE NOT NULL,
        Correo            VARCHAR(100) UNIQUE,
        Celular           VARCHAR(25),
        Visitas           INT DEFAULT 0
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS Proveedores(
        ID                  INT AUTO_INCREMENT PRIMARY KEY,
        Nombre              VARCHAR(50),
        RFC                 VARCHAR(14),
        Telefono            VARCHAR(30),
        Domicilio           VARCHAR(100),
        Proveedor_Credito   BOOLEAN
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS Insumos(
        ID           INT AUTO_INCREMENT PRIMARY KEY,
        ID_Proveedor INT,
        ID_Producto  INT,
        Tipo         VARCHAR(20),
        Cantidad     FLOAT,
        Fecha_Pedido DATE,
        Estado       VARCHAR(20),
        FOREIGN KEY (ID_Proveedor) REFERENCES Proveedores(ID)
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS Sabores(
        ID      INT AUTO_INCREMENT PRIMARY KEY,
        Nombre  VARCHAR(30)
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS Bebidas(
        ID          INT AUTO_INCREMENT PRIMARY KEY,
        ID_Sabor    INT,
        Nombre      VARCHAR(30),
        Categoria   VARCHAR(40),
        Precio      FLOAT,
        FOREIGN KEY (ID_Sabor) REFERENCES Sabores(ID)
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS Ingredientes(
        ID              INT AUTO_INCREMENT PRIMARY KEY,
        ID_Proveedor    INT,
        Nombre          VARCHAR(30),
        Categoria       VARCHAR(30),
        Cantidad        FLOAT,
        Unidad          VARCHAR(10),
        FOREIGN KEY (ID_Proveedor) REFERENCES Proveedores(ID)
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS Empleados(
        ID                INT AUTO_INCREMENT PRIMARY KEY,
        Nombres           VARCHAR(30) NOT NULL,
        Apellido_Paterno  VARCHAR(30) NOT NULL,
        Apellido_Materno  VARCHAR(30) NOT NULL,
        Fecha_Nacimiento  DATE NOT NULL,
        Correo            VARCHAR(100) UNIQUE,
        Celular           VARCHAR(20),
        Horario           VARCHAR(20),
        Area              VARCHAR(20)
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS Alimentos(
        ID          INT AUTO_INCREMENT PRIMARY KEY,
        Nombre      VARCHAR(60),
        Categoria   VARCHAR(20),
        Precio      FLOAT
    )
""")

conexion.commit()
cursor.close()
conexion.close()
print("Tablas creadas correctamente")       