from bs4 import BeautifulSoup
from deep_translator import GoogleTranslator
import os

# --- CONFIGURACIÓN ---
archivo_entrada = 'voices_html.html'
archivo_salida = 'letras_bilingue.txt'
idioma_destino = 'es' 

print("--- Iniciando proceso Bilingüe ---")

try:
    # 1. VERIFICAR Y LEER ARCHIVO
    if not os.path.exists(archivo_entrada):
        raise FileNotFoundError(f"No se encontró '{archivo_entrada}'")

    with open(archivo_entrada, 'r', encoding='utf-8') as f:
        html_content = f.read()

    # 2. LIMPIAR HTML
    soup = BeautifulSoup(html_content, 'html.parser')
    texto_sucio = soup.get_text(separator='\n')
    # Filtramos líneas vacías
    lineas_originales = [linea.strip() for linea in texto_sucio.splitlines() if linea.strip()]

    print(f"Se encontraron {len(lineas_originales)} líneas. Generando archivo dual...")

    # 3. TRADUCIR Y FORMATEAR
    traductor = GoogleTranslator(source='auto', target=idioma_destino)
    contenido_final = []

    # Encabezado del archivo
    contenido_final.append("COMPARACIÓN DE LETRAS (Original / Traducción)\n" + "="*50 + "\n")

    for i, linea_orig in enumerate(lineas_originales, 1):
        # Traducimos
        traduccion = traductor.translate(linea_orig)
        
        # Creamos el bloque de texto con formato visual
        bloque = f"{linea_orig}\n>> {traduccion}\n"
        
        contenido_final.append(bloque)
        
        # Mostramos progreso en pantalla
        print(f"Procesando {i}/{len(lineas_originales)}: {linea_orig[:20]}...")

    # 4. GUARDAR
    with open(archivo_salida, 'w', encoding='utf-8') as f:
        f.write('\n'.join(contenido_final))

    print("-" * 30)
    print(f"¡Listo! Abre el archivo '{archivo_salida}' para ver el resultado.")

except Exception as e:
    print(f"\nError: {e}")