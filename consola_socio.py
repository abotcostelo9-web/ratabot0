import re
import tkinter as tk
from tkinter import messagebox, scrolledtext
from fpdf import FPDF

class PDF_Con_Seguridad(FPDF):
    def __init__(self, con_marca_de_agua=False, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.con_marca_de_agua = con_marca_de_agua

    def header(self):
        self.set_font('Arial', 'B', 10)
        self.set_text_color(120, 120, 120)
        self.cell(0, 10, 'DOCUMENTO FORMAL DIGITAL - PROCESAMIENTO EXPRESS', 0, 1, 'R')
        
        # 🛡️ TRUCO DE SEGURIDAD: Inyectar marca de agua gigante si es la muestra
        if self.con_marca_de_agua:
            self.set_font('Arial', 'B', 32)
            self.set_text_color(240, 200, 200) # Color rojo/rosado suave de alerta
            # Guardar posición original
            x, y = self.get_x(), self.get_y()
            # Escribir texto inclinado o cruzado en el fondo
            self.start_transform()
            self.rotate(35, 50, 150)
            self.text(30, 140, "VISTA PREVIA - REQUIERE YAPE")
            self.text(45, 190, "PROHIBIDA SU IMPRESIÓN")
            self.stop_transform()
            # Restaurar posición para el texto real
            self.set_xy(x, y)
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.set_text_color(150, 150, 150)
        self.cell(0, 10, f'Página {self.page_no()}', 0, 0, 'C')

def fabricar_sistema_bifasico(texto_crudo):
    patron_nombre = r"1\.\s*Nombre\s*Completo:\s*(.*)"
    patron_dni = r"2\.\s*Número\s*de\s*DNI:\s*(\d+)"
    patron_negocio = r"3\.\s*Nombre\s*de\s*tu\s*Negocio\s*/\s*Institución:\s*(.*)"
    patron_distrito = r"4\.\s*Distrito\s*/\s*Ciudad:\s*(.*)"
    
    try:
        nombre = re.search(patron_nombre, texto_crudo, re.IGNORECASE).group(1).strip()
        dni = re.search(patron_dni, texto_crudo, re.IGNORECASE).group(1).strip()
        negocio = re.search(patron_negocio, texto_crudo, re.IGNORECASE).group(1).strip()
        distrito = re.search(patron_distrito, texto_crudo, re.IGNORECASE).group(1).strip()
        
        cuerpo_comun = (
            f"Por medio de la presente, yo, {nombre}, identificado con documento de identidad "
            f"DNI N° {dni}, me dirijo a su despacho con el debido respeto para hacer de conocimiento "
            f"el inicio de las actividades del establecimiento comercial '{negocio}', ubicado dentro de la "
            f"jurisdicción de {distrito}.\n\n"
            f"Agradezco de antemano la atención brindada a la presente solicitud, quedando a su entera disposición "
            f"para las verificaciones de ley correspondientes."
        )

        # ARCHIVO 1: Generar la Muestra con Candado (Para enviar primero)
        pdf_muestra = PDF_Con_Seguridad(con_marca_de_agua=True)
        pdf_muestra.add_page()
        pdf_muestra.set_font("Arial", size=11)
        pdf_muestra.cell(0, 10, "Lima, 10 de diciembre de 2026", ln=1, align='R')
        pdf_muestra.ln(10)
        pdf_muestra.set_font("Arial", 'B', 11)
        pdf_muestra.cell(0, 6, "Señor Alcalde del Distrito / Autoridad Competente", ln=1)
        pdf_muestra.set_font("Arial", size=11)
        pdf_muestra.cell(0, 6, f"Jurisdicción de {distrito}", ln=1)
        pdf_muestra.cell(0, 6, "Presente.-", ln=1)
        pdf_muestra.ln(8)
        pdf_muestra.set_font("Arial", 'B', 11)
        pdf_muestra.write(6, "ASUNTO: ")
        pdf_muestra.set_font("Arial", size=11)
        pdf_muestra.write(6, "Presentación formal y registro de actividades comerciales.\n")
        pdf_muestra.ln(10)
        pdf_muestra.multi_cell(0, 6, cuerpo_comun)
        pdf_muestra.ln(30)
        pdf_muestra.set_font("Arial", 'B', 11)
        pdf_muestra.cell(0, 5, "_______________________", ln=1, align='C')
        pdf_muestra.cell(0, 5, nombre, ln=1, align='C')
        pdf_muestra.output(f"MUESTRA_CON_CANDADO_{dni}.pdf")

        # ARCHIVO 2: Generar el Documento Original Limpio (Guardar para el Yape)
        pdf_final = PDF_Con_Seguridad(con_marca_de_agua=False)
        pdf_final.add_page()
        pdf_final.set_font("Arial", size=11)
        pdf_final.cell(0, 10, "Lima, 10 de diciembre de 2026", ln=1, align='R')
        pdf_final.ln(10)
        pdf_final.set_font("Arial", 'B', 11)
        pdf_final.cell(0, 6, "Señor Alcalde del Distrito / Autoridad Competente", ln=1)
        pdf_final.set_font("Arial", size=11)
        pdf_final.cell(0, 6, f"Jurisdicción de {distrito}", ln=1)
        pdf_final.cell(0, 6, "Presente.-", ln=1)
        pdf_final.ln(8)
        pdf_final.set_font("Arial", 'B', 11)
        pdf_final.write(6, "ASUNTO: ")
        pdf_final.set_font("Arial", size=11)
        pdf_final.write(6, "Presentación formal y registro de actividades comerciales.\n")
        pdf_final.ln(10)
        pdf_final.multi_cell(0, 6, cuerpo_comun)
        pdf_final.ln(30)
        pdf_final.set_font("Arial", 'B', 11)
        pdf_final.cell(0, 5, "_______________________", ln=1, align='C')
        pdf_final.cell(0, 5, nombre, ln=1, align='C')
        pdf_final.cell(0, 5, f"DNI: {dni}", ln=1, align='C')
        pdf_final.output(f"DOCUMENTO_FINAL_{dni}.pdf")
        
        messagebox.showinfo("🔒 SISTEMA BLINDADO ACTIVADO", 
                            f"Se han creado 2 archivos en tu carpeta:\n\n"
                            f"1. MUESTRA_CON_CANDADO_{dni}.pdf (Mándale este)\n"
                            f"2. DOCUMENTO_FINAL_{dni}.pdf (Guárdalo hasta que yapee)")
        
    except AttributeError:
        messagebox.showerror("ERROR DE FORMATO", "El texto no cumple con la estructura.")

# INTERFAZ
ventana = tk.Tk()
ventana.title("BÚNKER DEL SOCIO - GENERADOR ANTIESTAFAS")
ventana.geometry("600x500")
ventana.configure(bg="#1a1a1a")

lbl_titulo = tk.Label(ventana, text="FÁBRICA RATACAZADOR CON FILTRO ANTIESTAFAS", font=("Arial", 12, "bold"), fg="#ff3333", bg="#1a1a1a")
lbl_titulo.pack(pady=10)

txt_box = scrolledtext.ScrolledText(ventana, width=65, height=15, bg="#2a2a2a", fg="#ffffff", insertbackground="white")
txt_box.pack(pady=10)

def procesar_boton():
    texto_ingresado = txt_box.get("1.0", tk.END)
    fabricar_sistema_bifasico(texto_ingresado)

btn_generar = tk.Button(ventana, text="🔒 GENERAR AMBOS PDFs (CON Y SIN CANDADO) 🔒", font=("Arial", 10, "bold"), bg="#ff3333", fg="#ffffff", command=procesar_boton, cursor="hand2")
btn_generar.pack(pady=15)

ventana.mainloop()
