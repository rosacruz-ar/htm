from bs4 import BeautifulSoup
import os

# Nombre del archivo de entrada y salida
input_file = 'voices_html.html'
output_file = 'letras_limpias_py.txt'

try:
    # 1. Leer el archivo HTML
    with open(input_file, 'r', encoding='utf-8') as f:
        html_content = f.read()

    # 2. Parsear el HTML
    soup = BeautifulSoup(html_content, 'html.parser')

    # 3. Extraer el texto separando los bloques con saltos de línea
    texto_sucio = soup.get_text(separator='\n')

    # 4. Limpiar líneas vacías y espacios extra
    lineas = [linea.strip() for linea in texto_sucio.splitlines() if linea.strip()]
    texto_limpio = '\n'.join(lineas)

    # 5. Guardar en el nuevo archivo .txt
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(texto_limpio)

    print(f"¡Listo! El texto ha sido guardado en '{output_file}'")

except FileNotFoundError:
    print(f"Error: No se encontró el archivo '{input_file}'. Asegúrate de que esté en la misma carpeta.")
except Exception as e:
    print(f"Ocurrió un error: {e}")