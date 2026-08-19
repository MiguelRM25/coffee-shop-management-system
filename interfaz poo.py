import customtkinter as ctk                                                                 #IMPORT THE REQUIRED LIBRARIES
from PIL import Image
import os
from altas import AltasMixin                                                                #IMPORT THE APPLICATION MODULES
from bajas import BajasMixin
from cambios import CambiosMixin
from consultas import ConsultasMixin
from estructura import EstructuraMixin


class Cafeteria(AltasMixin, BajasMixin, CambiosMixin, ConsultasMixin, EstructuraMixin):     #INHERIT FOR MULTIPLE MIXINS

    def __init__(self):                                                                     #INITIALIZE THE MAIN CLASS
        os.chdir(os.path.dirname(os.path.abspath(__file__)))                                #SET THE WORKIN DIRECTORY TO LOCATE THE PROJECT FILES
        ctk.set_appearance_mode("dark")                                                     #CONFIGURE THE THEME

        self.ventana = ctk.CTk()                                                            #CREATE THE WINDOW
        self.ventana.title("Cafetería El Principito")                                       #SET THE WINDOW TITTLE

        ancho = self.ventana.winfo_screenwidth()                                            #GET THE SCREEN WIDTH 
        alto = self.ventana.winfo_screenheight()                                            #GET THE SCREEN HEIGHT
        self.ventana.geometry(f"{ancho}x{alto}+0+0")                                        #SET THE WINDOW TO FULL-SCREEN SIZE
        self.ventana.configure(fg_color="#F5E6C8")                                          #SET THE BACKGROUND COLOR 

        self.frame = ctk.CTkFrame(self.ventana, fg_color="#F5E6C8")
        self.frame.pack(expand=True, fill="both")

        self.estilo = {                                                                      #BUTTON STYLE CONFIGURATION
            "fg_color": "#8B4513",
            "text_color": "white",
            "font": ("Arial", 20, "bold"),
            "hover_color": "#5C3317"
        }
        self.estilo_entry = {                                                                #ENTRY WIDGET STYLE CONFIGURATION
            "fg_color": "#D4956A",
            "border_color": "#8B4513",
            "text_color": "#5C3317",
            "placeholder_text_color": "#8B4513"
        }

        self.estilo_combo = {                                                                #DICTIONARY FOR THE DROP-DOWN LISTS
            "fg_color": "#D4956A",
            "border_color": "#8B4513",
            "button_color": "#8B4513",
            "button_hover_color": "#5C3317",
            "text_color": "#5C3317",
            "dropdown_fg_color": "#D4956A",
            "dropdown_text_color": "#5C3317",
            "dropdown_hover_color": "#8B4513"
        }

        self.crear_bienvenida()                                                              #DISPLAY THE WELCOME SCREEN 
        self.ventana.mainloop()                                                              #KEEP TJE APPLICATION RUNNING

    def limpiar_frame(self):                                                                 #CLEAR THE FRAME AND REMOVE ALL PREVIEWS 
        for widget in self.frame.winfo_children():
            widget.pack_forget()

    def crear_bienvenida(self):                                                              #CREATE THE WELCOME SCREEN
        self.label = ctk.CTkLabel(self.frame,
            text="¡Bienvenido a la Cafetería El Principito!",                               #DEFINE THE TEXT INTO THE INTERFACE
            text_color="#5C3317",                                                           #DEFINE THE COLOR OF TEXT
            font=("Arial Black", 50))                                                       #DEFINE THE STYLE
        self.label.pack(pady=(220, 0))                                                      #ADD TOP PADDING 

        self.frame_imagenes = ctk.CTkFrame(self.frame, fg_color="#F5E6C8")                   #CREATE A FRAME TO DISPLAY THE IMAGES 
        self.frame_imagenes.pack()

        self.image_scarf = ctk.CTkImage(Image.open("Imagenes/scarf.png"), size=(60, 60))        #LOAD THE IMAGE AND SET IT'S SIZE
        self.label_scarf = ctk.CTkLabel(self.frame_imagenes, image=self.image_scarf, text="")
        self.label_scarf.pack(side="left", pady=(30,0))

        self.image_fox = ctk.CTkImage(Image.open("Imagenes/fox.png"), size=(60, 60))
        self.label_fox = ctk.CTkLabel(self.frame_imagenes, image=self.image_fox, text="")
        self.label_fox.pack(side="left", pady=(30,0))

        self.image_coffee = ctk.CTkImage(Image.open("Imagenes/coffee.png"), size=(60, 60))
        self.label_coffee = ctk.CTkLabel(self.frame_imagenes, image=self.image_coffee, text="")
        self.label_coffee.pack(side="left", pady=(30,0))

        self.boton = ctk.CTkButton(self.frame,                                              # CREATE THE "Entrar" BUTTON
                        text="Entrar",
                        command=self.abrir_menu,                                            #OPEN THE MAIN MENU WHEN THE BUTTON IS CLICKED
                        **self.estilo)
        self.boton.pack(pady=30)

    def abrir_menu(self):                                                                    #CREATE "abrir_menu"

        self.label_Modificar = ctk.CTkLabel(self.frame,
            text="¿Qué deseas hacer?",
            text_color="#5C3317",
            font=("Arial Black", 50))
        self.label_Modificar.pack(pady=(190, 0))

        self.btn_altas = ctk.CTkButton(self.frame,
                               text="Altas",
                               **self.estilo,
                               command=self.abrir_altas)
        self.btn_altas.pack(pady=(30,0))

        self.btn_bajas = ctk.CTkButton(self.frame,
                               text="Bajas",
                               **self.estilo,
                               command=self.abrir_bajas)
        self.btn_bajas.pack(pady=(30,0))

        self.btn_cambios = ctk.CTkButton(self.frame,
                               text="Cambios",
                               **self.estilo,
                               command=self.abrir_cambios)
        self.btn_cambios.pack(pady=(30,0))

        self.btn_consultas = ctk.CTkButton(self.frame,
                               text="Consultas",
                               **self.estilo,
                               command=self.abrir_consultas)
        self.btn_consultas.pack(pady=(30,0))

        self.btn_modificar = ctk.CTkButton(self.frame,
                               text="Modificar Estructura",
                               **self.estilo,
                               command=self.abrir_estructura)
        self.btn_modificar.pack(pady=(30,0))


app = Cafeteria()                                                                            #CREATE THE APPLICATION INSTANCE 
