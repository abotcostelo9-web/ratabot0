import urllib.parse

def generar_enlace_captura(numero_telefono, tipo_documento):
    """
    Genera un enlace de WhatsApp estructurado para que el cliente 
    rellene sus datos de forma ordenada y sin descuadres.
    """
    # Limpia espacios, guiones o signo '+' por si acaso
    numero_limpio = "".join(filter(str.isdigit, str(numero_telefono)))

    # Asegura el código de país de Perú (51) sin el signo +
    if not numero_limpio.startswith("51"):
        numero_limpio = "51" + numero_limpio

    # Texto base que el cliente verá listo para enviar en su chat de WhatsApp
    texto_base = (
        f"¡Hola! Vi tu publicación y quiero mi {tipo_documento} Express en PDF listo para imprimir. "
        f"Aquí te dejo los datos para rellenar la plantilla:\n\n"
        f"1. Nombre Completo:\n"
        f"2. Número de DNI:\n"
        f"3. Nombre de tu Negocio / Institución:\n"
        f"4. Distrito / Ciudad:\n\n"
        f"*(Por favor, rellena los campos sin borrar las líneas para procesar tu PDF de inmediato)*"
    )

    # Codificamos el texto para que sea seguro para una URL web
    texto_codificado = urllib.parse.quote(texto_base, safe="")
    
    # Formato oficial corto de WhatsApp
    enlace_final = f"https://wa.me/{numero_limpio}?text={texto_codificado}"
    
    print(f"\n🔗 ENLACE GENERADO PARA: {tipo_documento.upper()}")
    print("--------------------------------------------------")
    print(enlace_final)
    print("--------------------------------------------------\n")
    
    return enlace_final

if __name__ == "__main__":
    # 📱 Reemplaza esto con tu número de WhatsApp real (9 dígitos)
    TU_NUMERO_WHATSAPP = "929439316" 
    
    # Generamos el enlace de prueba para contratos de alquiler
    generar_enlace_captura(TU_NUMERO_WHATSAPP, "Contrato de Alquiler")