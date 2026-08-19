import customtkinter as ctk                                                                  #IMPORT THE REQUIRED LIBRARIES
from conexion import obtener_conexion
from CTkMessagebox import CTkMessagebox


class EstructuraMixin:                                                                       #CREATE THE MIXIN CLASS

    def abrir_estructura(self):                                                              #DISPLAY THE DATABASE STRUCTURE MENU
        self.limpiar_frame()
        self.label_tablas = ctk.CTkLabel(self.frame, text="Modificar Estructura",
                                text_color="#5C3317", font=("Arial Black", 50))
        self.label_tablas.pack(pady=(80, 0))

        tablas = ["Clientes", "Empleados", "Proveedores", "Bebidas",
                  "Alimentos", "Ingredientes", "Sabores", "Insumos"]

        for tabla in tablas:                                                                 #CREATE THE BUTTONS DYNAMICALLY
            ctk.CTkButton(self.frame, text=tabla, **self.estilo,
                         command=lambda t=tabla: self.modificar_tabla(t)).pack(pady=(20,0))

        ctk.CTkButton(self.frame, text="← Regresar", **self.estilo,
                     command=self.abrir_menu).pack(pady=(20,0))                             #RETURN TO THE MAIN MENU

    def modificar_tabla(self, tabla):                                                       #DISPLAY THE STRUCTURE OF THE SELECTED TABLE
        self.limpiar_frame()
        self.tabla_actual = tabla                                                            #STORE THE SELECTED TABLE FOR LATER USE

        self.label_cambio = ctk.CTkLabel(self.frame, text=f"Modificar: {tabla}",
                                text_color="#5C3317", font=("Arial Black", 50))
        self.label_cambio.pack(pady=(50, 0))

        conexion = obtener_conexion()                                                       #LOAD THE CURRENT FIELDS FROM THE SELECTED TABLE
        cursor = conexion.cursor()
        cursor.execute(f"DESCRIBE {tabla}")                                                 #RETRIEVE THE TABLE STRUCTURE FROM MYSQL
        campos = cursor.fetchall()
        cursor.close(); conexion.close()

        self.frame_estructura = ctk.CTkScrollableFrame(self.frame, fg_color="#D4956A",      #DISPLAY THE CURRENT STRUCTURE IN A SCROLLABLE FRAME
                                                        width=600, height=200)
        self.frame_estructura.pack(pady=(20,0))

        frame_header = ctk.CTkFrame(self.frame_estructura, fg_color="#8B4513")              #CREATE THE HEADINGS FOR THE TABLE
        frame_header.pack(fill="x")
        for col in ["Campo", "Tipo", "Nulo", "Llave"]:
            ctk.CTkLabel(frame_header, text=col, text_color="white",
                        font=("Arial", 12, "bold"), width=120).pack(side="left", padx=5)

        for campo in campos:                                                                #DISPLAY THE TABLE ROWS
            frame_fila = ctk.CTkFrame(self.frame_estructura, fg_color="#D4956A")
            frame_fila.pack(fill="x", pady=2)
            for dato in [campo[0], campo[1], campo[2], campo[3]]:
                ctk.CTkLabel(frame_fila, text=str(dato) if dato else "-",
                            text_color="#5C3317", font=("Arial", 12), width=120).pack(side="left", padx=5)

        ctk.CTkLabel(self.frame, text="¿Qué deseas hacer?",
                    text_color="#5C3317", font=("Arial", 20, "bold")).pack(pady=(20,0))

        self.frame_opciones = ctk.CTkFrame(self.frame, fg_color="#F5E6C8")                  #CREATE THE OPTIONS FRAME 
        self.frame_opciones.pack(pady=(10,0))

        ctk.CTkButton(self.frame_opciones, text="Agregar Campo", **self.estilo,
                     command=self.agregar_campo).pack(side="left", padx=(0,10))
        ctk.CTkButton(self.frame_opciones, text="Eliminar Campo", **self.estilo,
                     command=self.eliminar_campo).pack(side="left", padx=(0,10))
        ctk.CTkButton(self.frame_opciones, text="Modificar Tipo", **self.estilo,
                     command=self.modificar_tipo).pack(side="left")

        ctk.CTkButton(self.frame, text="← Regresar", **self.estilo,
                     command=self.abrir_estructura).pack(pady=(20,0))                       #RETURN TO THE STRUCTURE MENU

    def agregar_campo(self):                                                                 #CREATE A NEW FIELD IN THE SELECTED TABLE
        self.limpiar_frame()
        self.label_cambio = ctk.CTkLabel(self.frame, text=f"Agregar Campo: {self.tabla_actual}",
                                text_color="#5C3317", font=("Arial Black", 40))
        self.label_cambio.pack(pady=(100, 0))

        self.entry_campo = ctk.CTkEntry(self.frame, placeholder_text="Nombre del nuevo campo",
                                        width=280, **self.estilo_entry)
        self.entry_campo.pack(pady=(20,0))

        self.combo_tipo_campo = ctk.CTkComboBox(self.frame,
                                        values=["VARCHAR(30)", "VARCHAR(100)", "INT", "FLOAT",
                                                "DATE", "BOOLEAN", "TEXT"],                 #DISPLAY THE MOST COMMON MYSQL DATA TYPES
                                        width=280, **self.estilo_combo)
        self.combo_tipo_campo.pack(pady=(20,0))

        self.frame_botones = ctk.CTkFrame(self.frame, fg_color="#F5E6C8")
        self.frame_botones.pack(pady=(20,0))
        ctk.CTkButton(self.frame_botones, text="← Regresar", **self.estilo,
                     command=lambda: self.modificar_tabla(self.tabla_actual)).pack(side="left", padx=(0,10))  #RETURN TO THE TABLE STRUCTURE
        ctk.CTkButton(self.frame_botones, text="Agregar", **self.estilo,
                     command=self._ejecutar_agregar_campo).pack(side="left")

    def _ejecutar_agregar_campo(self):                                                      #EXECUTE THE ALTER TABLE STATEMENT TO ADD A FIELD
        campo = self.entry_campo.get()
        tipo = self.combo_tipo_campo.get()
        if campo == "":
            CTkMessagebox(title="Error", message="Ingresa el nombre del campo", icon="warning")
            return
        try:
            conexion = obtener_conexion()
            cursor = conexion.cursor()
            cursor.execute(f"ALTER TABLE {self.tabla_actual} ADD COLUMN {campo} {tipo}")    #ADD THE NEW FIELD USING ALTER TABLE 
            conexion.commit(); cursor.close(); conexion.close()
            CTkMessagebox(title="Éxito", message=f"Campo '{campo}' agregado correctamente", icon="check")
            self.modificar_tabla(self.tabla_actual)                                         #REFRESH THE VIEW TO DISPLAY THE UPDATE STRUCTURE 
        except Exception as e:
            CTkMessagebox(title="Error", message=f"Error: {str(e)}", icon="cancel")

    def eliminar_campo(self):                                                                #DELETE A FIELD FROM THE SELECTED TABLE
        self.limpiar_frame()
        self.label_cambio = ctk.CTkLabel(self.frame, text=f"Eliminar Campo: {self.tabla_actual}",
                                text_color="#5C3317", font=("Arial Black", 40))
        self.label_cambio.pack(pady=(100, 0))

        conexion = obtener_conexion()                                                       #LOAD THE AVAILABLE FIELDS INTO THE COMBO BOX
        cursor = conexion.cursor()
        cursor.execute(f"DESCRIBE {self.tabla_actual}")
        campos = [row[0] for row in cursor.fetchall()]
        cursor.close(); conexion.close()

        self.combo_campo_eliminar = ctk.CTkComboBox(self.frame, values=campos,             #DISPLAY THE LIST OF AVAILABLE FIELDS 
                                        width=280, **self.estilo_combo)
        self.combo_campo_eliminar.pack(pady=(20,0))

        self.frame_botones = ctk.CTkFrame(self.frame, fg_color="#F5E6C8")
        self.frame_botones.pack(pady=(20,0))
        ctk.CTkButton(self.frame_botones, text="← Regresar", **self.estilo,
                     command=lambda: self.modificar_tabla(self.tabla_actual)).pack(side="left", padx=(0,10))
        ctk.CTkButton(self.frame_botones, text="Eliminar", fg_color="#8B0000",
                     text_color="white", font=("Arial", 20, "bold"), hover_color="#5C0000",
                     command=self._ejecutar_eliminar_campo).pack(side="left")

    def _ejecutar_eliminar_campo(self):                                                     #EXECUTE THE ALTER RABLE STATEMENT TO DELETE A FIELD
        campo = self.combo_campo_eliminar.get()
        try:
            conexion = obtener_conexion()
            cursor = conexion.cursor()
            cursor.execute(f"ALTER TABLE {self.tabla_actual} DROP COLUMN {campo}")          #DELETE THE SELECTED FIELD USING ALTER TABLE
            conexion.commit(); cursor.close(); conexion.close()
            CTkMessagebox(title="Éxito", message=f"Campo '{campo}' eliminado correctamente", icon="check")
            self.modificar_tabla(self.tabla_actual)                                         #REFRESH THE VIEW TO DISPLAY THE CHANGES
        except Exception as e:
            CTkMessagebox(title="Error", message=f"Error: {str(e)}", icon="cancel")

    def modificar_tipo(self):                                                                #CREATE A METHOD TO MODIFY THE DATA TYPE
        self.limpiar_frame()
        self.label_cambio = ctk.CTkLabel(self.frame, text=f"Modificar Tipo: {self.tabla_actual}",
                                text_color="#5C3317", font=("Arial Black", 40))
        self.label_cambio.pack(pady=(100, 0))

        conexion = obtener_conexion()                                                       #LOAD THE AVAILABLE FIELDS
        cursor = conexion.cursor()
        cursor.execute(f"DESCRIBE {self.tabla_actual}")
        campos = [row[0] for row in cursor.fetchall()]
        cursor.close(); conexion.close()

        self.combo_campo_modificar = ctk.CTkComboBox(self.frame, values=campos,            #DISPLAY THE LIST OF FIELDS AVAILABLE FOR MODIFICATION
                                        width=280, **self.estilo_combo)
        self.combo_campo_modificar.pack(pady=(20,0))

        self.combo_nuevo_tipo = ctk.CTkComboBox(self.frame,
                                        values=["VARCHAR(30)", "VARCHAR(100)", "INT",
                                                "FLOAT", "DATE", "BOOLEAN", "TEXT"],       #DISPLAY THE MOST COMMON DATA TYPES
                                        width=280, **self.estilo_combo)
        self.combo_nuevo_tipo.pack(pady=(20,0))

        self.frame_botones = ctk.CTkFrame(self.frame, fg_color="#F5E6C8")
        self.frame_botones.pack(pady=(20,0))
        ctk.CTkButton(self.frame_botones, text="← Regresar", **self.estilo,
                     command=lambda: self.modificar_tabla(self.tabla_actual)).pack(side="left", padx=(0,10))
        ctk.CTkButton(self.frame_botones, text="Modificar", **self.estilo,
                     command=self._ejecutar_modificar_tipo).pack(side="left")

    def _ejecutar_modificar_tipo(self):                                                     #EXECUTE THE ALTER TABLE STATEMENT TO MODIFY THE FIELD TYPE
        campo = self.combo_campo_modificar.get()
        tipo = self.combo_nuevo_tipo.get()
        try:
            conexion = obtener_conexion()
            cursor = conexion.cursor()
            cursor.execute(f"ALTER TABLE {self.tabla_actual} MODIFY COLUMN {campo} {tipo}") #MODIFY THE FIELD TYPE USING ALTER TABLE
            conexion.commit(); cursor.close(); conexion.close()
            CTkMessagebox(title="Éxito", message=f"Campo '{campo}' modificado a {tipo}", icon="check")
            self.modificar_tabla(self.tabla_actual)                                         #REFRESH THE VIEW TO DISPLAY THE CHANGES
        except Exception as e:
            CTkMessagebox(title="Error", message=f"Error: {str(e)}", icon="cancel")
