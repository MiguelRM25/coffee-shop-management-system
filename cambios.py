import customtkinter as ctk                                                                  #SE IMPORTAN LAS LIBRERÍAS NECESARIAS
from conexion import obtener_conexion
from datetime import datetime
from CTkMessagebox import CTkMessagebox


class CambiosMixin:                                                                          #SE CREA LA CLASE MIXIN QUE HEREDA SUS MÉTODOS A LA CLASE PRINCIPAL

    def abrir_cambios(self):                                                                 #SE CREA EL MÉTODO PARA MOSTRAR EL MENÚ DE CAMBIOS
        self.limpiar_frame()

        self.label_tablas = ctk.CTkLabel(self.frame,                                         #IGUAL QUE ALTAS, SE COLOCAN TODAS LAS TABLAS
                                text="Tablas",
                                text_color="#5C3317",
                                font=("Arial Black", 50))
        self.label_tablas.pack(pady=(80, 0))

        self.btn_Clientes = ctk.CTkButton(self.frame,
                               text="Clientes",
                               **self.estilo,
                               command=self.cambio_clientes)
        self.btn_Clientes.pack(pady=(20,0))

        self.btn_Empleados = ctk.CTkButton(self.frame,
                               text="Empleados",
                               **self.estilo,
                               command=self.cambio_empleados)
        self.btn_Empleados.pack(pady=(20,0))

        self.btn_Proveedores = ctk.CTkButton(self.frame,
                               text="Proveedores",
                               **self.estilo,
                               command=self.cambio_proveedores)
        self.btn_Proveedores.pack(pady=(20,0))

        self.btn_Bebidas = ctk.CTkButton(self.frame,
                               text="Bebidas",
                               **self.estilo,
                               command=self.cambio_bebidas)
        self.btn_Bebidas.pack(pady=(20,0))

        self.btn_Alimentos = ctk.CTkButton(self.frame,
                               text="Alimentos",
                               **self.estilo,
                               command=self.cambio_alimentos)
        self.btn_Alimentos.pack(pady=(20,0))

        self.btn_Ingredientes = ctk.CTkButton(self.frame,
                               text="Ingredientes",
                               **self.estilo,
                               command=self.cambio_ingredientes)
        self.btn_Ingredientes.pack(pady=(20,0))

        self.btn_Sabores = ctk.CTkButton(self.frame,
                               text="Sabores",
                               **self.estilo,
                               command=self.cambio_sabores)
        self.btn_Sabores.pack(pady=(20,0))

        self.btn_Insumos = ctk.CTkButton(self.frame,
                               text="Insumos",
                               **self.estilo,
                               command=self.cambio_insumos)
        self.btn_Insumos.pack(pady=(20,0))

        self.btn_regresar = ctk.CTkButton(self.frame,
                                   text="← Regresar",
                                   **self.estilo,
                                   command=self.abrir_menu)                                  #REGRESA AL MENÚ PRINCIPAL
        self.btn_regresar.pack(pady=(20,0))

    def cambio_clientes(self):                                                               #SE CREA EL MÉTODO PARA CAMBIO DE CLIENTES
        self.limpiar_frame()

        self.label_cambio = ctk.CTkLabel(self.frame,
                                text="Cambio de Clientes",
                                text_color="#5C3317",
                                font=("Arial Black", 50))
        self.label_cambio.pack(pady=(50, 0))

        self.frame_columnas = ctk.CTkFrame(self.frame, fg_color="#F5E6C8")                   #FRAME PRINCIPAL QUE CONTIENE DOS COLUMNAS
        self.frame_columnas.pack(pady=(20,0))

        self.frame_busqueda = ctk.CTkFrame(self.frame_columnas, fg_color="#F5E6C8")          #COLUMNA IZQUIERDA — BÚSQUEDA
        self.frame_busqueda.pack(side="left", padx=(0,40))

        ctk.CTkLabel(self.frame_busqueda, text="Buscar por:",
                    text_color="#5C3317", font=("Arial", 15)).pack(pady=(0,10))

        self.entry_bcliente = ctk.CTkEntry(self.frame_busqueda,
                                        placeholder_text="ID",
                                        width=280,
                                        **self.estilo_entry)
        self.entry_bcliente.pack(pady=(10,0))

        self.entry_bcorreo = ctk.CTkEntry(self.frame_busqueda,
                                        placeholder_text="Correo",
                                        width=280,
                                        **self.estilo_entry)
        self.entry_bcorreo.pack(pady=(10,0))

        self.btn_Buscar = ctk.CTkButton(self.frame_busqueda,
                                text="Buscar",
                                **self.estilo,
                                command=self.buscar_cambio_cliente)
        self.btn_Buscar.pack(pady=(20,0))

        self.frame_edicion = ctk.CTkFrame(self.frame_columnas, fg_color="#F5E6C8")          #COLUMNA DERECHA — CAMPOS EDITABLES
        self.frame_edicion.pack(side="left")

        ctk.CTkLabel(self.frame_edicion, text="Editar datos:",
                    text_color="#5C3317", font=("Arial", 15)).pack(pady=(0,10))

        self.entry_nombre = ctk.CTkEntry(self.frame_edicion,
                                        placeholder_text="Nombres",
                                        width=280, **self.estilo_entry)
        self.entry_nombre.pack(pady=(10,0))

        self.entry_paterno = ctk.CTkEntry(self.frame_edicion,
                                        placeholder_text="Apellido Paterno",
                                        width=280, **self.estilo_entry)
        self.entry_paterno.pack(pady=(10,0))

        self.entry_materno = ctk.CTkEntry(self.frame_edicion,
                                        placeholder_text="Apellido Materno",
                                        width=280, **self.estilo_entry)
        self.entry_materno.pack(pady=(10,0))

        self.entry_nacimiento = ctk.CTkEntry(self.frame_edicion,
                                        placeholder_text="Fecha de Nacimiento (DD/MM/AAAA)",
                                        width=280, **self.estilo_entry)
        self.entry_nacimiento.pack(pady=(10,0))

        self.entry_correo2 = ctk.CTkEntry(self.frame_edicion,
                                        placeholder_text="Correo",
                                        width=280, **self.estilo_entry)
        self.entry_correo2.pack(pady=(10,0))

        self.entry_celular = ctk.CTkEntry(self.frame_edicion,
                                        placeholder_text="Celular",
                                        width=280, **self.estilo_entry)
        self.entry_celular.pack(pady=(10,0))

        self.frame_botones = ctk.CTkFrame(self.frame, fg_color="#F5E6C8")
        self.frame_botones.pack(pady=(20,0))

        self.btn_regresar = ctk.CTkButton(self.frame_botones,
                                text="← Regresar",
                                **self.estilo,
                                command=self.abrir_cambios)                                  #REGRESA AL MENÚ DE CAMBIOS
        self.btn_regresar.pack(side="left", padx=(0,10))

        self.btn_guardar_cambio = ctk.CTkButton(self.frame_botones,
                                text="Guardar Cambios",
                                **self.estilo,
                                command=self.guardar_cambio_cliente)
        self.btn_guardar_cambio.pack(side="left")

    def buscar_cambio_cliente(self):
        ID = self.entry_bcliente.get()
        Correo = self.entry_bcorreo.get()

        if ID == "" and Correo == "":
            CTkMessagebox(title="Error", message="Ingresa al menos un criterio de búsqueda", icon="warning")
            return

        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("""
            SELECT ID, Nombres, Apellido_Paterno, Apellido_Materno, Fecha_Nacimiento, Correo, Celular
            FROM Clientes
            WHERE (%s = '' OR ID = %s) AND (%s = '' OR Correo = %s)
        """, (ID, ID, Correo, Correo))

        resultado = cursor.fetchone()
        cursor.close()
        conexion.close()

        if resultado:
            self.resultado_actual = resultado                                                #SE GUARDA PARA USARLO AL MODIFICAR
            self.entry_nombre.delete(0, "end")
            self.entry_nombre.insert(0, resultado[1])
            self.entry_paterno.delete(0, "end")
            self.entry_paterno.insert(0, resultado[2])
            self.entry_materno.delete(0, "end")
            self.entry_materno.insert(0, resultado[3])
            self.entry_nacimiento.delete(0, "end")
            self.entry_nacimiento.insert(0, resultado[4].strftime("%d/%m/%Y"))
            self.entry_correo2.delete(0, "end")
            self.entry_correo2.insert(0, resultado[5])
            self.entry_celular.delete(0, "end")
            self.entry_celular.insert(0, resultado[6])
        else:
            CTkMessagebox(title="Error", message="No se encontró ningún cliente", icon="warning")

    def guardar_cambio_cliente(self):
        Nombre = self.entry_nombre.get()
        Paterno = self.entry_paterno.get()
        Materno = self.entry_materno.get()
        Nacimiento = self.entry_nacimiento.get()
        Correo = self.entry_correo2.get()
        Celular = self.entry_celular.get()

        if Nombre == "" or Paterno == "" or Materno == "" or Nacimiento == "" or Correo == "" or Celular == "":
            CTkMessagebox(title="Error", message="Faltan campos obligatorios", icon="warning")
        else:
            conexion = obtener_conexion()
            cursor = conexion.cursor()
            Fecha = datetime.strptime(Nacimiento, "%d/%m/%Y").strftime("%Y-%m-%d")           #SE CONVIERTE LA FECHA AL FORMATO QUE ACEPTA MYSQL
            cursor.execute("""
                UPDATE Clientes SET Nombres=%s, Apellido_Paterno=%s, Apellido_Materno=%s,
                Fecha_Nacimiento=%s, Correo=%s, Celular=%s WHERE ID=%s
            """, (Nombre, Paterno, Materno, Fecha, Correo, Celular, self.resultado_actual[0]))  #SE ACTUALIZA EL REGISTRO CON EL ID GUARDADO
            conexion.commit()
            cursor.close()
            conexion.close()
            CTkMessagebox(title="Éxito", message="Cliente modificado correctamente :)", icon="check")
            self.abrir_cambios()

    def cambio_empleados(self):                                                              #SE CREA EL MÉTODO PARA CAMBIO DE EMPLEADOS
        self.limpiar_frame()
        self.label_cambio = ctk.CTkLabel(self.frame, text="Cambio de Empleados",
                                text_color="#5C3317", font=("Arial Black", 50))
        self.label_cambio.pack(pady=(50, 0))

        self.frame_columnas = ctk.CTkFrame(self.frame, fg_color="#F5E6C8")
        self.frame_columnas.pack(pady=(20,0))

        self.frame_busqueda = ctk.CTkFrame(self.frame_columnas, fg_color="#F5E6C8")         #COLUMNA IZQUIERDA — BÚSQUEDA
        self.frame_busqueda.pack(side="left", padx=(0,40))
        ctk.CTkLabel(self.frame_busqueda, text="Buscar por:",
                    text_color="#5C3317", font=("Arial", 15)).pack(pady=(0,10))
        self.entry_bcliente = ctk.CTkEntry(self.frame_busqueda, placeholder_text="ID",
                                        width=280, **self.estilo_entry)
        self.entry_bcliente.pack(pady=(10,0))
        self.entry_bcorreo = ctk.CTkEntry(self.frame_busqueda, placeholder_text="Correo",
                                        width=280, **self.estilo_entry)
        self.entry_bcorreo.pack(pady=(10,0))
        self.btn_Buscar = ctk.CTkButton(self.frame_busqueda, text="Buscar",
                                **self.estilo, command=self.buscar_cambio_empleado)
        self.btn_Buscar.pack(pady=(20,0))

        self.frame_edicion = ctk.CTkFrame(self.frame_columnas, fg_color="#F5E6C8")          #COLUMNA DERECHA — CAMPOS EDITABLES
        self.frame_edicion.pack(side="left")
        ctk.CTkLabel(self.frame_edicion, text="Editar datos:",
                    text_color="#5C3317", font=("Arial", 15)).pack(pady=(0,10))
        self.entry_nombre = ctk.CTkEntry(self.frame_edicion, placeholder_text="Nombres",
                                        width=280, **self.estilo_entry)
        self.entry_nombre.pack(pady=(10,0))
        self.entry_paterno = ctk.CTkEntry(self.frame_edicion, placeholder_text="Apellido Paterno",
                                        width=280, **self.estilo_entry)
        self.entry_paterno.pack(pady=(10,0))
        self.entry_materno = ctk.CTkEntry(self.frame_edicion, placeholder_text="Apellido Materno",
                                        width=280, **self.estilo_entry)
        self.entry_materno.pack(pady=(10,0))
        self.entry_nacimiento = ctk.CTkEntry(self.frame_edicion, placeholder_text="Fecha Nacimiento (DD/MM/AAAA)",
                                        width=280, **self.estilo_entry)
        self.entry_nacimiento.pack(pady=(10,0))
        self.entry_correo2 = ctk.CTkEntry(self.frame_edicion, placeholder_text="Correo",
                                        width=280, **self.estilo_entry)
        self.entry_correo2.pack(pady=(10,0))
        self.entry_celular = ctk.CTkEntry(self.frame_edicion, placeholder_text="Celular",
                                        width=280, **self.estilo_entry)
        self.entry_celular.pack(pady=(10,0))
        self.entry_horario = ctk.CTkEntry(self.frame_edicion, placeholder_text="Horario",
                                        width=280, **self.estilo_entry)
        self.entry_horario.pack(pady=(10,0))
        self.entry_area = ctk.CTkEntry(self.frame_edicion, placeholder_text="Área",
                                        width=280, **self.estilo_entry)
        self.entry_area.pack(pady=(10,0))

        self.frame_botones = ctk.CTkFrame(self.frame, fg_color="#F5E6C8")
        self.frame_botones.pack(pady=(20,0))
        self.btn_regresar = ctk.CTkButton(self.frame_botones, text="← Regresar",
                                **self.estilo, command=self.abrir_cambios)                   #REGRESA AL MENÚ DE CAMBIOS
        self.btn_regresar.pack(side="left", padx=(0,10))
        self.btn_guardar_cambio = ctk.CTkButton(self.frame_botones, text="Guardar Cambios",
                                **self.estilo, command=self.guardar_cambio_empleado)
        self.btn_guardar_cambio.pack(side="left")

    def buscar_cambio_empleado(self):
        ID = self.entry_bcliente.get()
        Correo = self.entry_bcorreo.get()
        if ID == "" and Correo == "":
            CTkMessagebox(title="Error", message="Ingresa al menos un criterio de búsqueda", icon="warning")
            return
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("""
            SELECT ID, Nombres, Apellido_Paterno, Apellido_Materno, Fecha_Nacimiento, Correo, Celular, Horario, Area
            FROM Empleados WHERE (%s = '' OR ID = %s) AND (%s = '' OR Correo = %s)
        """, (ID, ID, Correo, Correo))
        resultado = cursor.fetchone()
        cursor.close()
        conexion.close()
        if resultado:
            self.resultado_actual = resultado
            self.entry_nombre.delete(0, "end"); self.entry_nombre.insert(0, resultado[1])
            self.entry_paterno.delete(0, "end"); self.entry_paterno.insert(0, resultado[2])
            self.entry_materno.delete(0, "end"); self.entry_materno.insert(0, resultado[3])
            self.entry_nacimiento.delete(0, "end"); self.entry_nacimiento.insert(0, resultado[4].strftime("%d/%m/%Y"))
            self.entry_correo2.delete(0, "end"); self.entry_correo2.insert(0, resultado[5])
            self.entry_celular.delete(0, "end"); self.entry_celular.insert(0, resultado[6])
            self.entry_horario.delete(0, "end"); self.entry_horario.insert(0, resultado[7])
            self.entry_area.delete(0, "end"); self.entry_area.insert(0, resultado[8])
        else:
            CTkMessagebox(title="Error", message="No se encontró ningún empleado", icon="warning")

    def guardar_cambio_empleado(self):
        Nombre = self.entry_nombre.get()
        Paterno = self.entry_paterno.get()
        Materno = self.entry_materno.get()
        Nacimiento = self.entry_nacimiento.get()
        Correo = self.entry_correo2.get()
        Celular = self.entry_celular.get()
        Horario = self.entry_horario.get()
        Area = self.entry_area.get()
        if Nombre == "" or Paterno == "" or Materno == "" or Nacimiento == "" or Correo == "" or Celular == "" or Horario == "" or Area == "":
            CTkMessagebox(title="Error", message="Faltan campos obligatorios", icon="warning")
        else:
            conexion = obtener_conexion()
            cursor = conexion.cursor()
            Fecha = datetime.strptime(Nacimiento, "%d/%m/%Y").strftime("%Y-%m-%d")
            cursor.execute("""
                UPDATE Empleados SET Nombres=%s, Apellido_Paterno=%s, Apellido_Materno=%s,
                Fecha_Nacimiento=%s, Correo=%s, Celular=%s, Horario=%s, Area=%s WHERE ID=%s
            """, (Nombre, Paterno, Materno, Fecha, Correo, Celular, Horario, Area, self.resultado_actual[0]))
            conexion.commit(); cursor.close(); conexion.close()
            CTkMessagebox(title="Éxito", message="Empleado modificado correctamente :)", icon="check")
            self.abrir_cambios()

    def cambio_proveedores(self):                                                            #SE CREA EL MÉTODO PARA CAMBIO DE PROVEEDORES
        self.limpiar_frame()
        self.label_cambio = ctk.CTkLabel(self.frame, text="Cambio de Proveedores",
                                text_color="#5C3317", font=("Arial Black", 50))
        self.label_cambio.pack(pady=(50, 0))

        self.frame_columnas = ctk.CTkFrame(self.frame, fg_color="#F5E6C8")
        self.frame_columnas.pack(pady=(20,0))

        self.frame_busqueda = ctk.CTkFrame(self.frame_columnas, fg_color="#F5E6C8")         #COLUMNA IZQUIERDA — BÚSQUEDA
        self.frame_busqueda.pack(side="left", padx=(0,40))
        ctk.CTkLabel(self.frame_busqueda, text="Buscar por:",
                    text_color="#5C3317", font=("Arial", 15)).pack(pady=(0,10))
        self.entry_bcliente = ctk.CTkEntry(self.frame_busqueda, placeholder_text="ID",
                                        width=280, **self.estilo_entry)
        self.entry_bcliente.pack(pady=(10,0))
        self.entry_brfc = ctk.CTkEntry(self.frame_busqueda, placeholder_text="RFC",
                                        width=280, **self.estilo_entry)
        self.entry_brfc.pack(pady=(10,0))
        self.btn_Buscar = ctk.CTkButton(self.frame_busqueda, text="Buscar",
                                **self.estilo, command=self.buscar_cambio_proveedor)
        self.btn_Buscar.pack(pady=(20,0))

        self.frame_edicion = ctk.CTkFrame(self.frame_columnas, fg_color="#F5E6C8")          #COLUMNA DERECHA — CAMPOS EDITABLES
        self.frame_edicion.pack(side="left")
        ctk.CTkLabel(self.frame_edicion, text="Editar datos:",
                    text_color="#5C3317", font=("Arial", 15)).pack(pady=(0,10))
        self.entry_nombre = ctk.CTkEntry(self.frame_edicion, placeholder_text="Nombre",
                                        width=280, **self.estilo_entry)
        self.entry_nombre.pack(pady=(10,0))
        self.entry_rfc = ctk.CTkEntry(self.frame_edicion, placeholder_text="RFC",
                                        width=280, **self.estilo_entry)
        self.entry_rfc.pack(pady=(10,0))
        self.entry_telefono = ctk.CTkEntry(self.frame_edicion, placeholder_text="Teléfono",
                                        width=280, **self.estilo_entry)
        self.entry_telefono.pack(pady=(10,0))
        self.entry_domicilio = ctk.CTkEntry(self.frame_edicion, placeholder_text="Domicilio",
                                        width=280, **self.estilo_entry)
        self.entry_domicilio.pack(pady=(10,0))
        self.combo_credito = ctk.CTkComboBox(self.frame_edicion, values=["Sí", "No"],
                                        width=280, **self.estilo_combo)
        self.combo_credito.pack(pady=(10,0))

        self.frame_botones = ctk.CTkFrame(self.frame, fg_color="#F5E6C8")
        self.frame_botones.pack(pady=(20,0))
        self.btn_regresar = ctk.CTkButton(self.frame_botones, text="← Regresar",
                                **self.estilo, command=self.abrir_cambios)                   #REGRESA AL MENÚ DE CAMBIOS
        self.btn_regresar.pack(side="left", padx=(0,10))
        self.btn_guardar_cambio = ctk.CTkButton(self.frame_botones, text="Guardar Cambios",
                                **self.estilo, command=self.guardar_cambio_proveedor)
        self.btn_guardar_cambio.pack(side="left")

    def buscar_cambio_proveedor(self):
        ID = self.entry_bcliente.get()
        RFC = self.entry_brfc.get()
        if ID == "" and RFC == "":
            CTkMessagebox(title="Error", message="Ingresa al menos un criterio de búsqueda", icon="warning")
            return
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("""
            SELECT ID, Nombre, RFC, Telefono, Domicilio, Proveedor_Credito
            FROM Proveedores WHERE (%s = '' OR ID = %s) AND (%s = '' OR RFC = %s)
        """, (ID, ID, RFC, RFC))
        resultado = cursor.fetchone()
        cursor.close()
        conexion.close()
        if resultado:
            self.resultado_actual = resultado
            self.entry_nombre.delete(0, "end"); self.entry_nombre.insert(0, resultado[1])
            self.entry_rfc.delete(0, "end"); self.entry_rfc.insert(0, resultado[2])
            self.entry_telefono.delete(0, "end"); self.entry_telefono.insert(0, resultado[3])
            self.entry_domicilio.delete(0, "end"); self.entry_domicilio.insert(0, resultado[4])
            self.combo_credito.set("Sí" if resultado[5] else "No")
        else:
            CTkMessagebox(title="Error", message="No se encontró ningún proveedor", icon="warning")

    def guardar_cambio_proveedor(self):
        Nombre = self.entry_nombre.get()
        RFC = self.entry_rfc.get()
        Telefono = self.entry_telefono.get()
        Domicilio = self.entry_domicilio.get()
        Credito = True if self.combo_credito.get() == "Sí" else False
        if Nombre == "" or RFC == "" or Telefono == "" or Domicilio == "":
            CTkMessagebox(title="Error", message="Faltan campos obligatorios", icon="warning")
        else:
            conexion = obtener_conexion()
            cursor = conexion.cursor()
            cursor.execute("""
                UPDATE Proveedores SET Nombre=%s, RFC=%s, Telefono=%s, Domicilio=%s, Proveedor_Credito=%s WHERE ID=%s
            """, (Nombre, RFC, Telefono, Domicilio, Credito, self.resultado_actual[0]))
            conexion.commit(); cursor.close(); conexion.close()
            CTkMessagebox(title="Éxito", message="Proveedor modificado correctamente :)", icon="check")
            self.abrir_cambios()

    def cambio_bebidas(self):                                                                #SE CREA EL MÉTODO PARA CAMBIO DE BEBIDAS
        self.limpiar_frame()
        self.label_cambio = ctk.CTkLabel(self.frame, text="Cambio de Bebidas",
                                text_color="#5C3317", font=("Arial Black", 50))
        self.label_cambio.pack(pady=(50, 0))

        self.frame_columnas = ctk.CTkFrame(self.frame, fg_color="#F5E6C8")
        self.frame_columnas.pack(pady=(20,0))

        self.frame_busqueda = ctk.CTkFrame(self.frame_columnas, fg_color="#F5E6C8")         #COLUMNA IZQUIERDA — BÚSQUEDA
        self.frame_busqueda.pack(side="left", padx=(0,40))
        ctk.CTkLabel(self.frame_busqueda, text="Buscar por:",
                    text_color="#5C3317", font=("Arial", 15)).pack(pady=(0,10))
        self.entry_bcliente = ctk.CTkEntry(self.frame_busqueda, placeholder_text="ID",
                                        width=280, **self.estilo_entry)
        self.entry_bcliente.pack(pady=(10,0))
        self.entry_bnombre = ctk.CTkEntry(self.frame_busqueda, placeholder_text="Nombre",
                                        width=280, **self.estilo_entry)
        self.entry_bnombre.pack(pady=(10,0))
        self.btn_Buscar = ctk.CTkButton(self.frame_busqueda, text="Buscar",
                                **self.estilo, command=self.buscar_cambio_bebida)
        self.btn_Buscar.pack(pady=(20,0))

        self.frame_edicion = ctk.CTkFrame(self.frame_columnas, fg_color="#F5E6C8")          #COLUMNA DERECHA — CAMPOS EDITABLES
        self.frame_edicion.pack(side="left")
        ctk.CTkLabel(self.frame_edicion, text="Editar datos:",
                    text_color="#5C3317", font=("Arial", 15)).pack(pady=(0,10))
        self.entry_nombre = ctk.CTkEntry(self.frame_edicion, placeholder_text="Nombre",
                                        width=280, **self.estilo_entry)
        self.entry_nombre.pack(pady=(10,0))
        self.combo_categoria = ctk.CTkComboBox(self.frame_edicion,
                                        values=["Caliente", "Fría", "Frappeada"],
                                        width=280, **self.estilo_combo)
        self.combo_categoria.pack(pady=(10,0))
        self.entry_precio = ctk.CTkEntry(self.frame_edicion, placeholder_text="Precio",
                                        width=280, **self.estilo_entry)
        self.entry_precio.pack(pady=(10,0))

        self.frame_botones = ctk.CTkFrame(self.frame, fg_color="#F5E6C8")
        self.frame_botones.pack(pady=(20,0))
        self.btn_regresar = ctk.CTkButton(self.frame_botones, text="← Regresar",
                                **self.estilo, command=self.abrir_cambios)                   #REGRESA AL MENÚ DE CAMBIOS
        self.btn_regresar.pack(side="left", padx=(0,10))
        self.btn_guardar_cambio = ctk.CTkButton(self.frame_botones, text="Guardar Cambios",
                                **self.estilo, command=self.guardar_cambio_bebida)
        self.btn_guardar_cambio.pack(side="left")

    def buscar_cambio_bebida(self):
        ID = self.entry_bcliente.get()
        Nombre = self.entry_bnombre.get()
        if ID == "" and Nombre == "":
            CTkMessagebox(title="Error", message="Ingresa al menos un criterio de búsqueda", icon="warning")
            return
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("""
            SELECT ID, Nombre, Categoria, Precio FROM Bebidas
            WHERE (%s = '' OR ID = %s) AND (%s = '' OR Nombre = %s)
        """, (ID, ID, Nombre, Nombre))
        resultado = cursor.fetchone()
        cursor.close()
        conexion.close()
        if resultado:
            self.resultado_actual = resultado
            self.entry_nombre.delete(0, "end"); self.entry_nombre.insert(0, resultado[1])
            self.combo_categoria.set(resultado[2])
            self.entry_precio.delete(0, "end"); self.entry_precio.insert(0, resultado[3])
        else:
            CTkMessagebox(title="Error", message="No se encontró ninguna bebida", icon="warning")

    def guardar_cambio_bebida(self):
        Nombre = self.entry_nombre.get()
        Categoria = self.combo_categoria.get()
        Precio = self.entry_precio.get()
        if Nombre == "" or Precio == "":
            CTkMessagebox(title="Error", message="Faltan campos obligatorios", icon="warning")
        else:
            conexion = obtener_conexion()
            cursor = conexion.cursor()
            cursor.execute("""
                UPDATE Bebidas SET Nombre=%s, Categoria=%s, Precio=%s WHERE ID=%s
            """, (Nombre, Categoria, float(Precio), self.resultado_actual[0]))
            conexion.commit(); cursor.close(); conexion.close()
            CTkMessagebox(title="Éxito", message="Bebida modificada correctamente :)", icon="check")
            self.abrir_cambios()

    def cambio_alimentos(self):                                                              #SE CREA EL MÉTODO PARA CAMBIO DE ALIMENTOS
        self.limpiar_frame()
        self.label_cambio = ctk.CTkLabel(self.frame, text="Cambio de Alimentos",
                                text_color="#5C3317", font=("Arial Black", 50))
        self.label_cambio.pack(pady=(50, 0))

        self.frame_columnas = ctk.CTkFrame(self.frame, fg_color="#F5E6C8")
        self.frame_columnas.pack(pady=(20,0))

        self.frame_busqueda = ctk.CTkFrame(self.frame_columnas, fg_color="#F5E6C8")         #COLUMNA IZQUIERDA — BÚSQUEDA
        self.frame_busqueda.pack(side="left", padx=(0,40))
        ctk.CTkLabel(self.frame_busqueda, text="Buscar por:",
                    text_color="#5C3317", font=("Arial", 15)).pack(pady=(0,10))
        self.entry_bcliente = ctk.CTkEntry(self.frame_busqueda, placeholder_text="ID",
                                        width=280, **self.estilo_entry)
        self.entry_bcliente.pack(pady=(10,0))
        self.entry_bnombre = ctk.CTkEntry(self.frame_busqueda, placeholder_text="Nombre",
                                        width=280, **self.estilo_entry)
        self.entry_bnombre.pack(pady=(10,0))
        self.btn_Buscar = ctk.CTkButton(self.frame_busqueda, text="Buscar",
                                **self.estilo, command=self.buscar_cambio_alimento)
        self.btn_Buscar.pack(pady=(20,0))

        self.frame_edicion = ctk.CTkFrame(self.frame_columnas, fg_color="#F5E6C8")          #COLUMNA DERECHA — CAMPOS EDITABLES
        self.frame_edicion.pack(side="left")
        ctk.CTkLabel(self.frame_edicion, text="Editar datos:",
                    text_color="#5C3317", font=("Arial", 15)).pack(pady=(0,10))
        self.entry_nombre = ctk.CTkEntry(self.frame_edicion, placeholder_text="Nombre",
                                        width=280, **self.estilo_entry)
        self.entry_nombre.pack(pady=(10,0))
        self.combo_categoria = ctk.CTkComboBox(self.frame_edicion,
                                        values=["Dulce", "Salado"],
                                        width=280, **self.estilo_combo)
        self.combo_categoria.pack(pady=(10,0))
        self.entry_precio = ctk.CTkEntry(self.frame_edicion, placeholder_text="Precio",
                                        width=280, **self.estilo_entry)
        self.entry_precio.pack(pady=(10,0))

        self.frame_botones = ctk.CTkFrame(self.frame, fg_color="#F5E6C8")
        self.frame_botones.pack(pady=(20,0))
        self.btn_regresar = ctk.CTkButton(self.frame_botones, text="← Regresar",
                                **self.estilo, command=self.abrir_cambios)                   #REGRESA AL MENÚ DE CAMBIOS
        self.btn_regresar.pack(side="left", padx=(0,10))
        self.btn_guardar_cambio = ctk.CTkButton(self.frame_botones, text="Guardar Cambios",
                                **self.estilo, command=self.guardar_cambio_alimento)
        self.btn_guardar_cambio.pack(side="left")

    def buscar_cambio_alimento(self):
        ID = self.entry_bcliente.get()
        Nombre = self.entry_bnombre.get()
        if ID == "" and Nombre == "":
            CTkMessagebox(title="Error", message="Ingresa al menos un criterio de búsqueda", icon="warning")
            return
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("""
            SELECT ID, Nombre, Categoria, Precio FROM Alimentos
            WHERE (%s = '' OR ID = %s) AND (%s = '' OR Nombre = %s)
        """, (ID, ID, Nombre, Nombre))
        resultado = cursor.fetchone()
        cursor.close()
        conexion.close()
        if resultado:
            self.resultado_actual = resultado
            self.entry_nombre.delete(0, "end"); self.entry_nombre.insert(0, resultado[1])
            self.combo_categoria.set(resultado[2])
            self.entry_precio.delete(0, "end"); self.entry_precio.insert(0, resultado[3])
        else:
            CTkMessagebox(title="Error", message="No se encontró ningún alimento", icon="warning")

    def guardar_cambio_alimento(self):
        Nombre = self.entry_nombre.get()
        Categoria = self.combo_categoria.get()
        Precio = self.entry_precio.get()
        if Nombre == "" or Precio == "":
            CTkMessagebox(title="Error", message="Faltan campos obligatorios", icon="warning")
        else:
            conexion = obtener_conexion()
            cursor = conexion.cursor()
            cursor.execute("""
                UPDATE Alimentos SET Nombre=%s, Categoria=%s, Precio=%s WHERE ID=%s
            """, (Nombre, Categoria, float(Precio), self.resultado_actual[0]))
            conexion.commit(); cursor.close(); conexion.close()
            CTkMessagebox(title="Éxito", message="Alimento modificado correctamente :)", icon="check")
            self.abrir_cambios()

    def cambio_ingredientes(self):                                                           #SE CREA EL MÉTODO PARA CAMBIO DE INGREDIENTES
        self.limpiar_frame()
        self.label_cambio = ctk.CTkLabel(self.frame, text="Cambio de Ingredientes",
                                text_color="#5C3317", font=("Arial Black", 50))
        self.label_cambio.pack(pady=(50, 0))

        self.frame_columnas = ctk.CTkFrame(self.frame, fg_color="#F5E6C8")
        self.frame_columnas.pack(pady=(20,0))

        self.frame_busqueda = ctk.CTkFrame(self.frame_columnas, fg_color="#F5E6C8")         #COLUMNA IZQUIERDA — BÚSQUEDA
        self.frame_busqueda.pack(side="left", padx=(0,40))
        ctk.CTkLabel(self.frame_busqueda, text="Buscar por:",
                    text_color="#5C3317", font=("Arial", 15)).pack(pady=(0,10))
        self.entry_bcliente = ctk.CTkEntry(self.frame_busqueda, placeholder_text="ID",
                                        width=280, **self.estilo_entry)
        self.entry_bcliente.pack(pady=(10,0))
        self.entry_bnombre = ctk.CTkEntry(self.frame_busqueda, placeholder_text="Nombre",
                                        width=280, **self.estilo_entry)
        self.entry_bnombre.pack(pady=(10,0))
        self.btn_Buscar = ctk.CTkButton(self.frame_busqueda, text="Buscar",
                                **self.estilo, command=self.buscar_cambio_ingrediente)
        self.btn_Buscar.pack(pady=(20,0))

        self.frame_edicion = ctk.CTkFrame(self.frame_columnas, fg_color="#F5E6C8")          #COLUMNA DERECHA — CAMPOS EDITABLES
        self.frame_edicion.pack(side="left")
        ctk.CTkLabel(self.frame_edicion, text="Editar datos:",
                    text_color="#5C3317", font=("Arial", 15)).pack(pady=(0,10))
        self.entry_nombre = ctk.CTkEntry(self.frame_edicion, placeholder_text="Nombre",
                                        width=280, **self.estilo_entry)
        self.entry_nombre.pack(pady=(10,0))
        self.entry_categoria = ctk.CTkEntry(self.frame_edicion, placeholder_text="Categoría",
                                        width=280, **self.estilo_entry)
        self.entry_categoria.pack(pady=(10,0))
        self.entry_cantidad = ctk.CTkEntry(self.frame_edicion, placeholder_text="Cantidad",
                                        width=280, **self.estilo_entry)
        self.entry_cantidad.pack(pady=(10,0))
        self.combo_unidad = ctk.CTkComboBox(self.frame_edicion,
                                        values=["kg", "gr", "lt", "ml", "piezas"],
                                        width=280, **self.estilo_combo)
        self.combo_unidad.pack(pady=(10,0))

        self.frame_botones = ctk.CTkFrame(self.frame, fg_color="#F5E6C8")
        self.frame_botones.pack(pady=(20,0))
        self.btn_regresar = ctk.CTkButton(self.frame_botones, text="← Regresar",
                                **self.estilo, command=self.abrir_cambios)                   #REGRESA AL MENÚ DE CAMBIOS
        self.btn_regresar.pack(side="left", padx=(0,10))
        self.btn_guardar_cambio = ctk.CTkButton(self.frame_botones, text="Guardar Cambios",
                                **self.estilo, command=self.guardar_cambio_ingrediente)
        self.btn_guardar_cambio.pack(side="left")

    def buscar_cambio_ingrediente(self):
        ID = self.entry_bcliente.get()
        Nombre = self.entry_bnombre.get()
        if ID == "" and Nombre == "":
            CTkMessagebox(title="Error", message="Ingresa al menos un criterio de búsqueda", icon="warning")
            return
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("""
            SELECT ID, Nombre, Categoria, Cantidad, Unidad FROM Ingredientes
            WHERE (%s = '' OR ID = %s) AND (%s = '' OR Nombre = %s)
        """, (ID, ID, Nombre, Nombre))
        resultado = cursor.fetchone()
        cursor.close()
        conexion.close()
        if resultado:
            self.resultado_actual = resultado
            self.entry_nombre.delete(0, "end"); self.entry_nombre.insert(0, resultado[1])
            self.entry_categoria.delete(0, "end"); self.entry_categoria.insert(0, resultado[2])
            self.entry_cantidad.delete(0, "end"); self.entry_cantidad.insert(0, resultado[3])
            self.combo_unidad.set(resultado[4])
        else:
            CTkMessagebox(title="Error", message="No se encontró ningún ingrediente", icon="warning")

    def guardar_cambio_ingrediente(self):
        Nombre = self.entry_nombre.get()
        Categoria = self.entry_categoria.get()
        Cantidad = self.entry_cantidad.get()
        Unidad = self.combo_unidad.get()
        if Nombre == "" or Categoria == "" or Cantidad == "":
            CTkMessagebox(title="Error", message="Faltan campos obligatorios", icon="warning")
        else:
            conexion = obtener_conexion()
            cursor = conexion.cursor()
            cursor.execute("""
                UPDATE Ingredientes SET Nombre=%s, Categoria=%s, Cantidad=%s, Unidad=%s WHERE ID=%s
            """, (Nombre, Categoria, float(Cantidad), Unidad, self.resultado_actual[0]))
            conexion.commit(); cursor.close(); conexion.close()
            CTkMessagebox(title="Éxito", message="Ingrediente modificado correctamente :)", icon="check")
            self.abrir_cambios()

    def cambio_sabores(self):                                                                #SE CREA EL MÉTODO PARA CAMBIO DE SABORES
        self.limpiar_frame()
        self.label_cambio = ctk.CTkLabel(self.frame, text="Cambio de Sabores",
                                text_color="#5C3317", font=("Arial Black", 50))
        self.label_cambio.pack(pady=(50, 0))

        self.frame_columnas = ctk.CTkFrame(self.frame, fg_color="#F5E6C8")
        self.frame_columnas.pack(pady=(20,0))

        self.frame_busqueda = ctk.CTkFrame(self.frame_columnas, fg_color="#F5E6C8")         #COLUMNA IZQUIERDA — BÚSQUEDA
        self.frame_busqueda.pack(side="left", padx=(0,40))
        ctk.CTkLabel(self.frame_busqueda, text="Buscar por:",
                    text_color="#5C3317", font=("Arial", 15)).pack(pady=(0,10))
        self.entry_bcliente = ctk.CTkEntry(self.frame_busqueda, placeholder_text="ID",
                                        width=280, **self.estilo_entry)
        self.entry_bcliente.pack(pady=(10,0))
        self.entry_bnombre = ctk.CTkEntry(self.frame_busqueda, placeholder_text="Nombre",
                                        width=280, **self.estilo_entry)
        self.entry_bnombre.pack(pady=(10,0))
        self.btn_Buscar = ctk.CTkButton(self.frame_busqueda, text="Buscar",
                                **self.estilo, command=self.buscar_cambio_sabor)
        self.btn_Buscar.pack(pady=(20,0))

        self.frame_edicion = ctk.CTkFrame(self.frame_columnas, fg_color="#F5E6C8")          #COLUMNA DERECHA — CAMPOS EDITABLES
        self.frame_edicion.pack(side="left")
        ctk.CTkLabel(self.frame_edicion, text="Editar datos:",
                    text_color="#5C3317", font=("Arial", 15)).pack(pady=(0,10))
        self.entry_nombre = ctk.CTkEntry(self.frame_edicion, placeholder_text="Nombre",
                                        width=280, **self.estilo_entry)
        self.entry_nombre.pack(pady=(10,0))

        self.frame_botones = ctk.CTkFrame(self.frame, fg_color="#F5E6C8")
        self.frame_botones.pack(pady=(20,0))
        self.btn_regresar = ctk.CTkButton(self.frame_botones, text="← Regresar",
                                **self.estilo, command=self.abrir_cambios)                   #REGRESA AL MENÚ DE CAMBIOS
        self.btn_regresar.pack(side="left", padx=(0,10))
        self.btn_guardar_cambio = ctk.CTkButton(self.frame_botones, text="Guardar Cambios",
                                **self.estilo, command=self.guardar_cambio_sabor)
        self.btn_guardar_cambio.pack(side="left")

    def buscar_cambio_sabor(self):
        ID = self.entry_bcliente.get()
        Nombre = self.entry_bnombre.get()
        if ID == "" and Nombre == "":
            CTkMessagebox(title="Error", message="Ingresa al menos un criterio de búsqueda", icon="warning")
            return
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("""
            SELECT ID, Nombre FROM Sabores
            WHERE (%s = '' OR ID = %s) AND (%s = '' OR Nombre = %s)
        """, (ID, ID, Nombre, Nombre))
        resultado = cursor.fetchone()
        cursor.close()
        conexion.close()
        if resultado:
            self.resultado_actual = resultado
            self.entry_nombre.delete(0, "end"); self.entry_nombre.insert(0, resultado[1])
        else:
            CTkMessagebox(title="Error", message="No se encontró ningún sabor", icon="warning")

    def guardar_cambio_sabor(self):
        Nombre = self.entry_nombre.get()
        if Nombre == "":
            CTkMessagebox(title="Error", message="Faltan campos obligatorios", icon="warning")
        else:
            conexion = obtener_conexion()
            cursor = conexion.cursor()
            cursor.execute("UPDATE Sabores SET Nombre=%s WHERE ID=%s",
                         (Nombre, self.resultado_actual[0]))
            conexion.commit(); cursor.close(); conexion.close()
            CTkMessagebox(title="Éxito", message="Sabor modificado correctamente :)", icon="check")
            self.abrir_cambios()

    def cambio_insumos(self):                                                                #SE CREA EL MÉTODO PARA CAMBIO DE INSUMOS
        self.limpiar_frame()
        self.label_cambio = ctk.CTkLabel(self.frame, text="Cambio de Insumos",
                                text_color="#5C3317", font=("Arial Black", 50))
        self.label_cambio.pack(pady=(50, 0))

        self.frame_columnas = ctk.CTkFrame(self.frame, fg_color="#F5E6C8")
        self.frame_columnas.pack(pady=(20,0))

        self.frame_busqueda = ctk.CTkFrame(self.frame_columnas, fg_color="#F5E6C8")         #COLUMNA IZQUIERDA — BÚSQUEDA
        self.frame_busqueda.pack(side="left", padx=(0,40))
        ctk.CTkLabel(self.frame_busqueda, text="Buscar por:",
                    text_color="#5C3317", font=("Arial", 15)).pack(pady=(0,10))
        self.entry_bcliente = ctk.CTkEntry(self.frame_busqueda, placeholder_text="ID",
                                        width=280, **self.estilo_entry)
        self.entry_bcliente.pack(pady=(10,0))
        self.entry_btipo = ctk.CTkEntry(self.frame_busqueda, placeholder_text="Tipo",
                                        width=280, **self.estilo_entry)
        self.entry_btipo.pack(pady=(10,0))
        self.btn_Buscar = ctk.CTkButton(self.frame_busqueda, text="Buscar",
                                **self.estilo, command=self.buscar_cambio_insumo)
        self.btn_Buscar.pack(pady=(20,0))

        self.frame_edicion = ctk.CTkFrame(self.frame_columnas, fg_color="#F5E6C8")          #COLUMNA DERECHA — CAMPOS EDITABLES
        self.frame_edicion.pack(side="left")
        ctk.CTkLabel(self.frame_edicion, text="Editar datos:",
                    text_color="#5C3317", font=("Arial", 15)).pack(pady=(0,10))
        self.combo_tipo = ctk.CTkComboBox(self.frame_edicion,
                                        values=["Ingrediente", "Bebida", "Alimento"],
                                        width=280, **self.estilo_combo)
        self.combo_tipo.pack(pady=(10,0))
        self.entry_cantidad = ctk.CTkEntry(self.frame_edicion, placeholder_text="Cantidad",
                                        width=280, **self.estilo_entry)
        self.entry_cantidad.pack(pady=(10,0))
        self.entry_fecha = ctk.CTkEntry(self.frame_edicion, placeholder_text="Fecha Pedido (DD/MM/AAAA)",
                                        width=280, **self.estilo_entry)
        self.entry_fecha.pack(pady=(10,0))
        self.combo_estado = ctk.CTkComboBox(self.frame_edicion,
                                        values=["Pendiente", "Surtido", "Cancelado"],
                                        width=280, **self.estilo_combo)
        self.combo_estado.pack(pady=(10,0))

        self.frame_botones = ctk.CTkFrame(self.frame, fg_color="#F5E6C8")
        self.frame_botones.pack(pady=(20,0))
        self.btn_regresar = ctk.CTkButton(self.frame_botones, text="← Regresar",
                                **self.estilo, command=self.abrir_cambios)                   #REGRESA AL MENÚ DE CAMBIOS
        self.btn_regresar.pack(side="left", padx=(0,10))
        self.btn_guardar_cambio = ctk.CTkButton(self.frame_botones, text="Guardar Cambios",
                                **self.estilo, command=self.guardar_cambio_insumo)
        self.btn_guardar_cambio.pack(side="left")

    def buscar_cambio_insumo(self):
        ID = self.entry_bcliente.get()
        Tipo = self.entry_btipo.get()
        if ID == "" and Tipo == "":
            CTkMessagebox(title="Error", message="Ingresa al menos un criterio de búsqueda", icon="warning")
            return
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("""
            SELECT ID, Tipo, Cantidad, Fecha_Pedido, Estado FROM Insumos
            WHERE (%s = '' OR ID = %s) AND (%s = '' OR Tipo = %s)
        """, (ID, ID, Tipo, Tipo))
        resultado = cursor.fetchone()
        cursor.close()
        conexion.close()
        if resultado:
            self.resultado_actual = resultado
            self.combo_tipo.set(resultado[1])
            self.entry_cantidad.delete(0, "end"); self.entry_cantidad.insert(0, resultado[2])
            self.entry_fecha.delete(0, "end"); self.entry_fecha.insert(0, resultado[3].strftime("%d/%m/%Y"))
            self.combo_estado.set(resultado[4])
        else:
            CTkMessagebox(title="Error", message="No se encontró ningún insumo", icon="warning")

    def guardar_cambio_insumo(self):
        Tipo = self.combo_tipo.get()
        Cantidad = self.entry_cantidad.get()
        Fecha = self.entry_fecha.get()
        Estado = self.combo_estado.get()
        if Cantidad == "" or Fecha == "":
            CTkMessagebox(title="Error", message="Faltan campos obligatorios", icon="warning")
        else:
            conexion = obtener_conexion()
            cursor = conexion.cursor()
            Fecha_convertida = datetime.strptime(Fecha, "%d/%m/%Y").strftime("%Y-%m-%d")
            cursor.execute("""
                UPDATE Insumos SET Tipo=%s, Cantidad=%s, Fecha_Pedido=%s, Estado=%s WHERE ID=%s
            """, (Tipo, float(Cantidad), Fecha_convertida, Estado, self.resultado_actual[0]))
            conexion.commit(); cursor.close(); conexion.close()
            CTkMessagebox(title="Éxito", message="Insumo modificado correctamente :)", icon="check")
            self.abrir_cambios()
