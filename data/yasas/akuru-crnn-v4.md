# yasas/akuru-crnn-v4

## Resumen

akuru-crnn-v4 es un modelo de reconocimiento óptico de caracteres (OCR) especializado en líneas de texto impreso en cingalés (sinhala), desarrollado por el usuario yasas y publicado en Hugging Face. Se trata de una red neuronal convolucional recurrente (CRNN) con decodificación CTC de tan solo 4,99 millones de parámetros (unos 20 MB), diseñada explícitamente para ejecutarse en dispositivos móviles. El modelo recibe como entrada una imagen en escala de grises de una única línea de texto y devuelve la cadena Unicode correspondiente en forma normalizada NFC.

El problema que resuelve es concreto: la digitalización de textos impresos en cingalés, un idioma con escasa cobertura en herramientas OCR comerciales y de código abierto. El modelo reconoce tanto letras cingalíes como caracteres latinos, dígitos y puntuación, e incluye el carácter ZWJ (U+200D) necesario para representar correctamente las ligaduras y formas consonánticas complejas del cingalés (yansaya, rakaransaya, repaya y letras en contacto).

Su relevancia radica en la combinación de tamaño reducido, precisión elevada sobre texto impreso real (1,50 % de CER en el conjunto de test de líneas impresas) y una licencia permisiva CC BY 4.0, lo que lo hace adecuado para integrarse en aplicaciones móviles de digitalización de libros, documentos legales y publicaciones periódicas en cingalés sin necesidad de infraestructura de GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN: CNN estilo VGG de 7 bloques + LSTM bidireccional de 2 capas + capa lineal, con decodificación CTC |
| Parámetros totales | 4.991.815 (aproximadamente 5,0 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de imagen de 48 px de alto y anchura de 320, 640 o 960 px (buckets) |
| Tipos de cuantización | No disponible (los pesos se distribuyen en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | Cingalés (si), con letras latinas, dígitos y puntuación |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (tres shards con índice `model.safetensors.index.json`) |
| Número de clases | 167 (166 caracteres + blank CTC en el índice 0) |
| Entrada | Imagen en escala de grises, 48 px de alto, anchura 320/640/960 px con relleno blanco |
| Salida | Texto Unicode NFC, con ZWJ (U+200D) |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica: la imagen de la línea se recorta al contenido de tinta mediante umbralización de Otsu, se redimensiona a 48 px de alto y se rellena por la derecha hasta uno de tres buckets de anchura (320, 640 o 960 px). A continuación pasa por una CNN de 7 bloques estilo VGG que reduce la dimensión vertical en un factor de 16 y la horizontal en un factor de 4, seguida de una LSTM bidireccional de 2 capas con 256 unidades por dirección y una capa lineal final que produce puntuaciones por paso para 167 clases. La decodificación es CTC voraz: se toma la clase más probable en cada paso, se fusionan repeticiones y se eliminan los blanks.

El entrenamiento se realizó en dos fases. Primero, un modelo previo se entrenó exclusivamente con 500.000 líneas sintéticas generadas con HarfBuzz y aumentación agresiva (desenfoque, ruido, JPEG, perspectiva, iluminación, fondos, marcas de agua y líneas vecinas parciales), usando texto de Wikipedia en cingalés (CC BY-SA 4.0), de la porción cingalí de CC-100 y de una colección de noticias, con fuentes SIL OFL (Noto Sans/Serif Sinhala, Abhaya Libre, Yaldevi, Gemunu Libre, Stick No Bills, Maname, Google Sans) y fuentes del sistema macOS. Después, ese modelo se ajustó durante 3 épocas con 186.041 líneas impresas reales del split de entrenamiento de `pathnirvana/sinhala-pali-ocr-lines` (libros escaneados de 1870 a 2000, Tripitaka Buddha Jayanti y leyes de Sri Lanka de `avishadilhara/sinhala-ocr-lk-acts-1010`). Como las etiquetas reales no incluían ZWJ, el modelo previo eligió para cada grupo consonántico la grafía (simple, unida o en contacto) que mejor se ajustaba a la imagen. Se conservó el checkpoint con menor CER en el split de validación real (1,88 %). Ninguna página ni libro de los conjuntos de test se utilizó en entrenamiento.

## Capacidades

- Reconocimiento de texto impreso en cingalés a nivel de línea, devolviendo Unicode NFC.
- Reconocimiento de letras latinas, dígitos y puntuación mezclados con texto cingalí.
- Manejo correcto de ZWJ (U+200D) para ligaduras y formas consonánticas: yansaya (`ක්‍ය`), rakaransaya (`ක්‍ර`), repaya (`ර්‍ක`) y letras en contacto (`ක‍්ක`).
- Salida de texto junto con una puntuación de confianza por línea.
- Preprocesamiento integrado (recorte por umbral de Otsu, redimensionado y relleno) en el script autocontenido `akuru_crnn.py`, idéntico al código de entrenamiento.
- Inferencia ligera apta para dispositivos móviles gracias a sus 5 M de parámetros y 20 MB de pesos.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades de modelos generativos: es un modelo puramente discriminativo de imagen a texto.
- No soporta visión general, audio ni otros idiomas distintos del cingalés (salvo caracteres latinos y dígitos incrustados).

## Casos de uso

- Digitalización de libros impresos en cingalés: se detectan las líneas de cada página con un detector (por ejemplo, Apple Vision) y se pasa cada recorte al modelo; su CER de 1,50 % en líneas impresas reales lo hace adecuado para producir texto buscable a partir de escaneos de bibliotecas.
- Procesamiento de documentos legales de Sri Lanka: el modelo alcanza un 4,48 % de CER en 202 páginas de leyes de Sri Lanka (mediana de 1,44 % por página), lo que permite indexar y buscar legislación escaneada.
- Aplicación móvil de lectura asistida: al ejecutarse con solo 20 MB de pesos, puede integrarse en una app de teléfono que capture una foto, detecte líneas y transcriba texto cingalí sin conexión a servidores.
- Archivado de publicaciones periódicas y prensa histórica: los datos de entrenamiento incluyen libros escaneados desde la década de 1870, por lo que es útil para digitalizar colecciones de prensa y revistas antiguas en cingalés.
- Extracción de texto de carteles y rótulos: aunque es su punto más débil (4,76 % de CER en 77 líneas verificadas manualmente de carteles y letras de canciones), sigue siendo utilizable para señalética y capturas de pantalla con tipografías no decorativas.
- Construcción de corpus lingüísticos: la salida Unicode NFC con ZWJ correcto facilita la creación de corpus anotados para investigación en lingüística computacional del cingalés.
- Digitalización de textos en pali con escritura cingalí: con un CER de 9,69 % en páginas del Tripitaka (6,58 % ignorando ZWJ), puede emplearse como primera pasada en proyectos de digitalización de textos budistas, con revisión humana posterior.

## Benchmarks y rendimiento

| Conjunto de test | CER |
|---|---|
| Líneas impresas reales de libros no vistos, 12.368 líneas (split test de `pathnirvana/sinhala-pali-ocr-lines`) | 1,50 % (62,8 % de líneas exactas) |
| Leyes de Sri Lanka, 202 páginas (`avishadilhara/sinhala-ocr-lk-acts-1010`) | 4,48 % (mediana por página 1,44 %) |
| Páginas de libro: Buddha Jayanti Tripitaka Sinhala / impresión de 1964 / impresión de 2007 (100 páginas cada uno) | 7,16 % / 6,30 % / 5,91 % |
| Páginas del Buddha Jayanti Tripitaka en pali (86 páginas) | 9,69 % (6,58 % ignorando ZWJ) |
| Líneas sintéticas de validación (10.000) | 0,77 % |
| `Ransaka/sinhala_synthetic_ocr-large` (3.986 líneas) | 0,15 % |
| 77 líneas verificadas manualmente de letras de canciones y fotos de carteles | 4,76 % |

No se han publicado resultados comparativos con otros modelos OCR en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 5 M de parámetros y pesos en safetensors de unos 20 MB, el modelo cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, en GPUs integradas y en GPUs consumer como RTX 3060, RTX 4090 o equivalentes. En servidores, cualquier A100 o H100 lo ejecuta sin aprovechar su capacidad.
- Cabe en cualquier GPU consumer y en dispositivos móviles (el autor lo diseñó explícitamente para teléfono).
- Opciones de despliegue: el repositorio incluye `akuru_crnn.py`, autocontenido, con carga, preprocesamiento y decodificación CTC voraz; requiere PyTorch, NumPy, OpenCV y safetensors. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo CRNN de OCR).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Idiomas | Licencia | Contexto / entrada |
|---|---|---|---|---|---|
| akuru-crnn-v4 (yasas) | CRNN + CTC para OCR de líneas | 5,0 M | Cingalés | CC BY 4.0 | Imagen de línea, 48 px de alto |
| Tesseract (cingalés) | OCR clásico con LSTM | No disponible | Multilingüe, incluye cingalés | Apache 2.0 | Imagen de página o línea |
| `Ransaka/sinhala_synthetic_ocr-large` | OCR (referenciado como conjunto de test) | No disponible | Cingalés | No disponible | No disponible |
| Apple Vision (OCR del sistema) | OCR propietario | No disponible | Multilingüe | Propietaria | Imagen de página |

No se dispone de datos de rendimiento comparativos publicados entre estos modelos en la información proporcionada; el único dato cruzado es que akuru-crnn-v4 obtiene un 0,15 % de CER sobre el conjunto de 3.986 líneas de `Ransaka/sinhala_synthetic_ocr-large`, lo que indica un buen ajuste a datos sintéticos, pero no permite comparar directamente con ese modelo.

## Limitaciones y advertencias

- Solo texto impreso: no reconoce escritura manuscrita.
- Trabaja a nivel de línea, no de página: requiere un detector de líneas externo (los resultados de página del autor usan `VNDetectTextRectanglesRequest` de Apple Vision).
- Las líneas más anchas de 960 px a 48 px de alto (tras un factor de compresión de hasta 0,8x) deben dividirse antes de pasarlas al modelo.
- Rendimiento más débil en tipografías decorativas, rótulos y capturas de letras de canciones, ya que los datos reales de entrenamiento son principalmente impresión de libros y textos legales.
- Letras poco frecuentes como ඬ se confunden a menudo con ඩ.
- El pali escrito en grafía cingalí se lee peor que el cingalés, porque sus referencias siguen convenciones ortográficas distintas.
- Riesgo de alucinación: como todo modelo CTC, puede producir caracteres plausibles en regiones ambiguas o ruidosas; la puntuación de confianza devuelta permite filtrar líneas dudosas.
- Sesgos: el modelo está sesgado hacia el dominio de libros y textos legales impresos; su rendimiento fuera de ese dominio (señalética, pantallas, tipografías decorativas) es notablemente inferior.
- Licencia CC BY 4.0: permite uso comercial, pero exige atribución al autor y a las fuentes de datos (Path Nirvana, avishadilhara, contribuyentes de Wikipedia en cingalés, CC-100 y las fuentes SIL OFL).
- No se documentan cuantizaciones ni formatos alternativos de pesos, lo que limita su uso en runtimes distintos de PyTorch sin conversión manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yasas/akuru-crnn-v4
- Dataset de líneas OCR cingalí-pali: https://huggingface.co/datasets/pathnirvana/sinhala-pali-ocr-lines
- Dataset de leyes de Sri Lanka: https://huggingface.co/datasets/avishadilhara/sinhala-ocr-lk-acts-1010
- Dataset sintético de referencia: https://huggingface.co/datasets/Ransaka/sinhala_synthetic_ocr-large
