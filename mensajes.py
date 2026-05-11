import pandas as pd
import pyautogui as pg
import time
import random
import subprocess
import win32clipboard
from PIL import Image
import io
import os

# --- FUNCIÓN PARA COPIAR IMAGEN ---
def enviar_imagen_al_portapapeles(path):
    try:
        image = Image.open(path)
        output = io.BytesIO()
        image.convert("RGB").save(output, "BMP")
        data = output.getvalue()[14:]
        output.close()
        win32clipboard.OpenClipboard()
        win32clipboard.EmptyClipboard()
        win32clipboard.SetClipboardData(win32clipboard.CF_DIB, data)
        win32clipboard.CloseClipboard()
        return True
    except Exception as e:
        print(f"❌ Error al copiar imagen: {e}")
        return False

# --- CONFIGURACIÓN ---
csv_url = "https://docs.google.com/spreadsheets/d/1fX9CZbrEdLE6e7OJC2wuctOLPoN1sc2XjV3dLjYfVuk/export?format=csv"
data = pd.read_csv(csv_url).fillna('')

chrome_path = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
ruta_foto = r'C:\Users\rasef\Documents\WhatsApp Image 2026-02-11 at 14.11.25.jpeg'

print(f"🚀 Iniciando campaña humanizada para Crucianelli...")

for i in range(len(data)):
    # --- SIMULAR DESCANSO HUMANO ---
    # Cada 4 envíos, el "operador" se toma un descanso largo (2 a 4 minutos)
    if i > 0 and i % 4 == 0:
        espera_larga = random.randint(120, 240)
        print(f"☕ Pausa de seguridad: Esperando {espera_larga} segundos...")
        time.sleep(espera_larga)

    celular = str(data.loc[i, 'Celular']).strip()
    nombre = data.loc[i, 'Nombre']
    url_encuesta = "https://forms.gle/cKuZhCctfzpti1TG9"
    
    # Estructura del mensaje con saltos de línea explícitos para la escritura
    lineas_mensaje = [
        f"¡Hola {nombre}! 👋",
        "",
        "En Crucianelli valoramos tu garra y tu experiencia en el campo 🚜. ¡Por eso queremos premiarte! 🎁",
        "",
        "Completa nuestra breve encuesta de satisfacción y *llevate este increíble MERCH de regalo* (Set de asado + Botella termica Contigo) 🍖🥤.",
        "",
        "📝 Solo te va a llevar 2 minutos. ¡Ponete la camiseta del lider en siembra! 🏆",
        f"👉 {url_encuesta}",
        "",
        "🔔 Importante: Este contacto se utiliza unicamente para este fin. Si necesitas asistencia tecnica o comercial, por favor contactate con tu Concesionario oficial."
    ]

    # 1. Abrir Chat
    url = f"https://web.whatsapp.com/send?phone={celular}"
    subprocess.Popen([chrome_path, url])
    
    # 2. Tiempo de carga aleatorio (Simula que la persona mira el chat)
    espera_inicial = random.randint(25, 35)
    print(f"⏳ [{i+1}/{len(data)}] Cargando chat de {nombre}...")
    time.sleep(espera_inicial)
    
    # 3. Mover el mouse de forma errática y hacer clic
    pg.moveTo(700 + random.randint(-50, 50), 500 + random.randint(-50, 50), duration=random.uniform(0.8, 1.5))
    pg.click()
    time.sleep(random.uniform(1, 2))

    # 4. Pegar Imagen
    if enviar_imagen_al_portapapeles(ruta_foto):
        pg.hotkey('ctrl', 'v')
        time.sleep(random.uniform(4, 6)) # Tiempo para que cargue la previsualización

        # 5. ESCRIBIR LÍNEA POR LÍNEA
        print(f"✍️ Escribiendo mensaje para {nombre}...")
        for linea in lineas_mensaje:
            # Escribir la línea con velocidad variable
            pg.write(linea, interval=random.uniform(0.02, 0.08))
            
            # Para hacer el salto de línea sin enviar, usamos Shift + Enter
            pg.hotkey('shift', 'enter')
            
            # Pausa pequeña entre párrafos (como si pensara el siguiente bloque)
            time.sleep(random.uniform(0.3, 0.7))

        # 6. Pausa final antes de enviar (simula revisión visual)
        time.sleep(random.uniform(2, 4))
        pg.press('enter')
        print(f"✅ Enviado.")

    # 7. Cerrar pestaña y esperar un tiempo largo antes del siguiente
    time.sleep(random.uniform(3, 5))
    pg.hotkey('ctrl', 'w')
    
    espera_entre = random.randint(30, 60)
    print(f"💤 Siguiente envío en {espera_entre}s...")
    time.sleep(espera_entre)

print("\n🎉 Campaña finalizada con éxito.")