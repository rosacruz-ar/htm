const fs = require('fs');
const path = require('path');

const inputFile = path.join(__dirname, 'voices_html.html');
const outputFile = path.join(__dirname, 'letras_limpias.txt');

fs.readFile(inputFile, 'utf8', (err, data) => {
    if (err) {
        console.error(`Error leyendo el archivo: ${err.message}`);
        return;
    }

    // 1. Reemplazar tags (<...>) por saltos de línea
    let texto = data.replace(/<[^>]*>/g, '\n');

    // 2. Decodificar entidades HTML básicas (opcional pero útil)
    texto = texto.replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&');

    // 3. Eliminar líneas vacías múltiples y espacios al inicio/final
    const lineasLimpias = texto
        .split('\n')
        .map(linea => linea.trim())
        .filter(linea => linea.length > 0)
        .join('\n');

    // 4. Guardar archivo
    fs.writeFile(outputFile, lineasLimpias, (err) => {
        if (err) {
            console.error(`Error guardando el archivo: ${err.message}`);
        } else {
            console.log(`¡Listo! El texto ha sido guardado en '${path.basename(outputFile)}'`);
        }
    });
});