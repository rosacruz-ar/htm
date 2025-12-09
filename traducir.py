from bs4 import BeautifulSoup
from deep_translator import GoogleTranslator
import os

# CONFIGURACIÓN
archivo_entrada = 'voices_html.html'
archivo_salida = 'letras_traducidas.txt'
idioma_destino = 'es'  # 'es' para español, 'fr' para francés, etc.

print("--- Iniciando proceso ---")

try:
    # 1. LEER EL HTML
    if not os.path.exists(archivo_entrada):
        raise FileNotFoundError(f"No se encontró '{archivo_entrada}'")

    with open(archivo_entrada, 'r', encoding='utf-8') as f:
        html_content = f.read()

    # 2. EXTRAER TEXTO LIMPIO
    soup = BeautifulSoup(html_content, 'html.parser')
    # Extraemos y limpiamos líneas vacías
    texto_sucio = soup.get_text(separator='\n')
    lineas_originales = [linea.strip() for linea in texto_sucio.splitlines() if linea.strip()]

    print(f"Se encontraron {len(lineas_originales)} líneas. Traduciendo...")

    # 3. TRADUCIR LÍNEA POR LÍNEA
    # Inicializamos el traductor
    traductor = GoogleTranslator(source='auto', target=idioma_destino)
    
    lineas_finales = []
    
    for i, linea in enumerate(lineas_originales, 1):
        # Traducimos la línea
        traduccion = traductor.translate(linea)
        
        # Opcional: Guardar formato "Original -> Traducción" o solo traducción
        # Aquí guardaremos solo la traducción para que sea limpio
        lineas_finales.append(traduccion)
        
        # Imprimir progreso en consola (opcional)
        print(f"Procesando línea {i}/{len(lineas_originales)}...")

    # 4. GUARDAR ARCHIVO
    texto_completo = '\n'.join(lineas_finales)
    
    with open(archivo_salida, 'w', encoding='utf-8') as f:
        f.write(texto_completo)

    print("-" * 30)
    print(f"¡Éxito! Archivo guardado como '{archivo_salida}'")

except Exception as e:
    print(f"\nError: {e}")