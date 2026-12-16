# siliconwat/khmer-pali-ocr

## Resumen

`siliconwat/khmer-pali-ocr` es un modelo OCR basado en Tesseract 5.5.2 (motor LSTM de Tesseract, no un transformer) desarrollado por el usuario `siliconwat`, especializado en la lectura de texto en escritura khmer correspondiente a dos lenguas: pali (`pi`) y khmer (`km`). Su caso de uso principal es la digitalización de la edición del Tipitaka del Instituto Budista (Phnom Penh, 1927-1969), donde cada apertura contiene la hoja en pali y su traducción al khmer, ambas impresas en escritura khmer.

El modelo se presenta como un afinado (*fine-tuning*) del modelo `khm` de Tesseract (`tessdata_best`, Apache-2.0), lo que explica su licencia Apache-2.0. Se distribuye en dos variantes de pesos: `khm-pali.traineddata` (completa) y `khm-pali-int.traineddata` (compacta, 1,0 MB, apta para ejecución en navegador mediante tesseract.js). El repositorio ocupa 0,0 GB y no incluye pesos en formato safetensors ni GGUF, sino ficheros `.traineddata` propios de Tesseract.

La relevancia del proyecto es metodológica: el autor documenta protocolo de evaluación con páginas reservadas (*held-out*), compara contra la versión anterior y advierte de un sesgo conocido de los lectores OCR genéricos basados en modelos de lenguaje, que tienden a "corregir" lecturas camboyanas hacia la recensión birmana (CST). No obstante, el modelo tiene un uso muy limitado, con 0 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tesseract 5.5.2, motor LSTM de reconocimiento de líneas (no transformer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (opera línea a línea en modo `--psm 13`) |
| Tipos de cuantizacion | no disponible (pesos `.traineddata`; variante compacta `-int` de 1,0 MB) |
| Idiomas soportados | km (khmer), pi (pali) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.traineddata` (Tesseract); compatible con tesseract.js |

## Arquitectura y entrenamiento

El modelo no es una red neuronal generativa sino un modelo de reconocimiento óptico de caracteres de Tesseract, entrenado con la herramienta `tesstrain` (commit `405346a`) sobre Tesseract 5.5.2 y con el modo de normalización khmer (Indic). Se parte del modelo `khm` de `tessdata_best` y se afina en dos iteraciones documentadas.

La primera versión (2026-11-20) se entrenó con 73.663 líneas impresas emparejadas con la transcripción manual del autor: 33.658 líneas de pali procedentes de 2.031 páginas (15.953 tecleadas línea a línea y 17.705 alineadas con un verificador que alcanzó un 98,5% de coincidencia exacta) y 40.005 líneas de khmer de 2.257 páginas. En 372 páginas se empleó un modelo de lenguaje únicamente para localizar los cortes de línea, manteniendo siempre las etiquetas de texto del transcriptor. La segunda versión (2026-11-23) se reafinó durante 100.000 iteraciones sobre 73.588 de esas líneas más 35.000 líneas sintéticas generadas con `text2image` en tres tipografías khmer adicionales (Khmer OS Muol Pali y Khmer OS Metal Chrieng a 14 y 13 pt, y Ang Taso a 12 pt), con la mitad de las muestras degradadas para simular capturas de PDF en móvil (página de 300 dpi reducida a 1.130 píxeles de ancho, la mitad en JPEG). El checkpoint se seleccionó sobre 10.858 líneas reservadas.

Cuatro volúmenes (13, 25, 45 y 83) y todas las páginas de test quedaron excluidos del entrenamiento, incluidas las líneas sintéticas derivadas de ellos. Las reglas, páginas de test y predicciones se registraron antes del entrenamiento. Las imágenes de página usadas en el entrenamiento no se han publicado.

## Capacidades

- Reconocimiento OCR de texto impreso en escritura khmer, tanto en pali como en khmer.
- Lectura línea a línea en modo de línea única de Tesseract (`--psm 13`), con diccionarios desactivados (`load_system_dawg=0`, `load_freq_dawg=0`).
- Funcionamiento sin conexión y sin subida de imágenes mediante tesseract.js en navegador.
- Procesamiento de PDF, escaneos y fotografías a través de la aplicación web del autor.
- No soporta generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües más allá de los dos idiomas declarados.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Digitalización del Tipitaka del Instituto Budista: el modelo está entrenado específicamente sobre la edición de Phnom Penh (1927-1969) y lee ambas hojas de cada apertura (pali y traducción khmer) con una tasa de error de caracteres del 1,4% y 1,1% respectivamente en páginas reservadas, por lo que es adecuado para proyectos de preservación de esa edición concreta.
- Integración en visores web de textos canónicos: la variante compacta `khm-pali-int.traineddata` (1,0 MB) puede cargarse con tesseract.js y ejecutar OCR íntegramente en el cliente, sin enviar imágenes a un servidor, lo que resulta útil para archivos monásticos o académicos con requisitos de privacidad.
- Reimpresiones de la edición tipografiadas en Taiwán (2009-2014): el modelo fue evaluado en 38 páginas de pali y 36 de khmer de esa reimpresión con errores del 1,1% y 1,3%, por lo que sirve para digitalizar copias modernas del mismo texto.
- Comentarios pali impresos en tipografía Ang Taso: en 30 páginas de aṭṭhakathā y ṭīkā el error mediano fue del 2,2%, lo que lo hace utilizable para digitalizar comentarios canónicos, aunque con revisión humana dado el tamaño reducido de la muestra.
- Digitalización de impresiones khmer de 2009: con 14 páginas evaluadas y un 1,1% de error, es una opción razonable para digitalizar tiradas recientes en escritura khmer, siempre que se valide contra el original.
- Flujos de transcripción asistida con verificación humana: dado que el modelo comete errores sistemáticos derivados de los hábitos del transcriptor (por ejemplo, ត donde la impresión muestra គ), encaja en un pipeline donde un revisor compara la salida con la imagen antes de publicar el texto.

## Benchmarks y rendimiento

Los datos publicados corresponden a porcentaje mediano de caracteres erróneos por página frente a la transcripción humana, medido el 2026-11-24 sobre páginas nunca vistas en entrenamiento:

| Test | Paginas | Esta version | Compacta (`-int`) | Primera version (compacta) |
|---|---|---|---|---|
| Edicion, hoja pali (volumenes 13, 25, 45, 83) | 80 | 1,4% | 1,4% | 1,7% |
| Edicion, hoja khmer (mismos volumenes) | 80 | 1,1% | 1,0% | 1,1% |
| Reimpresion tipografiada en Taiwan (2009-14), hoja pali | 38 | 1,1% | 1,1% | 2,5% |
| Reimpresion de Taiwan, hoja khmer | 36 | 1,3% | 1,3% | 2,3% |
| Comentarios pali impresos (aṭṭhakathā y ṭīkā, Ang Taso) | 30 | 2,2% | 2,3% | 4,4% |
| Impresion khmer de 2009 | 14 | 1,1% | 1,2% | 1,5% |

Notas metodológicas del autor: las páginas de la reimpresión se puntúan contra la transcripción de la misma página de la edición (emparejadas por número de página; se excluyeron 6 de 80 páginas sin correspondencia). Los comentarios y las páginas de 2009 son muestras pequeñas (30 y 14 páginas). En la primera versión, 1 de 47 lecturas camboyanas conocidas se convirtió a la forma de la recensión CST; esa prueba no se ha repetido en esta versión. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- El modelo no requiere GPU: Tesseract 5.5.2 ejecuta el reconocimiento LSTM en CPU.
- La variante completa `khm-pali.traineddata` y la compacta `khm-pali-int.traineddata` (1,0 MB) caben en cualquier equipo, incluidos dispositivos móviles y navegadores.
- GPU recomendadas: no aplica; no se ha documentado aceleración por GPU.
- Despliegue mediante la CLI de Tesseract (`tesseract line.png - --tessdata-dir . -l khm-pali --psm 13 -c load_system_dawg=0 -c load_freq_dawg=0`), mediante tesseract.js en navegador o a través de la aplicación web `ocr.siliconwat.dev`.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje en formato safetensors o GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `siliconwat/khmer-pali-ocr` | Tesseract LSTM afinado | km, pi | Apache-2.0 | Hugging Face (0 descargas, 1 like) | Afinado desde `khm` de tessdata_best; 1,4% / 1,1% de error en la edición |
| `siliconwat/khmer-pali-ocr-cc0` | Tesseract entrenado desde cero | km, pi | CC0 | Hugging Face | Solo la tipografía de la edición; elección por licencia y precisión |
| `tessdata_best` khmer (`khm`) | Tesseract LSTM base | km | Apache-2.0 | Repositorio tesseract-ocr | Modelo de partida; no cubre pali específicamente |
| Tesseract `khm` estándar (`tessdata`) | Tesseract LSTM | km | Apache-2.0 | Repositorio tesseract-ocr | Modelo generalista de menor tamaño |

No se dispone de cifras comparativas de error de caracteres para `tessdata_best` khmer ni para el modelo CC0 del mismo autor en la información proporcionada.

## Limitaciones y advertencias

- Evaluado únicamente sobre la edición de Phnom Penh y tres impresiones concretas; otras impresiones no se han probado y las fotografías tomadas con móvil no se han medido.
- Aprendido a partir de la transcripción de una sola persona, por lo que hereda algunos de sus hábitos (por ejemplo, ត donde la impresión muestra គ). Conviene verificar la salida contra la imagen.
- Las notas al pie (tipografía más pequeña) están infrarrepresentadas en el entrenamiento y los volúmenes del Vinaya son los de peor rendimiento.
- La lectura de página completa sin un localizador de líneas independiente no se ha medido.
- El modelo no conoce la recensión birmana CST; en la versión anterior se documentó 1 caso de 47 en el que una lectura camboyana se convirtió a la forma CST. Esa prueba no se ha repetido en la versión actual.
- Las imágenes de página usadas en el entrenamiento no se han publicado.
- Licencia Apache-2.0: permite uso comercial con atribución y conservación del aviso de licencia; el modelo deriva de `tessdata_best` (`khm`), también Apache-2.0.
- Al ser un modelo OCR, no genera texto libre ni razona; su uso en producción debe limitarse a transcripción con revisión humana.
- El repositorio tiene 0 descargas y 1 like, sin pipeline declarado en Hugging Face, lo que indica un proyecto de nicho sin validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/siliconwat/khmer-pali-ocr
- Variante CC0: https://huggingface.co/siliconwat/khmer-pali-ocr-cc0
- Commit de la primera versión: https://huggingface.co/siliconwat/khmer-pali-ocr/tree/b8b8336de356257792e2cea60a2de4ca0584a678
- Tesseract `tessdata_best`: https://github.com/tesseract-ocr/tessdata_best
- tesseract.js: https://github.com/naptha/tesseract.js
- Aplicación web del autor: https://ocr.siliconwat.dev
