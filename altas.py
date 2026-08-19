import customtkinter as ctk                                                                  #IMPORT TE REQUIRED LIBRARIES
from conexion import obtener_conexion
from datetime import datetime
from CTkMessagebox import CTkMessagebox


class AltasMixin:                                                                            #CREATE THE MIXIN CLASS

    def abrir_altas(self):                                                                   #DISPLAY THE MENU TO CREATE
        self.limpiar_frame()

        self.label_tablas = ctk.CTkLabel(self.frame,
                                text="Tablas",
                                text_color="#5C3317",
                                font=("Arial Black", 50))
        self.label_tablas.pack(pady=(80, 0))

        self.btn_Clientes = ctk.CTkButton(self.frame,
                               text="Clientes",
                               **self.estilo,
                               command=self.alta_clientes)
        self.btn_Clientes.pack(pady=(20,0))

        self.btn_Empleados = ctk.CTkButton(self.frame,
                               text="Empleados",
                               **self.estilo,
                               command=self.alta_empleados)
        self.btn_Empleados.pack(pady=(20,0))

        self.btn_Proveedores = ctk.CTkButton(self.frame,
                               text="Proveedores",
                               **self.estilo,
                               command=self.alta_proveedores)
        self.btn_Proveedores.pack(pady=(20,0))

        self.btn_Bebidas = ctk.CTkButton(self.frame,
                               text="Bebidas",
                               **self.estilo,
                               command=self.alta_bebidas)
        self.btn_Bebidas.pack(pady=(20,0))

        self.btn_Alimentos = ctk.CTkButton(self.frame,
                               text="Alimentos",
                               **self.estilo,
                               command=self.alta_alimentos)
        self.btn_Alimentos.pack(pady=(20,0))

        self.btn_Ingredientes = ctk.CTkButton(self.frame,
                               text="Ingredientes",
                               **self.estilo,
                               command=self.alta_ingredientes)
        self.btn_Ingredientes.pack(pady=(20,0))

        self.btn_Sabores = ctk.CTkButton(self.frame,
                               text="Sabores",
                               **self.estilo,
                               command=self.alta_sabores)
        self.btn_Sabores.pack(pady=(20,0))

        self.btn_Insumos = ctk.CTkButton(self.frame,
                               text="Insumos",
                               **self.estilo,
                               command=self.alta_insumos)
        self.btn_Insumos.pack(pady=(20,0))

        self.btn_regresar = ctk.CTkButton(self.frame,
                                   text="← Regresar",
                                   **self.estilo,
                                   command=self.abrir_menu)                                  #RETURN TO THE MAIN MENU
        self.btn_regresar.pack(pady=(20,0))

    def alta_clientes(self):                                                                 #CREATE THE METHOD "alta_clientes"
        self.limpiar_frame()

        self.label_alta = ctk.CTkLabel(self.frame,
                                    text="Alta de Clientes",
                                    text_color="#5C3317",
                                    font=("Arial Black", 50))
        self.label_alta.pack(pady=(190, 0))

        self.entry_nombre = ctk.CTkEntry(self.frame,
                                        placeholder_text="Nombres",
                                        width=280,
                                        **self.estilo_entry)
        self.entry_nombre.pack(pady=(20,0))

        self.entry_paterno = ctk.CTkEntry(self.frame,
                                        placeholder_text="Apellido Paterno",
                                        width=280,
                                        **self.estilo_entry)
        self.entry_paterno.pack(pady=(20,0))

        self.entry_materno = ctk.CTkEntry(self.frame,
                                        placeholder_text="Apellido Materno",
                                        width=280,
                                        **self.estilo_entry)
        self.entry_materno.pack(pady=(20,0))

        self.entry_nacimiento = ctk.CTkEntry(self.frame,
                                        placeholder_text="Fecha de Nacimiento (DD/MM/AAAA)",
                                        width=280,
                                        **self.estilo_entry)
        self.entry_nacimiento.pack(pady=(20,0))

        self.entry_correo = ctk.CTkEntry(self.frame,
                                        placeholder_text="Correo",
                                        width=280,
                                        **self.estilo_entry)
        self.entry_correo.pack(pady=(20,0))

        self.entry_celular = ctk.CTkEntry(self.frame,
                                        placeholder_text="Celular",
                                        width=280,
                                        **self.estilo_entry)
        self.entry_celular.pack(pady=(20,0))

        self.frame_botones = ctk.CTkFrame(self.frame, fg_color="#F5E6C8")
        self.frame_botones.pack(pady=(20,0))

        self.btn_regresar = ctk.CTkButton(self.frame_botones,
                                   text="← Regresar",
                                   **self.estilo,
                                   command=self.abrir_altas)                                 #RETURN TO ALTAS MENU
        self.btn_regresar.pack(side="left", padx=(0,10))

        self.btn_Guardado = ctk.CTkButton(self.frame_botones,
                                   text="Guardar",
                                   **self.estilo,
                                   command=self.guardar_cliente)
        self.btn_Guardado.pack(side="left")

    def guardar_cliente(self):                                                               #DISPLAY TO SAVE A CLIENT
        Nombre = self.entry_nombre.get()                                                     #CREATE THE VARIABLES TO SAVE THE INFORMATION
        Paterno = self.entry_paterno.get()
        Materno = self.entry_materno.get()
        Nacimiento = self.entry_nacimiento.get()
        Correo = self.entry_correo.get()
        Celular = self.entry_celular.get()

        if Nombre == "" or Paterno == "" or Materno == "" or Nacimiento == "" or Correo == "" or Celular == "":    #VERIFY TO ALL HAVE A TEXT
            CTkMessagebox(title="Error", message="Faltan campos obligatorios", icon="warning")
        else:
            conexion = obtener_conexion()
            cursor = conexion.cursor()

            cursor.execute("SELECT ID FROM Clientes WHERE Correo = %s", (Correo,))           #VERIFY THE E-MAIL IF DON'T HAVE ANOTHER ONE
            if cursor.fetchone():
                CTkMessagebox(title="Error", message="El correo ya está registrado", icon="warning")
            else:
                Fecha = datetime.strptime(Nacimiento, "%d/%m/%Y").strftime("%Y-%m-%d")       #TRANSFORM THE DATE A ONE FORM TO MYSQL ACCEPTED
                cursor.execute("""
                               INSERT INTO Clientes (Nombres, Apellido_Paterno, Apellido_Materno, Fecha_Nacimiento, Correo, Celular)
                               VALUES (%s, %s, %s, %s, %s, %s)
                """, (Nombre, Paterno, Materno, Fecha, Correo, Celular))                     #SAVE THE INFORMATION IN THE CORRESPONDING FIELD
                conexion.commit()
                CTkMessagebox(title="Éxito", message="Cliente Guardado Correctamente :)", icon="check")

            cursor.close()
            conexion.close()

    def alta_empleados(self):                                                                #CREATE THE METHOD "alta_empleados"
        self.limpiar_frame()

        self.label_alta = ctk.CTkLabel(self.frame,
                                    text="Alta de Empleados",
                                    text_color="#5C3317",
                                    font=("Arial Black", 50))
        self.label_alta.pack(pady=(120, 0))

        self.entry_nombre = ctk.CTkEntry(self.frame,                                         #CREATE A ENTRY WITH A TEXTO BOX
                                        placeholder_text="Nombres",                          #DEFINED THE TEXTO INTO THE BOX
                                        width=280,
                                        **self.estilo_entry)
        self.entry_nombre.pack(pady=(20,0))

        self.entry_paterno = ctk.CTkEntry(self.frame,
                                        placeholder_text="Apellido Paterno",
                                        width=280,
                                        **self.estilo_entry)
        self.entry_paterno.pack(pady=(20,0))

        self.entry_materno = ctk.CTkEntry(self.frame,
                                        placeholder_text="Apellido Materno",
                                        width=280,
                                        **self.estilo_entry)
        self.entry_materno.pack(pady=(20,0))

        self.entry_nacimiento = ctk.CTkEntry(self.frame,
                                        placeholder_text="Fecha de Nacimiento (DD/MM/AAAA)",
                                        width=280,
                                        **self.estilo_entry)
        self.entry_nacimiento.pack(pady=(20,0))

        self.entry_correo = ctk.CTkEntry(self.frame,
                                        placeholder_text="Correo",
                                        width=280,
                                        **self.estilo_entry)
        self.entry_correo.pack(pady=(20,0))

        self.entry_celular = ctk.CTkEntry(self.frame,
                                        placeholder_text="Celular",
                                        width=280,
                                        **self.estilo_entry)
        self.entry_celular.pack(pady=(20,0))

        self.entry_horario = ctk.CTkEntry(self.frame,
                                        placeholder_text="Turno de Trabajo",
                                        width=280,
                                        **self.estilo_entry)
        self.entry_horario.pack(pady=(20,0))

        self.entry_area = ctk.CTkEntry(self.frame,
                                        placeholder_text="Área",
                                        width=280,
                                        **self.estilo_entry)
        self.entry_area.pack(pady=(20,0))

        self.frame_botones = ctk.CTkFrame(self.frame, fg_color="#F5E6C8")
        self.frame_botones.pack(pady=(20,0))

        self.btn_regresar = ctk.CTkButton(self.frame_botones,
                                   text="← Regresar",
                                   **self.estilo,
                                   command=self.abrir_altas)
        self.btn_regresar.pack(side="left", padx=(0,10))

        self.btn_Guardado = ctk.CTkButton(self.frame_botones,
                                   text="Guardar",
                                   **self.estilo,
                                   command=self.guardar_empleado)
        self.btn_Guardado.pack(side="left")

    def guardar_empleado(self):                                                              #DISPLAY TO SAVE THE EMPLOYEED
        Nombre = self.entry_nombre.get()                                                     #CREATE VARIABLES AND SAVE THE INFORMATION IN THERE
        Paterno = self.entry_paterno.get()
        Materno = self.entry_materno.get()
        Nacimiento = self.entry_nacimiento.get()
        Correo = self.entry_correo.get()
        Celular = self.entry_celular.get()
        Horario = self.entry_horario.get()
        Area = self.entry_area.get()

        if Nombre == "" or Paterno == "" or Materno == "" or Nacimiento == "" or Correo == "" or Celular == "" or Horario == "" or Area == "":    #VERIFY IF NOT EMPTY
            CTkMessagebox(title="Error", message="Faltan campos obligatorios", icon="warning")                                                    #IF HAVE EMPTY ENTRIES, IT WILL A EMERGENT WINDOW
        else:
            conexion = obtener_conexion()
            cursor = conexion.cursor()

            cursor.execute("SELECT ID FROM Empleados WHERE Correo = %s", (Correo,))          #VERIFY THE EMPLOYEED E-MAIL HAD NOT EXIST
            if cursor.fetchone():
                CTkMessagebox(title="Error", message="El correo ya está registrado", icon="warning")
            else:
                Fecha = datetime.strptime(Nacimiento, "%d/%m/%Y").strftime("%Y-%m-%d")
                cursor.execute("""
                               INSERT INTO Empleados (Nombres, Apellido_Paterno, Apellido_Materno, Fecha_Nacimiento, Correo, Celular, Horario, Area)
                               VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                """, (Nombre, Paterno, Materno, Fecha, Correo, Celular, Horario, Area))
                conexion.commit()
                CTkMessagebox(title="Éxito", message="Empleado Guardado Correctamente :)", icon="check")

            cursor.close()
            conexion.close()

    def alta_proveedores(self):                                                              #CREATE THE METHOD "alta_proveedores"
        self.limpiar_frame()

        self.label_alta = ctk.CTkLabel(self.frame,
                                    text="Alta de Proveedores",
                                    text_color="#5C3317",
                                    font=("Arial Black", 50))
        self.label_alta.pack(pady=(200, 0))

        self.entry_nombre = ctk.CTkEntry(self.frame,
                                        placeholder_text="Nombre",
                                        width=280,
                                        **self.estilo_entry)
        self.entry_nombre.pack(pady=(20,0))

        self.entry_rfc = ctk.CTkEntry(self.frame,
                                        placeholder_text="RFC",
                                        width=280,
                                        **self.estilo_entry)
        self.entry_rfc.pack(pady=(20,0))

        self.entry_celular = ctk.CTkEntry(self.frame,
                                        placeholder_text="Teléfono",
                                        width=280,
                                        **self.estilo_entry)
        self.entry_celular.pack(pady=(20,0))

        self.entry_domicilio = ctk.CTkEntry(self.frame,
                                        placeholder_text="Domicilio",
                                        width=280,
                                        **self.estilo_entry)
        self.entry_domicilio.pack(pady=(20,0))

        self.combo_credito = ctk.CTkComboBox(self.frame,                                     #DESPLEGABLE CREATE A DROP-DROWN LIST
                                        values=["¿Crédito?", "Si", "No"],                    #INSERT VALUES
                                        **self.estilo_combo,
                                        width=280)
        self.combo_credito.pack(pady=(20,0))

        self.frame_botones = ctk.CTkFrame(self.frame, fg_color="#F5E6C8")
        self.frame_botones.pack(pady=(20,0))

        self.btn_regresar = ctk.CTkButton(self.frame_botones,
                                   text="← Regresar",
                                   **self.estilo,
                                   command=self.abrir_altas)
        self.btn_regresar.pack(side="left", padx=(0,10))

        self.btn_Guardado = ctk.CTkButton(self.frame_botones,
                                   text="Guardar",
                                   **self.estilo,
                                   command=self.guardar_proveedor)
        self.btn_Guardado.pack(side="left")

    def guardar_proveedor(self):                                                             #DISPLAY TO SAVE THE SUPPLIER
        Nombre = self.entry_nombre.get()                                                     #DISPLAY TO SAVE DATA INTO A VARIABLES
        RFC = self.entry_rfc.get()
        Telefono = self.entry_celular.get()
        Domicilio = self.entry_domicilio.get()
        ProvCred = True if self.combo_credito.get() == "Si" else False                       #CHANGE TO BOOLEAN FOR MYSQL

        if Nombre == "" or RFC == "" or Telefono == "" or Domicilio == "":
            CTkMessagebox(title="Error", message="Faltan campos obligatorios", icon="warning")
        else:
            conexion = obtener_conexion()
            cursor = conexion.cursor()
            cursor.execute("""
                           INSERT INTO Proveedores (Nombre, RFC, Telefono, Domicilio, Proveedor_Credito)
                           VALUES (%s, %s, %s, %s, %s)
            """, (Nombre, RFC, Telefono, Domicilio, ProvCred))
            conexion.commit()
            cursor.close()
            conexion.close()
            CTkMessagebox(title="Éxito", message="Proveedor Guardado Correctamente :)", icon="check")

    def alta_bebidas(self):                                                                  #CREATE THE METHOD "alta_bebidas"
        self.limpiar_frame()

        self.label_alta = ctk.CTkLabel(self.frame,
                                    text="Alta de Bebidas",
                                    text_color="#5C3317",
                                    font=("Arial Black", 50))
        self.label_alta.pack(pady=(200, 0))

        self.entry_nombre = ctk.CTkEntry(self.frame,
                                        placeholder_text="Nombre de la Bebida",
                                        width=280,
                                        **self.estilo_entry)
        self.entry_nombre.pack(pady=(20,0))

        self.combo_categoria = ctk.CTkComboBox(self.frame,
                                        values=["¿Categoría?", "Caliente", "Fría", "Frappeada"],
                                        width=280,
                                        **self.estilo_combo)
        self.combo_categoria.pack(pady=(20,0))

        conexion = obtener_conexion()                                                        #LOAD THE FLAVORS FROM THE DATABASE
        cursor = conexion.cursor()
        cursor.execute("SELECT ID, Nombre FROM Sabores")                                     #TAKE THE VALUES FROM FLAVORS
        sabores = [f"{row[0]} - {row[1]}" for row in cursor.fetchall()]                     #GRAB ALL THE VALUES FROM FLAVORS
        cursor.close()
        conexion.close()

        self.combo_sabor = ctk.CTkComboBox(self.frame,                                      #SHOW A FALVORS IN A DROP-DOWN LIST
                                        values=sabores if sabores else ["No hay sabores"],
                                        width=280,
                                        **self.estilo_combo)
        self.combo_sabor.pack(pady=(20,0))

        self.entry_precio = ctk.CTkEntry(self.frame,
                                        placeholder_text="Precio",
                                        width=280,
                                        **self.estilo_entry)
        self.entry_precio.pack(pady=(20,0))

        self.frame_botones = ctk.CTkFrame(self.frame, fg_color="#F5E6C8")
        self.frame_botones.pack(pady=(20,0))

        self.btn_regresar = ctk.CTkButton(self.frame_botones,
                                   text="← Regresar",
                                   **self.estilo,
                                   command=self.abrir_altas)
        self.btn_regresar.pack(side="left", padx=(0,10))

        self.btn_Guardado = ctk.CTkButton(self.frame_botones,
                                   text="Guardar",
                                   **self.estilo,
                                   command=self.guardar_bebida)
        self.btn_Guardado.pack(side="left")

    def guardar_bebida(self):                                                                #DISPLAY TO SAVE A DRINKS
        Nombre = self.entry_nombre.get()
        Categoria = self.combo_categoria.get()
        Sabor = self.combo_sabor.get()
        Precio = self.entry_precio.get()

        if Nombre == "" or Categoria == "¿Categoría?" or Sabor == "No hay sabores" or Precio == "":
            CTkMessagebox(title="Error", message="Faltan campos obligatorios", icon="warning")
        else:
            conexion = obtener_conexion()
            cursor = conexion.cursor()
            ID_Sabor = int(Sabor.split(" - ")[0])                                            #QUARRY THE ID FLAVOUR SELECTIONATED 
            cursor.execute("""
                           INSERT INTO Bebidas (Nombre, Categoria, ID_Sabor, Precio)
                           VALUES (%s, %s, %s, %s)
            """, (Nombre, Categoria, ID_Sabor, float(Precio)))
            conexion.commit()
            cursor.close()
            conexion.close()
            CTkMessagebox(title="Éxito", message="Bebida Guardada Correctamente :)", icon="check")

    def alta_alimentos(self):                                                                #CREATE THE METHOD "alta_alimentos"
        self.limpiar_frame()

        self.label_alta = ctk.CTkLabel(self.frame,
                                    text="Alta de Alimentos",
                                    text_color="#5C3317",
                                    font=("Arial Black", 50))
        self.label_alta.pack(pady=(200, 0))

        self.entry_nombre = ctk.CTkEntry(self.frame,
                                        placeholder_text="Nombre del Alimento",
                                        width=280,
                                        **self.estilo_entry)
        self.entry_nombre.pack(pady=(20,0))

        self.combo_categoria = ctk.CTkComboBox(self.frame,
                                        values=["¿Categoría?", "Dulce", "Salado"],
                                        width=280,
                                        **self.estilo_combo)
        self.combo_categoria.pack(pady=(20,0))

        self.entry_precio = ctk.CTkEntry(self.frame,
                                        placeholder_text="Precio",
                                        width=280,
                                        **self.estilo_entry)
        self.entry_precio.pack(pady=(20,0))

        self.frame_botones = ctk.CTkFrame(self.frame, fg_color="#F5E6C8")
        self.frame_botones.pack(pady=(20,0))

        self.btn_regresar = ctk.CTkButton(self.frame_botones,
                                   text="← Regresar",
                                   **self.estilo,
                                   command=self.abrir_altas)
        self.btn_regresar.pack(side="left", padx=(0,10))

        self.btn_Guardado = ctk.CTkButton(self.frame_botones,
                                   text="Guardar",
                                   **self.estilo,
                                   command=self.guardar_alimento)
        self.btn_Guardado.pack(side="left")

    def guardar_alimento(self):                                                              #DISPLAY TO SAVE THE FOOD
        Nombre = self.entry_nombre.get()
        Categoria = self.combo_categoria.get()
        Precio = self.entry_precio.get()

        if Nombre == "" or Categoria == "¿Categoría?" or Precio == "":
            CTkMessagebox(title="Error", message="Faltan campos obligatorios", icon="warning")
        else:
            conexion = obtener_conexion()
            cursor = conexion.cursor()
            cursor.execute("""
                           INSERT INTO Alimentos (Nombre, Categoria, Precio)
                           VALUES (%s, %s, %s)
            """, (Nombre, Categoria, float(Precio)))
            conexion.commit()
            cursor.close()
            conexion.close()
            CTkMessagebox(title="Éxito", message="Alimento Guardado Correctamente :)", icon="check")

    def alta_ingredientes(self):                                                             #CREATE THE METHOD "alta_ingredientes"
        self.limpiar_frame()

        self.label_alta = ctk.CTkLabel(self.frame,
                                    text="Alta de Ingredientes",
                                    text_color="#5C3317",
                                    font=("Arial Black", 50))
        self.label_alta.pack(pady=(150, 0))

        self.entry_nombre = ctk.CTkEntry(self.frame,
                                        placeholder_text="Nombre del Ingrediente",
                                        width=280,
                                        **self.estilo_entry)
        self.entry_nombre.pack(pady=(20,0))

        self.entry_categoria = ctk.CTkEntry(self.frame,
                                        placeholder_text="Categoría",
                                        width=280,
                                        **self.estilo_entry)
        self.entry_categoria.pack(pady=(20,0))

        self.entry_cantidad = ctk.CTkEntry(self.frame,
                                        placeholder_text="Cantidad",
                                        width=280,
                                        **self.estilo_entry)
        self.entry_cantidad.pack(pady=(20,0))

        self.combo_unidad = ctk.CTkComboBox(self.frame,
                                        values=["¿Unidad?", "kg", "gr", "lt", "ml", "piezas"],
                                        width=280,
                                        **self.estilo_combo)
        self.combo_unidad.pack(pady=(20,0))

        conexion = obtener_conexion()                                                        #LOAD SUPPLIERS FROM THE DATABASE
        cursor = conexion.cursor()
        cursor.execute("SELECT ID, Nombre FROM Proveedores")
        proveedores = [f"{row[0]} - {row[1]}" for row in cursor.fetchall()]
        cursor.close()
        conexion.close()

        self.combo_proveedor = ctk.CTkComboBox(self.frame,
                                        values=proveedores if proveedores else ["No hay proveedores"],
                                        width=280,
                                        **self.estilo_combo)
        self.combo_proveedor.pack(pady=(20,0))

        self.frame_botones = ctk.CTkFrame(self.frame, fg_color="#F5E6C8")
        self.frame_botones.pack(pady=(20,0))

        self.btn_regresar = ctk.CTkButton(self.frame_botones,
                                   text="← Regresar",
                                   **self.estilo,
                                   command=self.abrir_altas)
        self.btn_regresar.pack(side="left", padx=(0,10))

        self.btn_Guardado = ctk.CTkButton(self.frame_botones,
                                   text="Guardar",
                                   **self.estilo,
                                   command=self.guardar_ingrediente)
        self.btn_Guardado.pack(side="left")

    def guardar_ingrediente(self):                                                           #DISPLAY TO SAVE THE INGREDIENTS 
        Nombre = self.entry_nombre.get()
        Categoria = self.entry_categoria.get()
        Cantidad = self.entry_cantidad.get()
        Unidad = self.combo_unidad.get()
        Proveedor = self.combo_proveedor.get()

        if Nombre == "" or Categoria == "" or Cantidad == "" or Unidad == "¿Unidad?" or Proveedor == "No hay proveedores":
            CTkMessagebox(title="Error", message="Faltan campos obligatorios", icon="warning")
        else:
            conexion = obtener_conexion()
            cursor = conexion.cursor()
            ID_Proveedor = int(Proveedor.split(" - ")[0])                                    #EXTRACT THE ID FOR THE SELECTED SUPPLIERS
            cursor.execute("""
                           INSERT INTO Ingredientes (Nombre, Categoria, Cantidad, Unidad, ID_Proveedor)
                           VALUES (%s, %s, %s, %s, %s)
            """, (Nombre, Categoria, float(Cantidad), Unidad, ID_Proveedor))
            conexion.commit()
            cursor.close()
            conexion.close()
            CTkMessagebox(title="Éxito", message="Ingrediente Guardado Correctamente :)", icon="check")

    def alta_sabores(self):                                                                  #CREATE THE METHOD "alta_sabores"
        self.limpiar_frame()

        self.label_alta = ctk.CTkLabel(self.frame,
                                    text="Alta de Sabores",
                                    text_color="#5C3317",
                                    font=("Arial Black", 50))
        self.label_alta.pack(pady=(250, 0))

        self.entry_nombre = ctk.CTkEntry(self.frame,
                                        placeholder_text="Nombre del Sabor",
                                        width=280,
                                        **self.estilo_entry)
        self.entry_nombre.pack(pady=(20,0))

        self.frame_botones = ctk.CTkFrame(self.frame, fg_color="#F5E6C8")
        self.frame_botones.pack(pady=(20,0))

        self.btn_regresar = ctk.CTkButton(self.frame_botones,
                                   text="← Regresar",
                                   **self.estilo,
                                   command=self.abrir_altas)
        self.btn_regresar.pack(side="left", padx=(0,10))

        self.btn_Guardado = ctk.CTkButton(self.frame_botones,
                                   text="Guardar",
                                   **self.estilo,
                                   command=self.guardar_sabor)
        self.btn_Guardado.pack(side="left")

    def guardar_sabor(self):                                                                 #DISPLAY TO SAVE THE FLAVOURS
        Nombre = self.entry_nombre.get()

        if Nombre == "":
            CTkMessagebox(title="Error", message="Faltan campos obligatorios", icon="warning")
        else:
            conexion = obtener_conexion()
            cursor = conexion.cursor()
            cursor.execute("""
                           INSERT INTO Sabores (Nombre)
                           VALUES (%s)
            """, (Nombre,))                                                                  #THE COMA IT'S NECESSARY SO PYTHON TAKE THIS COMA FOR TUPLA
            conexion.commit()
            cursor.close()
            conexion.close()
            CTkMessagebox(title="Éxito", message="Sabor Guardado Correctamente :)", icon="check")

    def alta_insumos(self):                                                                  #CREATE THE METHOD "alta_insumos"
        self.limpiar_frame()

        self.label_alta = ctk.CTkLabel(self.frame,
                                    text="Alta de Insumos",
                                    text_color="#5C3317",
                                    font=("Arial Black", 50))
        self.label_alta.pack(pady=(100, 0))

        conexion = obtener_conexion()                                                        #UPLOAD THE SUPPLIERS FROM TO THE DATABASE
        cursor = conexion.cursor()
        cursor.execute("SELECT ID, Nombre FROM Proveedores")
        proveedores = [f"{row[0]} - {row[1]}" for row in cursor.fetchall()]
        cursor.close()
        conexion.close()

        self.combo_proveedor = ctk.CTkComboBox(self.frame,
                                        values=proveedores if proveedores else ["No hay proveedores"],
                                        width=280,
                                        **self.estilo_combo)
        self.combo_proveedor.pack(pady=(20,0))

        self.combo_tipo = ctk.CTkComboBox(self.frame,
                                        values=["¿Tipo?", "Ingrediente", "Bebida", "Alimento"],
                                        width=280,
                                        **self.estilo_combo)
        self.combo_tipo.pack(pady=(20,0))

        self.combo_producto = ctk.CTkComboBox(self.frame,
                                        values=["Selecciona un tipo primero"],
                                        width=280,
                                        **self.estilo_combo)
        self.combo_producto.pack(pady=(20,0))

        def actualizar_productos(tipo):                                                      # NESTED FUNCTION: WHEN WE CHANGE THE TYPE, AUTOMATICALLY THEIR UPDATE THE PRODUCTS
            tablas = {"Ingrediente": "Ingredientes", "Bebida": "Bebidas", "Alimento": "Alimentos"}    #MAPPED THE TYPES FROM THE TABLES
            if tipo in tablas:
                conexion = obtener_conexion()
                cursor = conexion.cursor()
                cursor.execute(f"SELECT ID, Nombre FROM {tablas[tipo]}")                     #THE TABLE CHANGE DINAMICALLY ACORDIN TO THE SELECTION
                productos = [f"{row[0]} - {row[1]}" for row in cursor.fetchall()]
                cursor.close()
                conexion.close()
                self.combo_producto.configure(values=productos if productos else ["No hay productos"])

        self.combo_tipo.configure(command=actualizar_productos)

        self.entry_cantidad = ctk.CTkEntry(self.frame,
                                        placeholder_text="Cantidad",
                                        width=280,
                                        **self.estilo_entry)
        self.entry_cantidad.pack(pady=(20,0))

        self.entry_fecha = ctk.CTkEntry(self.frame,
                                        placeholder_text="Fecha del Pedido (DD/MM/AAAA)",
                                        width=280,
                                        **self.estilo_entry)
        self.entry_fecha.pack(pady=(20,0))

        self.combo_estado = ctk.CTkComboBox(self.frame,
                                        values=["¿Estado?", "Pendiente", "Surtido", "Cancelado"],
                                        width=280,
                                        **self.estilo_combo)
        self.combo_estado.pack(pady=(20,0))

        self.frame_botones = ctk.CTkFrame(self.frame, fg_color="#F5E6C8")
        self.frame_botones.pack(pady=(20,0))

        self.btn_regresar = ctk.CTkButton(self.frame_botones,
                                   text="← Regresar",
                                   **self.estilo,
                                   command=self.abrir_altas)
        self.btn_regresar.pack(side="left", padx=(0,10))

        self.btn_Guardado = ctk.CTkButton(self.frame_botones,
                                   text="Guardar",
                                   **self.estilo,
                                   command=self.guardar_insumo)
        self.btn_Guardado.pack(side="left")

    def guardar_insumo(self):                                                                #DISPLAY TO SAVE THE SUPPLIES
        Proveedor = self.combo_proveedor.get()
        Tipo = self.combo_tipo.get()
        Producto = self.combo_producto.get()
        Cantidad = self.entry_cantidad.get()
        Fecha = self.entry_fecha.get()
        Estado = self.combo_estado.get()

        if Proveedor == "No hay proveedores" or Tipo == "¿Tipo?" or Producto == "Selecciona un tipo primero" or Cantidad == "" or Fecha == "" or Estado == "¿Estado?":
            CTkMessagebox(title="Error", message="Faltan campos obligatorios", icon="warning")
        else:
            conexion = obtener_conexion()
            cursor = conexion.cursor()
            ID_Proveedor = int(Proveedor.split(" - ")[0])                                    #EXTRACT THE IDS FROM THE COMBOS
            ID_Producto = int(Producto.split(" - ")[0])
            Fecha_convertida = datetime.strptime(Fecha, "%d/%m/%Y").strftime("%Y-%m-%d")     #CONVERT THE DATE FROM A FORMAT TO ACCEPT IN MYSQL
            cursor.execute("""
                           INSERT INTO Insumos (ID_Proveedor, Tipo, ID_Producto, Cantidad, Fecha_Pedido, Estado)
                           VALUES (%s, %s, %s, %s, %s, %s)
            """, (ID_Proveedor, Tipo, ID_Producto, float(Cantidad), Fecha_convertida, Estado))
            conexion.commit()
            cursor.close()
            conexion.close()
            CTkMessagebox(title="Éxito", message="Insumo Guardado Correctamente :)", icon="check")
