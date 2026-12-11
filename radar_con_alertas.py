import asyncio
import html
import random
import requests
from playwright.async_api import async_playwright

# 🔑 CREDENCIALES DE SEGURIDAD PRIVADAS (recuerda renovar el token en BotFather tras probar)
TELEGRAM_TOKEN = "9025632525:AAG06UR91HcXbFRhMtvwRH7tkS20hAhDEgM"
CHAT_ID = "8900528933"

TIEMPOS_IMPARES = [3, 5, 7, 11]

FRASES_CLAVE = [
    "alguien tiene formato",
    "urgente necesito contrato",
    "pasen plantilla de excel",
    "ayuda para redactar",
    "modelo de carta"
]

def enviar_alerta_telegram(frase, contenido, enlace):
    """Envía un mensaje estructurado directo al celular."""
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"

    frase_segura = html.escape(frase)
    contenido_seguro = html.escape(contenido)
    enlace_seguro = html.escape(enlace)

    mensaje = (
        f"🚨 <b>¡MIGAJA DE ORO DETECTADA!</b> 🚨\n\n"
        f"📌 <b>Frase clave:</b> <code>{frase_segura}</code>\n"
        f"🔗 <b>Enlace del post:</b> <a href=\"{enlace_seguro}\">Ir a la publicación</a>\n\n"
        f"📝 <b>Contenido:</b>\n<i>{contenido_seguro}</i>\n\n"
        f"🎯 <i>Copiar link de WhatsApp y pegar de inmediato en la publicación.</i>"
    )

    payload = {
        "chat_id": CHAT_ID,
        "text": mensaje,
        "parse_mode": "HTML",
        "disable_web_page_preview": True
    }

    try:
        response = requests.post(url, json=payload, timeout=10)
        if response.status_code == 200:
            print("📲 Alerta enviada con éxito a tu Telegram.")
        else:
            print(f"⚠️ Telegram rechazó el mensaje. Código {response.status_code}: {response.text}")
    except Exception as e:
        print(f"❌ Error de conexión de red con Telegram: {e}")

async def simular_comportamiento_humano(page):
    espera = random.choice(TIEMPOS_IMPARES)
    print(f"🕵️‍♂️ Modo Sigilo: Esperando {espera} segundos...")
    await asyncio.sleep(espera)
    await page.evaluate("window.scrollBy(0, 300);")

async def procesar_publicacion(texto_post, enlace):
    texto_minusculo = texto_post.lower()
    for frase in FRASES_CLAVE:
        if frase in texto_minusculo:
            print(f"\n🎯 Coincidencia hallada: '{frase}'. Disparando alerta...")
            enviar_alerta_telegram(frase, texto_post, enlace)
            return True
    return False

async def ejecutar_radar():
    async with async_playwright() as p:
        print("🚀 Inicializando motor asíncrono con alertas móviles...")
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
        page = await context.new_page()

        print("🌐 Monitoreando la red en la sombra...")
        await page.goto("https://example.com")
        await simular_comportamiento_humano(page)

        # Simulación de extracción viva
        muro_publicaciones = [
            {"texto": "Hola, ¿alguien sabe dónde arreglan licuadoras por Jr. Carabaya?", "link": "https://facebook.com"},
            {"texto": "Buenas noches gente, urgente necesito contrato de alquiler simple para local de ropa porfa", "link": "https://facebook.com"},
            {"texto": "Por favor, alguien tiene formato de carta de renuncia simple que me pase por WhatsApp?", "link": "https://facebook.com"}
        ]

        for post in muro_publicaciones:
            await procesar_publicacion(post["texto"], post["link"])
            await simular_comportamiento_humano(page)

        await browser.close()
        print("🔒 Ciclo cerrado de forma segura.")

if __name__ == "__main__":
    asyncio.run(ejecutar_radar())