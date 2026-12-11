import os
from fpdf import FPDF

class PDF_Formal(FPDF):
    def header(self):
        # Configurar margen superior limpio
        self.set_font('Arial', 'B', 10)
        self.set_text_color(120, 120, 120)
        self.cell(0, 10, 'DOCUMENTO FORMAL DIGITAL - PROCESAMIENTO EXPRESS', 0, 1, 'R')
        self.ln(5)

    def footer(self):
        # Pie de página blindado
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.set_text_color(150, 150, 150)
        self.cell(0, 10, f'Página {self.page_no()}', 0, 0, 'C')

def generar_carta_invitacion(nombre_cliente, negocio_cliente, distrito_cliente, autoridad):
    pdf = PDF_Formal()
    pdf.add_page()
    
    # Configuración de tipografía ejecutiva (Arial)
    pdf.set_font("Arial", size=11)
    
    # 1. Fecha (Alineada a la derecha)
    pdf.cell(0, 10, f"Lima, 10 de diciembre de 2026", ln=1, align='R')
    pdf.ln(10)
    
    # 2. Destinatario (Negrita)
    pdf.set_font("Arial", 'B', 11)
    pdf.cell(0, 6, f"Señor {autoridad}", ln=1)
    pdf.set_font("Arial", size=11)
    pdf.cell(0, 6, f"Municipalidad Distrital de {distrito_cliente}", ln=1)
    pdf.cell(0, 6, "Presente.-", ln=1)
    pdf.ln(8)
    
    # 3. Asunto
    pdf.set_font("Arial", 'B', 11)
    pdf.write(6, "ASUNTO: ")
    pdf.set_font("Arial", size=11)
    pdf.write(6, "Invitación de honor a ceremonia de inauguración comercial.\n")
    pdf.ln(10)
    
    # 4. Cuerpo de la carta (Con interlineado limpio)
    cuerpo_texto = (
        f"Es un grato honor dirigirme a su despacho para saludarlo cordialmente a nombre de la comunidad "
        f"de emprendedores locales. El motivo de la presente es extenderle una invitación formal para que nos "
        f"acompañe en la ceremonia de inauguración de nuestro nuevo establecimiento, '{negocio_cliente}', "
        f"el cual abrirá sus puertas para impulsar el desarrollo económico de nuestro querido distrito.\n\n"
        f"Atentamente, el ciudadano {nombre_cliente} queda profundamente agradecido por su atención, "
        f"esperando contar con su distinguida presencia en este importante evento para nuestra comunidad."
    )
    
    # El método multi_cell evita que el texto se salga de los márgenes
    pdf.multi_cell(0, 6, cuerpo_texto)
    pdf.ln(30)
    
    # 5. Línea de firma centrada de forma matemática
    pdf.set_font("Arial", 'B', 11)
    pdf.cell(0, 5, "_______________________", ln=1, align='C')
    pdf.cell(0, 5, nombre_cliente, ln=1, align='C')
    pdf.set_font("Arial", size=10)
    pdf.cell(0, 5, f"Representante de {negocio_cliente}", ln=1, align='C')
    
    # Guardar el PDF en tu carpeta
    nombre_archivo = f"Carta_Invitacion_{nombre_cliente.replace(' ', '_')}.pdf"
    pdf.output(nombre_archivo)
    print(f"✅ ¡Producto blindado creado con éxito!: {nombre_archivo}")

# SIMULACIÓN: Esto es lo que el bot extraería de WhatsApp
if __name__ == "__main__":
    # Datos de prueba simulados
    datos_recibidos_en_whatsapp = {
        "nombre": "Nick Chantal",
        "negocio": "Tecnologías del Sur",
        "distrito": "Jesús María",
        "autoridad": "Alcalde del Distrito"
    }
    
    generar_carta_invitacion(
        nombre_cliente=datos_recibidos_en_whatsapp["nombre"],
        negocio_cliente=datos_recibidos_en_whatsapp["negocio"],
        distrito_cliente=datos_recibidos_en_whatsapp["distrito"],
        autoridad=datos_recibidos_en_whatsapp["autoridad"]
    )

