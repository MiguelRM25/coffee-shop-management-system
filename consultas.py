import customtkinter as ctk                                                                  #SE IMPORTAN LAS LIBRERÍAS NECESARIAS
from conexion import obtener_conexion
from CTkMessagebox import CTkMessagebox


class ConsultasMixin:                                                                        #SE CREA LA CLASE MIXIN QUE HEREDA SUS MÉTODOS A LA CLASE PRINCIPAL

    def abrir_consultas(self):                                                               #SE CREA EL MÉTODO PARA MOSTRAR EL MENÚ DE CONSULTAS
        self.limpiar_frame()
        self.label_tablas = ctk.CTkLabel(self.frame, text="Consultas",
                                text_color="#5C3317", font=("Arial Black", 50))
        self.label_tablas.pack(pady=(80, 0))

        tablas = ["Clientes", "Empleados", "Proveedores", "Bebidas",
                  "Alimentos", "Ingredientes", "Sabores", "Insumos"]                        #SE DEFINEN LAS TABLAS Y SUS MÉTODOS CORRESPONDIENTES
        metodos = [self.consulta_clientes, self.consulta_empleados, self.consulta_proveedores,
                   self.consulta_bebidas, self.consulta_alimentos, self.consulta_ingredientes,
                   self.consulta_sabores, self.consulta_insumos]

        for tabla, metodo in zip(tablas, metodos):                                          #SE CREAN LOS BOTONES DE FORMA DINÁMICA CON ZIP
            ctk.CTkButton(self.frame, text=tabla, **self.estilo, command=metodo).pack(pady=(20,0))

        ctk.CTkButton(self.frame, text="← Regresar", **self.estilo,
                     command=self.abrir_menu).pack(pady=(20,0))                             #REGRESA AL MENÚ PRINCIPAL

    def _mostrar_resultados(self, resultados, columnas, regresar_cmd):
        if not resultados:                                                                   #SI NO HAY RESULTADOS SE MUESTRA UN MENSAJE
            CTkMessagebox(title="Info", message="No se encontraron registros", icon="info")
            return

        self.frame_resultados = ctk.CTkScrollableFrame(self.frame, fg_color="#D4956A",      #SE CREA UN FRAME DESPLAZABLE PARA LOS RESULTADOS
                                                        width=800, height=300)
        self.frame_resultados.pack(pady=(20,0))

        frame_header = ctk.CTkFrame(self.frame_resultados, fg_color="#8B4513")              #SE CREAN LOS ENCABEZADOS DE LA TABLA
        frame_header.pack(fill="x")
        for col in columnas:
            ctk.CTkLabel(frame_header, text=col, text_color="white",
                        font=("Arial", 12, "bold"), width=100).pack(side="left", padx=5)

        for fila in resultados:                                                             #SE MUESTRAN LAS FILAS DE DATOS
            frame_fila = ctk.CTkFrame(self.frame_resultados, fg_color="#D4956A")
            frame_fila.pack(fill="x", pady=2)
            for dato in fila:
                ctk.CTkLabel(frame_fila, text=str(dato), text_color="#5C3317",
                            font=("Arial", 12), width=100).pack(side="left", padx=5)

        self.frame_export = ctk.CTkFrame(self.frame, fg_color="#F5E6C8")                   #SE CREAN LOS BOTONES DE EXPORTACIÓN
        self.frame_export.pack(pady=(10,0))
        ctk.CTkButton(self.frame_export, text="← Regresar", **self.estilo,
                     command=regresar_cmd).pack(side="left", padx=(0,10))
        ctk.CTkButton(self.frame_export, text="Exportar TXT", **self.estilo,
                     command=lambda: self._exportar_txt(resultados, columnas)).pack(side="left", padx=(0,10))
        ctk.CTkButton(self.frame_export, text="Exportar PDF", **self.estilo,
                     command=lambda: self._exportar_pdf(resultados, columnas)).pack(side="left")

    def _exportar_txt(self, resultados, columnas):                                          #SE EXPORTA LOS DATOS A UN ARCHIVO TXT
        with open("consulta.txt", "w", encoding="utf-8") as f:
            f.write("\t".join(columnas) + "\n")
            f.write("-" * 80 + "\n")
            for fila in resultados:
                f.write("\t".join(str(d) for d in fila) + "\n")
        CTkMessagebox(title="Éxito", message="Exportado como consulta.txt", icon="check")

    def _exportar_pdf(self, resultados, columnas):                                          #SE EXPORTA LOS DATOS A UN ARCHIVO PDF
        try:
            from fpdf import FPDF                                                           #SE IMPORTA fpdf2 DENTRO DE LA FUNCIÓN PARA NO BLOQUEAR EL ARRANQUE
            pdf = FPDF()
            pdf.add_page()
            pdf.set_font("Helvetica", style="B", size=12)                                  #Helvetica SOPORTA UNICODE EN fpdf2 SIN CONFIGURACIÓN EXTRA

            pdf.set_fill_color(139, 69, 19)                                                #SE COLOREA EL FONDO DEL ENCABEZADO (CAFÉ)
            pdf.set_text_color(255, 255, 255)                                              #SE PONE TEXTO BLANCO EN EL ENCABEZADO
            for col in columnas:
                pdf.cell(40, 10, col[:12], border=1, fill=True)                           #SE TRUNCAN LOS ENCABEZADOS A 12 CARACTERES PARA QUE QUEPAN
            pdf.ln()

            pdf.set_font("Helvetica", size=11)
            pdf.set_text_color(0, 0, 0)                                                    #SE REGRESA EL COLOR DEL TEXTO A NEGRO PARA LOS DATOS
            for fila in resultados:
                for dato in fila:
                    pdf.cell(40, 10, str(dato)[:12], border=1)                            #SE TRUNCAN LOS DATOS A 12 CARACTERES
                pdf.ln()

            pdf.output("consulta.pdf")
            CTkMessagebox(title="Éxito", message="Exportado como consulta.pdf", icon="check")
        except ImportError:
            CTkMessagebox(title="Error",
                         message="No se encontró la librería fpdf2. Instálala con: pip install fpdf2",
                         icon="cancel")
        except Exception as e:
            CTkMessagebox(title="Error", message=f"Error al exportar PDF: {str(e)}", icon="cancel")

    def consulta_clientes(self):                                                            #SE CREA EL MÉTODO PARA CONSULTA DE CLIENTES
        self.limpiar_frame()
        self.label_cambio = ctk.CTkLabel(self.frame, text="Consulta de Clientes",
                                text_color="#5C3317", font=("Arial Black", 50))
        self.label_cambio.pack(pady=(50, 0))

        self.entry_c1 = ctk.CTkEntry(self.frame, placeholder_text="ID", width=280, **self.estilo_entry)
        self.entry_c1.pack(pady=(10,0))
        self.entry_c2 = ctk.CTkEntry(self.frame, placeholder_text="Nombres", width=280, **self.estilo_entry)
        self.entry_c2.pack(pady=(10,0))
        self.entry_c3 = ctk.CTkEntry(self.frame, placeholder_text="Correo", width=280, **self.estilo_entry)
        self.entry_c3.pack(pady=(10,0))

        self.frame_botones_consulta = ctk.CTkFrame(self.frame, fg_color="#F5E6C8")         #FRAME PARA LOS BOTONES DE ACCIÓN
        self.frame_botones_consulta.pack(pady=(20,0))
        ctk.CTkButton(self.frame_botones_consulta, text="← Regresar", **self.estilo,
                     command=self.abrir_consultas).pack(side="left", padx=(0,10))          #FIX: CORREGIDO — ANTES REFERENCIABA self.frame_botones QUE NO EXISTÍA
        ctk.CTkButton(self.frame_botones_consulta, text="Buscar", **self.estilo,
                     command=self._buscar_clientes).pack(side="left")

    def _buscar_clientes(self):
        ID = self.entry_c1.get()
        Nombre = self.entry_c2.get()
        Correo = self.entry_c3.get()
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("""
            SELECT ID, Nombres, Apellido_Paterno, Apellido_Materno, Correo, Celular
            FROM Clientes WHERE (%s='' OR ID=%s) AND (%s='' OR Nombres LIKE %s) AND (%s='' OR Correo=%s)
        """, (ID, ID, Nombre, f"%{Nombre}%", Correo, Correo))                              #SE BUSCA POR 3 CRITERIOS: ID, NOMBRE O CORREO
        resultados = cursor.fetchall()
        cursor.close(); conexion.close()
        self._mostrar_resultados(resultados,
            ["ID", "Nombres", "Ap. Paterno", "Ap. Materno", "Correo", "Celular"],
            self.consulta_clientes)

    def consulta_empleados(self):                                                           #SE CREA EL MÉTODO PARA CONSULTA DE EMPLEADOS
        self.limpiar_frame()
        self.label_cambio = ctk.CTkLabel(self.frame, text="Consulta de Empleados",
                                text_color="#5C3317", font=("Arial Black", 50))
        self.label_cambio.pack(pady=(50, 0))
        self.entry_c1 = ctk.CTkEntry(self.frame, placeholder_text="ID", width=280, **self.estilo_entry)
        self.entry_c1.pack(pady=(10,0))
        self.entry_c2 = ctk.CTkEntry(self.frame, placeholder_text="Nombres", width=280, **self.estilo_entry)
        self.entry_c2.pack(pady=(10,0))
        self.entry_c3 = ctk.CTkEntry(self.frame, placeholder_text="Área", width=280, **self.estilo_entry)
        self.entry_c3.pack(pady=(10,0))

        self.frame_botones_consulta = ctk.CTkFrame(self.frame, fg_color="#F5E6C8")
        self.frame_botones_consulta.pack(pady=(20,0))
        ctk.CTkButton(self.frame_botones_consulta, text="← Regresar", **self.estilo,
                     command=self.abrir_consultas).pack(side="left", padx=(0,10))
        ctk.CTkButton(self.frame_botones_consulta, text="Buscar", **self.estilo,
                     command=self._buscar_empleados).pack(side="left")

    def _buscar_empleados(self):
        ID = self.entry_c1.get()
        Nombre = self.entry_c2.get()
        Area = self.entry_c3.get()
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("""
            SELECT ID, Nombres, Apellido_Paterno, Apellido_Materno, Correo, Celular, Horario, Area
            FROM Empleados WHERE (%s='' OR ID=%s) AND (%s='' OR Nombres LIKE %s) AND (%s='' OR Area=%s)
        """, (ID, ID, Nombre, f"%{Nombre}%", Area, Area))
        resultados = cursor.fetchall()
        cursor.close(); conexion.close()
        self._mostrar_resultados(resultados,
            ["ID", "Nombres", "Ap. Paterno", "Ap. Materno", "Correo", "Celular", "Horario", "Área"],
            self.consulta_empleados)

    def consulta_proveedores(self):                                                         #SE CREA EL MÉTODO PARA CONSULTA DE PROVEEDORES
        self.limpiar_frame()
        self.label_cambio = ctk.CTkLabel(self.frame, text="Consulta de Proveedores",
                                text_color="#5C3317", font=("Arial Black", 50))
        self.label_cambio.pack(pady=(50, 0))
        self.entry_c1 = ctk.CTkEntry(self.frame, placeholder_text="ID", width=280, **self.estilo_entry)
        self.entry_c1.pack(pady=(10,0))
        self.entry_c2 = ctk.CTkEntry(self.frame, placeholder_text="Nombre", width=280, **self.estilo_entry)
        self.entry_c2.pack(pady=(10,0))
        self.entry_c3 = ctk.CTkEntry(self.frame, placeholder_text="RFC", width=280, **self.estilo_entry)
        self.entry_c3.pack(pady=(10,0))

        self.frame_botones_consulta = ctk.CTkFrame(self.frame, fg_color="#F5E6C8")
        self.frame_botones_consulta.pack(pady=(20,0))
        ctk.CTkButton(self.frame_botones_consulta, text="← Regresar", **self.estilo,
                     command=self.abrir_consultas).pack(side="left", padx=(0,10))
        ctk.CTkButton(self.frame_botones_consulta, text="Buscar", **self.estilo,
                     command=self._buscar_proveedores).pack(side="left")

    def _buscar_proveedores(self):
        ID = self.entry_c1.get()
        Nombre = self.entry_c2.get()
        RFC = self.entry_c3.get()
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("""
            SELECT ID, Nombre, RFC, Telefono, Domicilio, Proveedor_Credito
            FROM Proveedores WHERE (%s='' OR ID=%s) AND (%s='' OR Nombre LIKE %s) AND (%s='' OR RFC=%s)
        """, (ID, ID, Nombre, f"%{Nombre}%", RFC, RFC))
        resultados = cursor.fetchall()
        cursor.close(); conexion.close()
        self._mostrar_resultados(resultados,
            ["ID", "Nombre", "RFC", "Teléfono", "Domicilio", "Crédito"],
            self.consulta_proveedores)

    def consulta_bebidas(self):                                                             #SE CREA EL MÉTODO PARA CONSULTA DE BEBIDAS
        self.limpiar_frame()
        self.label_cambio = ctk.CTkLabel(self.frame, text="Consulta de Bebidas",
                                text_color="#5C3317", font=("Arial Black", 50))
        self.label_cambio.pack(pady=(50, 0))
        self.entry_c1 = ctk.CTkEntry(self.frame, placeholder_text="ID", width=280, **self.estilo_entry)
        self.entry_c1.pack(pady=(10,0))
        self.entry_c2 = ctk.CTkEntry(self.frame, placeholder_text="Nombre", width=280, **self.estilo_entry)
        self.entry_c2.pack(pady=(10,0))
        self.combo_c3 = ctk.CTkComboBox(self.frame, values=["", "Caliente", "Fría", "Frappeada"],
                                        width=280, **self.estilo_combo)                     #SE USA COMBO PARA FILTRAR POR CATEGORÍA
        self.combo_c3.pack(pady=(10,0))

        self.frame_botones_consulta = ctk.CTkFrame(self.frame, fg_color="#F5E6C8")
        self.frame_botones_consulta.pack(pady=(20,0))
        ctk.CTkButton(self.frame_botones_consulta, text="← Regresar", **self.estilo,
                     command=self.abrir_consultas).pack(side="left", padx=(0,10))
        ctk.CTkButton(self.frame_botones_consulta, text="Buscar", **self.estilo,
                     command=self._buscar_bebidas).pack(side="left")

    def _buscar_bebidas(self):
        ID = self.entry_c1.get()
        Nombre = self.entry_c2.get()
        Categoria = self.combo_c3.get()
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("""
            SELECT ID, Nombre, Categoria, Precio FROM Bebidas
            WHERE (%s='' OR ID=%s) AND (%s='' OR Nombre LIKE %s) AND (%s='' OR Categoria=%s)
        """, (ID, ID, Nombre, f"%{Nombre}%", Categoria, Categoria))
        resultados = cursor.fetchall()
        cursor.close(); conexion.close()
        self._mostrar_resultados(resultados, ["ID", "Nombre", "Categoría", "Precio"], self.consulta_bebidas)

    def consulta_alimentos(self):                                                           #SE CREA EL MÉTODO PARA CONSULTA DE ALIMENTOS
        self.limpiar_frame()
        self.label_cambio = ctk.CTkLabel(self.frame, text="Consulta de Alimentos",
                                text_color="#5C3317", font=("Arial Black", 50))
        self.label_cambio.pack(pady=(50, 0))
        self.entry_c1 = ctk.CTkEntry(self.frame, placeholder_text="ID", width=280, **self.estilo_entry)
        self.entry_c1.pack(pady=(10,0))
        self.entry_c2 = ctk.CTkEntry(self.frame, placeholder_text="Nombre", width=280, **self.estilo_entry)
        self.entry_c2.pack(pady=(10,0))
        self.combo_c3 = ctk.CTkComboBox(self.frame, values=["", "Dulce", "Salado"],
                                        width=280, **self.estilo_combo)
        self.combo_c3.pack(pady=(10,0))

        self.frame_botones_consulta = ctk.CTkFrame(self.frame, fg_color="#F5E6C8")
        self.frame_botones_consulta.pack(pady=(20,0))
        ctk.CTkButton(self.frame_botones_consulta, text="← Regresar", **self.estilo,
                     command=self.abrir_consultas).pack(side="left", padx=(0,10))
        ctk.CTkButton(self.frame_botones_consulta, text="Buscar", **self.estilo,
                     command=self._buscar_alimentos).pack(side="left")

    def _buscar_alimentos(self):
        ID = self.entry_c1.get()
        Nombre = self.entry_c2.get()
        Categoria = self.combo_c3.get()
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("""
            SELECT ID, Nombre, Categoria, Precio FROM Alimentos
            WHERE (%s='' OR ID=%s) AND (%s='' OR Nombre LIKE %s) AND (%s='' OR Categoria=%s)
        """, (ID, ID, Nombre, f"%{Nombre}%", Categoria, Categoria))
        resultados = cursor.fetchall()
        cursor.close(); conexion.close()
        self._mostrar_resultados(resultados, ["ID", "Nombre", "Categoría", "Precio"], self.consulta_alimentos)

    def consulta_ingredientes(self):                                                        #SE CREA EL MÉTODO PARA CONSULTA DE INGREDIENTES
        self.limpiar_frame()
        self.label_cambio = ctk.CTkLabel(self.frame, text="Consulta de Ingredientes",
                                text_color="#5C3317", font=("Arial Black", 50))
        self.label_cambio.pack(pady=(50, 0))
        self.entry_c1 = ctk.CTkEntry(self.frame, placeholder_text="ID", width=280, **self.estilo_entry)
        self.entry_c1.pack(pady=(10,0))
        self.entry_c2 = ctk.CTkEntry(self.frame, placeholder_text="Nombre", width=280, **self.estilo_entry)
        self.entry_c2.pack(pady=(10,0))
        self.entry_c3 = ctk.CTkEntry(self.frame, placeholder_text="Categoría", width=280, **self.estilo_entry)
        self.entry_c3.pack(pady=(10,0))

        self.frame_botones_consulta = ctk.CTkFrame(self.frame, fg_color="#F5E6C8")
        self.frame_botones_consulta.pack(pady=(20,0))
        ctk.CTkButton(self.frame_botones_consulta, text="← Regresar", **self.estilo,
                     command=self.abrir_consultas).pack(side="left", padx=(0,10))
        ctk.CTkButton(self.frame_botones_consulta, text="Buscar", **self.estilo,
                     command=self._buscar_ingredientes).pack(side="left")

    def _buscar_ingredientes(self):
        ID = self.entry_c1.get()
        Nombre = self.entry_c2.get()
        Categoria = self.entry_c3.get()
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("""
            SELECT ID, Nombre, Categoria, Cantidad, Unidad FROM Ingredientes
            WHERE (%s='' OR ID=%s) AND (%s='' OR Nombre LIKE %s) AND (%s='' OR Categoria=%s)
        """, (ID, ID, Nombre, f"%{Nombre}%", Categoria, Categoria))
        resultados = cursor.fetchall()
        cursor.close(); conexion.close()
        self._mostrar_resultados(resultados,
            ["ID", "Nombre", "Categoría", "Cantidad", "Unidad"], self.consulta_ingredientes)

    def consulta_sabores(self):                                                             #SE CREA EL MÉTODO PARA CONSULTA DE SABORES
        self.limpiar_frame()
        self.label_cambio = ctk.CTkLabel(self.frame, text="Consulta de Sabores",
                                text_color="#5C3317", font=("Arial Black", 50))
        self.label_cambio.pack(pady=(50, 0))
        self.entry_c1 = ctk.CTkEntry(self.frame, placeholder_text="ID", width=280, **self.estilo_entry)
        self.entry_c1.pack(pady=(10,0))
        self.entry_c2 = ctk.CTkEntry(self.frame, placeholder_text="Nombre exacto", width=280, **self.estilo_entry)
        self.entry_c2.pack(pady=(10,0))
        self.entry_c3 = ctk.CTkEntry(self.frame, placeholder_text="Nombre (contiene)",
                                    width=280, **self.estilo_entry)
        self.entry_c3.pack(pady=(10,0))

        self.frame_botones_consulta = ctk.CTkFrame(self.frame, fg_color="#F5E6C8")
        self.frame_botones_consulta.pack(pady=(20,0))
        ctk.CTkButton(self.frame_botones_consulta, text="← Regresar", **self.estilo,
                     command=self.abrir_consultas).pack(side="left", padx=(0,10))
        ctk.CTkButton(self.frame_botones_consulta, text="Buscar", **self.estilo,
                     command=self._buscar_sabores).pack(side="left")

    def _buscar_sabores(self):
        ID = self.entry_c1.get()
        Nombre = self.entry_c2.get()
        NombreLike = self.entry_c3.get()
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("""
            SELECT ID, Nombre FROM Sabores
            WHERE (%s='' OR ID=%s) AND (%s='' OR Nombre=%s) AND (%s='' OR Nombre LIKE %s)
        """, (ID, ID, Nombre, Nombre, NombreLike, f"%{NombreLike}%"))
        resultados = cursor.fetchall()
        cursor.close(); conexion.close()
        self._mostrar_resultados(resultados, ["ID", "Nombre"], self.consulta_sabores)

    def consulta_insumos(self):                                                             #SE CREA EL MÉTODO PARA CONSULTA DE INSUMOS
        self.limpiar_frame()
        self.label_cambio = ctk.CTkLabel(self.frame, text="Consulta de Insumos",
                                text_color="#5C3317", font=("Arial Black", 50))
        self.label_cambio.pack(pady=(50, 0))
        self.entry_c1 = ctk.CTkEntry(self.frame, placeholder_text="ID", width=280, **self.estilo_entry)
        self.entry_c1.pack(pady=(10,0))
        self.combo_c2 = ctk.CTkComboBox(self.frame, values=["", "Ingrediente", "Bebida", "Alimento"],
                                        width=280, **self.estilo_combo)                     #SE USA COMBO PARA FILTRAR POR TIPO
        self.combo_c2.pack(pady=(10,0))
        self.combo_c3 = ctk.CTkComboBox(self.frame, values=["", "Pendiente", "Surtido", "Cancelado"],
                                        width=280, **self.estilo_combo)                     #SE USA COMBO PARA FILTRAR POR ESTADO
        self.combo_c3.pack(pady=(10,0))

        self.frame_botones_consulta = ctk.CTkFrame(self.frame, fg_color="#F5E6C8")
        self.frame_botones_consulta.pack(pady=(20,0))
        ctk.CTkButton(self.frame_botones_consulta, text="← Regresar", **self.estilo,
                     command=self.abrir_consultas).pack(side="left", padx=(0,10))
        ctk.CTkButton(self.frame_botones_consulta, text="Buscar", **self.estilo,
                     command=self._buscar_insumos).pack(side="left")

    def _buscar_insumos(self):
        ID = self.entry_c1.get()
        Tipo = self.combo_c2.get()
        Estado = self.combo_c3.get()
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("""
            SELECT ID, ID_Proveedor, Tipo, ID_Producto, Cantidad, Fecha_Pedido, Estado FROM Insumos
            WHERE (%s='' OR ID=%s) AND (%s='' OR Tipo=%s) AND (%s='' OR Estado=%s)
        """, (ID, ID, Tipo, Tipo, Estado, Estado))
        resultados = cursor.fetchall()
        cursor.close(); conexion.close()
        self._mostrar_resultados(resultados,
            ["ID", "ID_Prov", "Tipo", "ID_Prod", "Cantidad", "Fecha", "Estado"], self.consulta_insumos)
