import customtkinter as ctk                                                                  #SE IMPORTAN LAS LIBRERÍAS NECESARIAS
from conexion import obtener_conexion
from CTkMessagebox import CTkMessagebox


class BajasMixin:                                                                            #SE CREA LA CLASE MIXIN QUE HEREDA SUS MÉTODOS A LA CLASE PRINCIPAL

    def abrir_bajas(self):                                                                   #SE CREA EL MÉTODO PARA MOSTRAR EL MENÚ DE BAJAS
        self.limpiar_frame()

        self.label_tablas = ctk.CTkLabel(self.frame,                                         #IGUAL QUE ALTAS, SE COLOCAN TODAS LAS TABLAS
                                text="Tablas",
                                text_color="#5C3317",
                                font=("Arial Black", 50))
        self.label_tablas.pack(pady=(80, 0))

        self.btn_Clientes = ctk.CTkButton(self.frame,
                               text="Clientes",
                               **self.estilo,
                               command=self.baja_clientes)
        self.btn_Clientes.pack(pady=(20,0))

        self.btn_Empleados = ctk.CTkButton(self.frame,
                               text="Empleados",
                               **self.estilo,
                               command=self.baja_empleados)
        self.btn_Empleados.pack(pady=(20,0))

        self.btn_Proveedores = ctk.CTkButton(self.frame,
                               text="Proveedores",
                               **self.estilo,
                               command=self.baja_proveedores)
        self.btn_Proveedores.pack(pady=(20,0))

        self.btn_Bebidas = ctk.CTkButton(self.frame,
                               text="Bebidas",
                               **self.estilo,
                               command=self.baja_bebidas)
        self.btn_Bebidas.pack(pady=(20,0))

        self.btn_Alimentos = ctk.CTkButton(self.frame,
                               text="Alimentos",
                               **self.estilo,
                               command=self.baja_alimentos)
        self.btn_Alimentos.pack(pady=(20,0))

        self.btn_Ingredientes = ctk.CTkButton(self.frame,
                               text="Ingredientes",
                               **self.estilo,
                               command=self.baja_ingredientes)
        self.btn_Ingredientes.pack(pady=(20,0))

        self.btn_Sabores = ctk.CTkButton(self.frame,
                               text="Sabores",
                               **self.estilo,
                               command=self.baja_sabores)
        self.btn_Sabores.pack(pady=(20,0))

        self.btn_Insumos = ctk.CTkButton(self.frame,
                               text="Insumos",
                               **self.estilo,
                               command=self.baja_insumos)
        self.btn_Insumos.pack(pady=(20,0))

        self.btn_regresar = ctk.CTkButton(self.frame,
                                   text="← Regresar",
                                   **self.estilo,
                                   command=self.abrir_menu)                                  #REGRESA AL MENÚ PRINCIPAL
        self.btn_regresar.pack(pady=(20,0))

    def baja_clientes(self):                                                                 #EN BAJA SE BUSCA POR ID Y CORREO
        self.limpiar_frame()

        self.label_baja = ctk.CTkLabel(self.frame,
                                text="Baja de Clientes",
                                text_color="#5C3317",
                                font=("Arial Black", 50))
        self.label_baja.pack(pady=(100, 0))

        self.entry_bcliente = ctk.CTkEntry(self.frame,
                                    placeholder_text="ID",
                                    width=280,
                                    **self.estilo_entry)
        self.entry_bcliente.pack(pady=(20,0))

        self.entry_bcorreo = ctk.CTkEntry(self.frame,
                                    placeholder_text="Correo",
                                    width=280,
                                    **self.estilo_entry)
        self.entry_bcorreo.pack(pady=(20,0))

        self.frame_botones = ctk.CTkFrame(self.frame, fg_color="#F5E6C8")
        self.frame_botones.pack(pady=(20,0))

        self.btn_regresar = ctk.CTkButton(self.frame_botones,
                               text="← Regresar",
                               **self.estilo,
                               command=self.abrir_bajas)                                     #REGRESA AL MENÚ DE BAJAS
        self.btn_regresar.pack(side="left", padx=(0,10))

        self.btn_Buscar = ctk.CTkButton(self.frame_botones,                                  #SE CREA EL BOTÓN PARA BUSCAR
                               text="Buscar",
                               **self.estilo,
                               command=self.buscar_cliente)
        self.btn_Buscar.pack(side="left")

    def buscar_cliente(self):
        ID = self.entry_bcliente.get()
        Correo = self.entry_bcorreo.get()

        if ID == "" and Correo == "":                                                        #SE VERIFICA QUE AL MENOS UN CAMPO ESTÉ LLENO
            CTkMessagebox(title="Error", message="Ingresa al menos un criterio de búsqueda", icon="warning")
            return

        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("""
            SELECT ID, Nombres, Apellido_Paterno, Apellido_Materno, Correo, Celular
            FROM Clientes
            WHERE (%s = '' OR ID = %s) AND (%s = '' OR Correo = %s)
            """, (ID, ID, Correo, Correo))                                                   #SE BUSCA POR ID O CORREO O AMBOS

        resultado = cursor.fetchone()
        cursor.close()
        conexion.close()

        if resultado:                                                                        #SI SE ENCONTRÓ EL REGISTRO SE MUESTRA EN PANTALLA
            self.resultado_actual = resultado                                                #SE GUARDA EL RESULTADO PARA USARLO AL DAR DE BAJA
            self.label_resultado = ctk.CTkLabel(self.frame,
                text=f"ID: {resultado[0]} | {resultado[1]} {resultado[2]} {resultado[3]}\nCorreo: {resultado[4]} | Cel: {resultado[5]}",
                text_color="#5C3317",
                font=("Arial", 15))
            self.label_resultado.pack(pady=(20,0))

            self.btn_baja = ctk.CTkButton(self.frame,
                                text="Dar de Baja",
                                fg_color="#8B0000",
                                text_color="white",
                                font=("Arial", 20, "bold"),
                                hover_color="#5C0000",
                                command=self.confirmar_baja_cliente)                         #EL BOTÓN APARECE DESPUÉS DE BUSCAR EL ID O CORREO
            self.btn_baja.pack(pady=(20,0))
        else:
            CTkMessagebox(title="Error", message="No se encontró ningún cliente", icon="warning")    #SI NO SE ENCUENTRA MANDARÁ UNA VENTANA EMERGENTE

    def confirmar_baja_cliente(self):                                                        #MÉTODO PARA CONFIRMAR Y EJECUTAR LA BAJA
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM Clientes WHERE ID = %s", (self.resultado_actual[0],))    #SE ELIMINA EL REGISTRO POR SU ID
        conexion.commit()
        cursor.close()
        conexion.close()
        CTkMessagebox(title="Éxito", message="Cliente dado de baja correctamente :)", icon="check")
        self.abrir_bajas()                                                                   #SE REGRESA AL MENÚ DE BAJAS

    def baja_empleados(self):                                                                #EN BAJA SE BUSCA POR ID Y CORREO
        self.limpiar_frame()

        self.label_baja = ctk.CTkLabel(self.frame,
                                text="Baja de Empleados",
                                text_color="#5C3317",
                                font=("Arial Black", 50))
        self.label_baja.pack(pady=(100, 0))

        self.entry_bempleado = ctk.CTkEntry(self.frame,
                                    placeholder_text="ID",
                                    width=280,
                                    **self.estilo_entry)
        self.entry_bempleado.pack(pady=(20,0))

        self.entry_bcorreo = ctk.CTkEntry(self.frame,
                                    placeholder_text="Correo",
                                    width=280,
                                    **self.estilo_entry)
        self.entry_bcorreo.pack(pady=(20,0))

        self.frame_botones = ctk.CTkFrame(self.frame, fg_color="#F5E6C8")
        self.frame_botones.pack(pady=(20,0))

        self.btn_regresar = ctk.CTkButton(self.frame_botones,
                               text="← Regresar",
                               **self.estilo,
                               command=self.abrir_bajas)
        self.btn_regresar.pack(side="left", padx=(0,10))

        self.btn_Buscar = ctk.CTkButton(self.frame_botones,                                  #SE CREA EL BOTÓN PARA BUSCAR
                               text="Buscar",
                               **self.estilo,
                               command=self.buscar_empleado)
        self.btn_Buscar.pack(side="left")

    def buscar_empleado(self):
        ID = self.entry_bempleado.get()
        Correo = self.entry_bcorreo.get()

        if ID == "" and Correo == "":                                                        #SE VERIFICA QUE AL MENOS UN CAMPO ESTÉ LLENO
            CTkMessagebox(title="Error", message="Ingresa al menos un criterio de búsqueda", icon="warning")
            return

        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("""
            SELECT ID, Nombres, Apellido_Paterno, Apellido_Materno, Correo, Celular, Horario, Area
            FROM Empleados
            WHERE (%s = '' OR ID = %s) AND (%s = '' OR Correo = %s)
            """, (ID, ID, Correo, Correo))                                                   #SE BUSCA POR ID O CORREO O AMBOS

        resultado = cursor.fetchone()
        cursor.close()
        conexion.close()

        if resultado:                                                                        #SI SE ENCONTRÓ EL REGISTRO SE MUESTRA EN PANTALLA
            self.resultado_actual = resultado
            self.label_resultado = ctk.CTkLabel(self.frame,
                text=f"ID: {resultado[0]} | {resultado[1]} {resultado[2]} {resultado[3]}\nCorreo: {resultado[4]} | Cel: {resultado[5]}\nHorario: {resultado[6]} | Area: {resultado[7]}",
                text_color="#5C3317",
                font=("Arial", 15))
            self.label_resultado.pack(pady=(20,0))

            self.btn_baja = ctk.CTkButton(self.frame,
                                text="Dar de Baja",
                                fg_color="#8B0000",
                                text_color="white",
                                font=("Arial", 20, "bold"),
                                hover_color="#5C0000",
                                command=self.confirmar_baja_empleado)                        #EL BOTÓN APARECE DESPUÉS DE BUSCAR
            self.btn_baja.pack(pady=(20,0))
        else:
            CTkMessagebox(title="Error", message="No se encontró ningún empleado", icon="warning")

    def confirmar_baja_empleado(self):                                                       #MÉTODO PARA CONFIRMAR Y EJECUTAR LA BAJA
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM Empleados WHERE ID = %s", (self.resultado_actual[0],))   #SE ELIMINA EL REGISTRO POR SU ID
        conexion.commit()
        cursor.close()
        conexion.close()
        CTkMessagebox(title="Éxito", message="Empleado dado de baja correctamente :)", icon="check")
        self.abrir_bajas()

    def baja_proveedores(self):                                                              #EN BAJA SE BUSCA POR ID Y RFC
        self.limpiar_frame()

        self.label_baja = ctk.CTkLabel(self.frame,
                                text="Baja de Proveedores",
                                text_color="#5C3317",
                                font=("Arial Black", 50))
        self.label_baja.pack(pady=(100, 0))

        self.entry_bprov = ctk.CTkEntry(self.frame,
                                    placeholder_text="ID",
                                    width=280,
                                    **self.estilo_entry)
        self.entry_bprov.pack(pady=(20,0))

        self.entry_brfc = ctk.CTkEntry(self.frame,
                                    placeholder_text="RFC",
                                    width=280,
                                    **self.estilo_entry)
        self.entry_brfc.pack(pady=(20,0))

        self.frame_botones = ctk.CTkFrame(self.frame, fg_color="#F5E6C8")
        self.frame_botones.pack(pady=(20,0))

        self.btn_regresar = ctk.CTkButton(self.frame_botones,
                               text="← Regresar",
                               **self.estilo,
                               command=self.abrir_bajas)
        self.btn_regresar.pack(side="left", padx=(0,10))

        self.btn_Buscar = ctk.CTkButton(self.frame_botones,                                  #SE CREA EL BOTÓN PARA BUSCAR
                               text="Buscar",
                               **self.estilo,
                               command=self.buscar_proveedor)
        self.btn_Buscar.pack(side="left")

    def buscar_proveedor(self):
        ID = self.entry_bprov.get()
        RFC = self.entry_brfc.get()

        if ID == "" and RFC == "":                                                           #SE VERIFICA QUE AL MENOS UN CAMPO ESTÉ LLENO
            CTkMessagebox(title="Error", message="Ingresa al menos un criterio de búsqueda", icon="warning")
            return

        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("""
            SELECT ID, Nombre, RFC, Telefono, Domicilio, Proveedor_Credito
            FROM Proveedores
            WHERE (%s = '' OR ID = %s) AND (%s = '' OR RFC = %s)
            """, (ID, ID, RFC, RFC))                                                         #SE BUSCA POR ID O RFC O AMBOS

        resultado = cursor.fetchone()
        cursor.close()
        conexion.close()

        if resultado:
            self.resultado_actual = resultado
            self.label_resultado = ctk.CTkLabel(self.frame,
                text=f"ID: {resultado[0]} | Nombre: {resultado[1]} | RFC: {resultado[2]}\nTeléfono: {resultado[3]} | Domicilio: {resultado[4]}\nProveedor a crédito: {resultado[5]}",
                text_color="#5C3317",
                font=("Arial", 15))
            self.label_resultado.pack(pady=(20,0))

            self.btn_baja = ctk.CTkButton(self.frame,
                                text="Dar de Baja",
                                fg_color="#8B0000",
                                text_color="white",
                                font=("Arial", 20, "bold"),
                                hover_color="#5C0000",
                                command=self.confirmar_baja_proveedor)                       #EL BOTÓN APARECE DESPUÉS DE BUSCAR EL ID O RFC
            self.btn_baja.pack(pady=(20,0))
        else:
            CTkMessagebox(title="Error", message="No se encontró ningún proveedor", icon="warning")

    def confirmar_baja_proveedor(self):                                                      #MÉTODO PARA CONFIRMAR Y EJECUTAR LA BAJA
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM Proveedores WHERE ID = %s", (self.resultado_actual[0],)) #SE ELIMINA EL REGISTRO POR SU ID
        conexion.commit()
        cursor.close()
        conexion.close()
        CTkMessagebox(title="Éxito", message="Proveedor dado de baja correctamente :)", icon="check")
        self.abrir_bajas()

    def baja_bebidas(self):                                                                  #EN BAJA SE BUSCA POR ID Y NOMBRE
        self.limpiar_frame()

        self.label_baja = ctk.CTkLabel(self.frame,
                                text="Baja de Bebidas",
                                text_color="#5C3317",
                                font=("Arial Black", 50))
        self.label_baja.pack(pady=(100, 0))

        self.entry_beb = ctk.CTkEntry(self.frame,
                                    placeholder_text="ID",
                                    width=280,
                                    **self.estilo_entry)
        self.entry_beb.pack(pady=(20,0))

        self.entry_bnom = ctk.CTkEntry(self.frame,
                                    placeholder_text="Nombre",
                                    width=280,
                                    **self.estilo_entry)
        self.entry_bnom.pack(pady=(20,0))

        self.frame_botones = ctk.CTkFrame(self.frame, fg_color="#F5E6C8")
        self.frame_botones.pack(pady=(20,0))

        self.btn_regresar = ctk.CTkButton(self.frame_botones,
                               text="← Regresar",
                               **self.estilo,
                               command=self.abrir_bajas)
        self.btn_regresar.pack(side="left", padx=(0,10))

        self.btn_Buscar = ctk.CTkButton(self.frame_botones,                                  #SE CREA EL BOTÓN PARA BUSCAR
                               text="Buscar",
                               **self.estilo,
                               command=self.buscar_bebida)
        self.btn_Buscar.pack(side="left")

    def buscar_bebida(self):
        ID = self.entry_beb.get()
        Nombre = self.entry_bnom.get()

        if ID == "" and Nombre == "":                                                        #SE VERIFICA QUE AL MENOS UN CAMPO ESTÉ LLENO
            CTkMessagebox(title="Error", message="Ingresa al menos un criterio de búsqueda", icon="warning")
            return

        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("""
            SELECT ID, ID_Sabor, Nombre, Categoria, Precio
            FROM Bebidas
            WHERE (%s = '' OR ID = %s) AND (%s = '' OR Nombre = %s)
            """, (ID, ID, Nombre, Nombre))                                                   #SE BUSCA POR ID O NOMBRE O AMBOS

        resultado = cursor.fetchone()
        cursor.close()
        conexion.close()

        if resultado:
            self.resultado_actual = resultado
            self.label_resultado = ctk.CTkLabel(self.frame,
                text=f"ID: {resultado[0]} | Sabor: {resultado[1]} | Nombre: {resultado[2]}\nCategoría: {resultado[3]} | Precio: {resultado[4]}",
                text_color="#5C3317",
                font=("Arial", 15))
            self.label_resultado.pack(pady=(20,0))

            self.btn_baja = ctk.CTkButton(self.frame,
                                text="Dar de Baja",
                                fg_color="#8B0000",
                                text_color="white",
                                font=("Arial", 20, "bold"),
                                hover_color="#5C0000",
                                command=self.confirmar_baja_bebida)                          #EL BOTÓN APARECE DESPUÉS DE BUSCAR EL ID O NOMBRE
            self.btn_baja.pack(pady=(20,0))
        else:
            CTkMessagebox(title="Error", message="No se encontró ninguna bebida", icon="warning")

    def confirmar_baja_bebida(self):                                                         #MÉTODO PARA CONFIRMAR Y EJECUTAR LA BAJA
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM Bebidas WHERE ID = %s", (self.resultado_actual[0],))     #SE ELIMINA EL REGISTRO POR SU ID
        conexion.commit()
        cursor.close()
        conexion.close()
        CTkMessagebox(title="Éxito", message="Bebida dada de baja correctamente :)", icon="check")
        self.abrir_bajas()

    def baja_alimentos(self):                                                                #EN BAJA SE BUSCA POR ID Y NOMBRE
        self.limpiar_frame()

        self.label_baja = ctk.CTkLabel(self.frame,
                                text="Baja de Alimentos",
                                text_color="#5C3317",
                                font=("Arial Black", 50))
        self.label_baja.pack(pady=(100, 0))

        self.entry_beb = ctk.CTkEntry(self.frame,
                                    placeholder_text="ID",
                                    width=280,
                                    **self.estilo_entry)
        self.entry_beb.pack(pady=(20,0))

        self.entry_bnom = ctk.CTkEntry(self.frame,
                                    placeholder_text="Nombre",
                                    width=280,
                                    **self.estilo_entry)
        self.entry_bnom.pack(pady=(20,0))

        self.frame_botones = ctk.CTkFrame(self.frame, fg_color="#F5E6C8")
        self.frame_botones.pack(pady=(20,0))

        self.btn_regresar = ctk.CTkButton(self.frame_botones,
                               text="← Regresar",
                               **self.estilo,
                               command=self.abrir_bajas)
        self.btn_regresar.pack(side="left", padx=(0,10))

        self.btn_Buscar = ctk.CTkButton(self.frame_botones,                                  #SE CREA EL BOTÓN PARA BUSCAR
                               text="Buscar",
                               **self.estilo,
                               command=self.buscar_alimento)
        self.btn_Buscar.pack(side="left")

    def buscar_alimento(self):
        ID = self.entry_beb.get()
        Nombre = self.entry_bnom.get()

        if ID == "" and Nombre == "":                                                        #SE VERIFICA QUE AL MENOS UN CAMPO ESTÉ LLENO
            CTkMessagebox(title="Error", message="Ingresa al menos un criterio de búsqueda", icon="warning")
            return

        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("""
            SELECT ID, Nombre, Categoria, Precio
            FROM Alimentos
            WHERE (%s = '' OR ID = %s) AND (%s = '' OR Nombre = %s)
            """, (ID, ID, Nombre, Nombre))                                                   #SE BUSCA POR ID O NOMBRE O AMBOS

        resultado = cursor.fetchone()
        cursor.close()
        conexion.close()

        if resultado:
            self.resultado_actual = resultado
            self.label_resultado = ctk.CTkLabel(self.frame,
                text=f"ID: {resultado[0]} | Nombre: {resultado[1]} | Categoría: {resultado[2]}\nPrecio: {resultado[3]}",
                text_color="#5C3317",
                font=("Arial", 15))
            self.label_resultado.pack(pady=(20,0))

            self.btn_baja = ctk.CTkButton(self.frame,
                                text="Dar de Baja",
                                fg_color="#8B0000",
                                text_color="white",
                                font=("Arial", 20, "bold"),
                                hover_color="#5C0000",
                                command=self.confirmar_baja_alimento)                        #EL BOTÓN APARECE DESPUÉS DE BUSCAR EL ID O NOMBRE
            self.btn_baja.pack(pady=(20,0))
        else:
            CTkMessagebox(title="Error", message="No se encontró ningún alimento", icon="warning")

    def confirmar_baja_alimento(self):                                                       #MÉTODO PARA CONFIRMAR Y EJECUTAR LA BAJA
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM Alimentos WHERE ID = %s", (self.resultado_actual[0],))   #SE ELIMINA EL REGISTRO POR SU ID
        conexion.commit()
        cursor.close()
        conexion.close()
        CTkMessagebox(title="Éxito", message="Alimento dado de baja correctamente :)", icon="check")
        self.abrir_bajas()

    def baja_ingredientes(self):                                                             #EN BAJA SE BUSCA POR ID Y NOMBRE
        self.limpiar_frame()

        self.label_baja = ctk.CTkLabel(self.frame,
                                text="Baja de Ingredientes",
                                text_color="#5C3317",
                                font=("Arial Black", 50))
        self.label_baja.pack(pady=(100, 0))

        self.entry_beb = ctk.CTkEntry(self.frame,
                                    placeholder_text="ID",
                                    width=280,
                                    **self.estilo_entry)
        self.entry_beb.pack(pady=(20,0))

        self.entry_bnom = ctk.CTkEntry(self.frame,
                                    placeholder_text="Nombre",
                                    width=280,
                                    **self.estilo_entry)
        self.entry_bnom.pack(pady=(20,0))

        self.frame_botones = ctk.CTkFrame(self.frame, fg_color="#F5E6C8")
        self.frame_botones.pack(pady=(20,0))

        self.btn_regresar = ctk.CTkButton(self.frame_botones,
                               text="← Regresar",
                               **self.estilo,
                               command=self.abrir_bajas)
        self.btn_regresar.pack(side="left", padx=(0,10))

        self.btn_Buscar = ctk.CTkButton(self.frame_botones,                                  #SE CREA EL BOTÓN PARA BUSCAR
                               text="Buscar",
                               **self.estilo,
                               command=self.buscar_ingrediente)
        self.btn_Buscar.pack(side="left")

    def buscar_ingrediente(self):
        ID = self.entry_beb.get()
        Nombre = self.entry_bnom.get()

        if ID == "" and Nombre == "":                                                        #SE VERIFICA QUE AL MENOS UN CAMPO ESTÉ LLENO
            CTkMessagebox(title="Error", message="Ingresa al menos un criterio de búsqueda", icon="warning")
            return

        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("""
            SELECT ID, ID_Proveedor, Nombre, Categoria, Cantidad, Unidad
            FROM Ingredientes
            WHERE (%s = '' OR ID = %s) AND (%s = '' OR Nombre = %s)
            """, (ID, ID, Nombre, Nombre))                                                   #SE BUSCA POR ID O NOMBRE O AMBOS

        resultado = cursor.fetchone()
        cursor.close()
        conexion.close()

        if resultado:
            self.resultado_actual = resultado
            self.label_resultado = ctk.CTkLabel(self.frame,
                text=f"ID: {resultado[0]} | ID Proveedor: {resultado[1]} | Nombre: {resultado[2]}\nCategoría: {resultado[3]} | Cantidad: {resultado[4]} | Unidad: {resultado[5]}",
                text_color="#5C3317",
                font=("Arial", 15))
            self.label_resultado.pack(pady=(20,0))

            self.btn_baja = ctk.CTkButton(self.frame,
                                text="Dar de Baja",
                                fg_color="#8B0000",
                                text_color="white",
                                font=("Arial", 20, "bold"),
                                hover_color="#5C0000",
                                command=self.confirmar_baja_ingrediente)                     #EL BOTÓN APARECE DESPUÉS DE BUSCAR EL ID O NOMBRE
            self.btn_baja.pack(pady=(20,0))
        else:
            CTkMessagebox(title="Error", message="No se encontró ningún ingrediente", icon="warning")

    def confirmar_baja_ingrediente(self):                                                    #MÉTODO PARA CONFIRMAR Y EJECUTAR LA BAJA
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM Ingredientes WHERE ID = %s", (self.resultado_actual[0],)) #SE ELIMINA EL REGISTRO POR SU ID
        conexion.commit()
        cursor.close()
        conexion.close()
        CTkMessagebox(title="Éxito", message="Ingrediente dado de baja correctamente :)", icon="check")
        self.abrir_bajas()

    def baja_sabores(self):                                                                  #EN BAJA SE BUSCA POR ID Y NOMBRE
        self.limpiar_frame()

        self.label_baja = ctk.CTkLabel(self.frame,
                                text="Baja de Sabores",
                                text_color="#5C3317",
                                font=("Arial Black", 50))
        self.label_baja.pack(pady=(100, 0))

        self.entry_beb = ctk.CTkEntry(self.frame,
                                    placeholder_text="ID",
                                    width=280,
                                    **self.estilo_entry)
        self.entry_beb.pack(pady=(20,0))

        self.entry_bnom = ctk.CTkEntry(self.frame,
                                    placeholder_text="Nombre",
                                    width=280,
                                    **self.estilo_entry)
        self.entry_bnom.pack(pady=(20,0))

        self.frame_botones = ctk.CTkFrame(self.frame, fg_color="#F5E6C8")
        self.frame_botones.pack(pady=(20,0))

        self.btn_regresar = ctk.CTkButton(self.frame_botones,
                               text="← Regresar",
                               **self.estilo,
                               command=self.abrir_bajas)
        self.btn_regresar.pack(side="left", padx=(0,10))

        self.btn_Buscar = ctk.CTkButton(self.frame_botones,                                  #SE CREA EL BOTÓN PARA BUSCAR
                               text="Buscar",
                               **self.estilo,
                               command=self.buscar_sabor)
        self.btn_Buscar.pack(side="left")

    def buscar_sabor(self):
        ID = self.entry_beb.get()
        Nombre = self.entry_bnom.get()

        if ID == "" and Nombre == "":                                                        #SE VERIFICA QUE AL MENOS UN CAMPO ESTÉ LLENO
            CTkMessagebox(title="Error", message="Ingresa al menos un criterio de búsqueda", icon="warning")
            return

        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("""
            SELECT ID, Nombre
            FROM Sabores
            WHERE (%s = '' OR ID = %s) AND (%s = '' OR Nombre = %s)
            """, (ID, ID, Nombre, Nombre))                                                   #SE BUSCA POR ID O NOMBRE O AMBOS

        resultado = cursor.fetchone()
        cursor.close()
        conexion.close()

        if resultado:
            self.resultado_actual = resultado
            self.label_resultado = ctk.CTkLabel(self.frame,
                text=f"ID: {resultado[0]} | Sabor: {resultado[1]}",
                text_color="#5C3317",
                font=("Arial", 15))
            self.label_resultado.pack(pady=(20,0))

            self.btn_baja = ctk.CTkButton(self.frame,
                                text="Dar de Baja",
                                fg_color="#8B0000",
                                text_color="white",
                                font=("Arial", 20, "bold"),
                                hover_color="#5C0000",
                                command=self.confirmar_baja_sabor)                           #EL BOTÓN APARECE DESPUÉS DE BUSCAR EL ID O NOMBRE
            self.btn_baja.pack(pady=(20,0))
        else:
            CTkMessagebox(title="Error", message="No se encontró ningún sabor", icon="warning")  #FIX: CORREGIDO DE "ingrediente" A "sabor"

    def confirmar_baja_sabor(self):                                                          #MÉTODO PARA CONFIRMAR Y EJECUTAR LA BAJA
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM Sabores WHERE ID = %s", (self.resultado_actual[0],))     #SE ELIMINA EL REGISTRO POR SU ID
        conexion.commit()
        cursor.close()
        conexion.close()
        CTkMessagebox(title="Éxito", message="Sabor dado de baja correctamente :)", icon="check")
        self.abrir_bajas()

    def baja_insumos(self):                                                                  #EN BAJA SE BUSCA POR ID Y ID_PROVEEDOR
        self.limpiar_frame()

        self.label_baja = ctk.CTkLabel(self.frame,
                                text="Baja de Insumos",                                     #FIX: CORREGIDO DE "Baja de Ingredientes" A "Baja de Insumos"
                                text_color="#5C3317",
                                font=("Arial Black", 50))
        self.label_baja.pack(pady=(100, 0))

        self.entry_beb = ctk.CTkEntry(self.frame,
                                    placeholder_text="ID",
                                    width=280,
                                    **self.estilo_entry)
        self.entry_beb.pack(pady=(20,0))

        self.entry_bnom = ctk.CTkEntry(self.frame,
                                    placeholder_text="ID del Proveedor",
                                    width=280,
                                    **self.estilo_entry)
        self.entry_bnom.pack(pady=(20,0))

        self.frame_botones = ctk.CTkFrame(self.frame, fg_color="#F5E6C8")
        self.frame_botones.pack(pady=(20,0))

        self.btn_regresar = ctk.CTkButton(self.frame_botones,
                               text="← Regresar",
                               **self.estilo,
                               command=self.abrir_bajas)
        self.btn_regresar.pack(side="left", padx=(0,10))

        self.btn_Buscar = ctk.CTkButton(self.frame_botones,                                  #SE CREA EL BOTÓN PARA BUSCAR
                               text="Buscar",
                               **self.estilo,
                               command=self.buscar_insumos)
        self.btn_Buscar.pack(side="left")

    def buscar_insumos(self):
        ID = self.entry_beb.get()
        Proveedor = self.entry_bnom.get()

        if ID == "" and Proveedor == "":                                                     #SE VERIFICA QUE AL MENOS UN CAMPO ESTÉ LLENO
            CTkMessagebox(title="Error", message="Ingresa al menos un criterio de búsqueda", icon="warning")
            return

        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("""
            SELECT ID, ID_Proveedor, ID_Producto, Tipo, Cantidad, Fecha_Pedido, Estado
            FROM Insumos
            WHERE (%s = '' OR ID = %s) AND (%s = '' OR ID_Proveedor = %s)
            """, (ID, ID, Proveedor, Proveedor))                                             #SE BUSCA POR ID O ID_PROVEEDOR O AMBOS

        resultado = cursor.fetchone()
        cursor.close()
        conexion.close()

        if resultado:
            self.resultado_actual = resultado
            self.label_resultado = ctk.CTkLabel(self.frame,
                text=f"ID: {resultado[0]} | ID Proveedor: {resultado[1]} | ID Producto: {resultado[2]}\nTipo: {resultado[3]} | Cantidad: {resultado[4]} | Fecha pedido: {resultado[5]} | Estado: {resultado[6]}",
                text_color="#5C3317",
                font=("Arial", 15))
            self.label_resultado.pack(pady=(20,0))

            self.btn_baja = ctk.CTkButton(self.frame,
                                text="Dar de Baja",
                                fg_color="#8B0000",
                                text_color="white",
                                font=("Arial", 20, "bold"),
                                hover_color="#5C0000",
                                command=self.confirmar_baja_insumos)                         #EL BOTÓN APARECE DESPUÉS DE BUSCAR EL ID O ID_PROVEEDOR
            self.btn_baja.pack(pady=(20,0))
        else:
            CTkMessagebox(title="Error", message="No se encontró ningún insumo", icon="warning")

    def confirmar_baja_insumos(self):                                                        #MÉTODO PARA CONFIRMAR Y EJECUTAR LA BAJA
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM Insumos WHERE ID = %s", (self.resultado_actual[0],))     #SE ELIMINA EL REGISTRO POR SU ID
        conexion.commit()
        cursor.close()
        conexion.close()
        CTkMessagebox(title="Éxito", message="Insumo dado de baja correctamente :)", icon="check")
        self.abrir_bajas()