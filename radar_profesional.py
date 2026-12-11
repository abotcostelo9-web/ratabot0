import os
import asyncio
import random
import requests
from playwright.async_api import async_playwright
from dotenv import load_dotenv

# 🛡️ CARGAR EL ESCUDO DE CONFIGURACIÓN HIDDEN
load_dotenv()

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

INTERVALOS_IMPARES = [4, 7, 11, 15]

# Palabras clave peruanas nativas de desesperación digital
MIGAJAS_PRODUCCION = [
    "alguien tiene formato", 
    "urgente necesito contrato", 
    "pasen plantilla", 
    "ayuda para redactar", 
    "modelo de carta"
]

def enviar_alerta_telegram(frase, contenido_recortado, enlace):
    """Envía la migaja cazada directamente al celular del socio."""
    url = f"https://telegram.org{TELEGRAM_TOKEN}/sendMessage"
    
    mensaje = (
        f"🚨 *¡MIGAJA ENCONTRADA EN LA RED!* 🚨\n\n"
        f"📌 *Patrón detectado:* `{frase}`\n"
        f"🔗 *Post en vivo:* [Abrir Publicación]({enlace})\n\n"
        f"📝 *Texto:* \n_{contenido_recortado[:150]}..._\n\n"
        f"🎯 _Entra al link, pon tu wa.link y cobra tu Yape._"
    )
    
    payload = {
        "chat_id": CHAT_ID,
        "text": mensaje,
        "parse_mode": "Markdown",
        "disable_web_page_preview": True
    }
    try:
        response = requests.post(url, json=payload, timeout=10)
        if response.status_code == 200:
            print("📲 Notificación de cacería enviada a tu Telegram con éxito.")
        else:
            print(f"⚠️ Telegram devolvió error: {response.text}")
    except Exception as e:
        print(f"❌ Error al avisar al celular: {e}")

async def interceptar_y_ahorrar_datos(route):
    """Bloquea imágenes y estilos pesados para que tu proxy residencial gaste céntimos."""
    if route.request.resource_type in ["image", "media", "font", "stylesheet"]:
        await route.abort()
    else:
        await route.continue_()

async def procesar_y_masticar_html(html_puro, url_actual):
    """Analiza la estructura de texto limpia en busca de la mina de oro."""
    texto_minúsculo = html_puro.lower()
    
    for frase in MIGAJAS_PRODUCCION:
        if frase in texto_minúsculo:
            print(f"🎯 [BINGO]: Cliente pidiendo auxilio en: {url_actual}")
            # Mandamos la alerta al celular de inmediato con los datos reales
            enviar_alerta_telegram(frase, "Se detectó solicitud de formatos/cartas en el código de este nodo.", url_actual)
            return True
    return False

async def lanzar_radar_vivo(urls_objetivo):
    async with async_playwright() as p:
        print("🤖 Inicializando suite de cacería en sigilo total...")
        
        browser = await p.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        context = await browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
            locale="es-PE",
            timezone_id="America/Lima"
        )
        
        page = await context.new_page()
        await page.route("**/*", interceptar_y_ahorrar_datos)
        
        for url in urls_objetivo:
            try:
                print(f"🕵️‍♂️ Rastreando bajo el radar: {url}")
                # Entramos a los feeds indexados de los foros abiertos
                await page.goto(url, wait_until="domcontentloaded", timeout=25000)
                
                # Simular scroll flojo humano
                await page.evaluate(f"window.scrollBy(0, {random.choice([300, 500])});")
                
                html_puro = await page.content()
                await procesar_y_masticar_html(html_puro, url)
                
            except Exception as e:
                print(f"⚠️ Nodo omitido temporalmente: {e}")
                
            # Retardo asimétrico impar de protección contra bloqueos
            espera = random.choice(INTERVALOS_IMPARES)
            print(f" Enfriando motor por {espera} segundos...")
            await asyncio.sleep(espera)
            
        await browser.close()
        print("🔒 Ciclo completo de barrido terminado.")

if __name__ == "__main__":
    # 🌐 COORDENADAS REALES: Buscadores de hilos abiertos de foros peruanos y redes indexadas
    FUENTES_VIVAS = [
        "https://www.forosperu.net/temas/", 
        "https://www.forosperu.net/mensajes/" 
    ]
    
    asyncio.run(lanzar_radar_vivo(FUENTES_VIVAS))
