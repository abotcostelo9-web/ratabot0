import asyncio
import random
from playwright.async_api import async_playwright

# 🔢 TRUCO HACKER: Tiempos de espera impares para evadir radares anti-bot
TIEMPOS_IMPARES = [3, 5, 7, 11]

# 🪤 El diccionario de migajas que saldremos a cazar con desesperación
FRASES_CLAVE = [
    "alguien tiene formato", 
    "urgente necesito contrato", 
    "pasen plantilla de excel", 
    "ayuda para redactar",
    "modelo de carta"
]

async def simular_comportamiento_humano(page):
    """Mueve el navegador simulando que una persona real está leyendo."""
    # Elegimos un tiempo impar aleatorio de descanso
    espera = random.choice(TIEMPOS_IMPARES)
    print(f"🕵️‍♂️ Modo Sigilo: Esperando {espera} segundos para romper patrones...")
    await asyncio.sleep(espera)
    
    # Simular scroll (bajar la página flojamente)
    await page.evaluate("window.scrollBy(0, 300);")

async def procesar_publicacion(texto_post, enlace):
    """Analiza si el post es una migaja de oro para capturar."""
    texto_minúsculo = texto_post.lower()
    
    for frase in FRASES_CLAVE:
        if frase in texto_minúsculo:
            print("\n🚨 ¡🚨 ¡MIGAJA DE ORO DETECTADA! 🚨!🚨")
            print(f"📌 Frase ganadora: '{frase}'")
            print(f"🔗 Enlace del post: {enlace}")
            print(f"📝 Contenido: {texto_post}\n")
            return True
    return False

async def ejecutar_radar():
    async with async_playwright() as p:
        print("🚀 Levantando el Radar Cazador en modo oculto...")
        
        # Lanzamos un navegador real pero invisible (headless=True)
        browser = await p.chromium.launch(headless=True)
        
        # Truco de seguridad: Cambiar el User-Agent para parecer Windows 11 humano
        context = await browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
        
        page = await context.new_page()
        
        # SIMULACIÓN: Vamos a cargar una página de prueba (usaremos una web ligera)
        # En producción, aquí irá la URL de los foros o feeds que rastrearemos.
        print("🌐 Conectando al feed de la comunidad...")
        await page.goto("https://example.com") 
        await simular_comportamiento_humano(page)
        
        # Datos simulados de lo que el bot extraería al leer los posts de la página
        muro_publicaciones_simulado = [
            {"texto": "Hola vecinos, ¿alguien sabe a qué hora pasa el basurero por la av universitaria?", "link": "https://foro.com"},
            {"texto": "Buenas noches, URGENTE necesito contrato de alquiler simple para un cuarto, pasen porfa", "link": "https://foro.com"},
            {"texto": "Alguien que venda repuestos de moto lineal baratos en Los Olivos??", "link": "https://foro.com"},
            {"texto": "Por favor, alguien tiene formato de carta de renuncia con exoneración de 30 días??", "link": "https://foro.com"}
        ]
        
        # El radar empieza a masticar las publicaciones
        for post in muro_publicaciones_simulado:
            await procesar_publicacion(post["texto"], post["link"])
            await simular_comportamiento_humano(page)
            
        await browser.close()
        print("🔒 Ciclo de cacería terminado. Cerrando radar seguro.")

if __name__ == "__main__":
    # Ejecutar el bucle asíncrono de Python
    asyncio.run(ejecutar_radar())
