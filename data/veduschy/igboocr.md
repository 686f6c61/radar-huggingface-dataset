# Veduschy/igboocr

## Resumen

IgboOCR v0.2 (preview) es un modelo OCR basado en Tesseract 5 para el idioma igbo, publicado por el usuario Veduschy dentro del denominado Igbo Project. Se trata de un archivo `ibo.traineddata` entrenado desde cero con `lstmtraining` de Tesseract 5.3.4, ya que Tesseract no dispone de un modelo nativo para igbo. El modelo cubre el alfabeto estandar igbo de 36 letras Onwu, incluidas las letras con punto (ị, ọ, ụ, ṅ) en forma NFC, ademas de letras inglesas, digitos, puntuacion y el simbolo ₦.

La relevancia del proyecto radica en que el igbo es un idioma de bajos recursos y las alternativas disponibles en Tesseract (como el modelo `yor` para yoruba) cometen una tasa de error en los puntos diacriticos del 23,2%, frente al 3,0% declarado para este modelo. Ademas, el modelo esta entrenado para leer fotografias de movil de paginas de libro sin necesidad de un paso previo de limpieza de imagen.

Se trata de una version preview: las metricas publicadas se midieron sobre lineas procedentes de los propios libros de entrenamiento, no sobre paginas reservadas para test, y el autor indica que la puntuacion definitiva llegara con la version v0.3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red LSTM de Tesseract 5 (`lstmtraining`), modelo OCR de un solo archivo `.traineddata` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica; modelo OCR por linea de imagen) |
| Tipos de cuantizacion | no disponible (el formato nativo es `ibo.traineddata` de Tesseract) |
| Idiomas soportados | igbo (`ig`); incluye letras inglesas, digitos, puntuacion y ₦ |
| Licencia | CC BY-SA 4.0 (pesos); Apache-2.0 (codigo del pipeline de entrenamiento) |
| Formato de pesos | `ibo.traineddata` (Tesseract 5); SHA-256: `00a732db9832af17b959b856c8bc891df325f59ccd2e990f2e3e4458d66eae90` |

## Arquitectura y entrenamiento

El modelo es un reconocedor de texto de Tesseract 5 entrenado con la herramienta `lstmtraining` (version 5.3.4) desde cero y en CPU, en dos sesiones que alcanzaron la iteracion 497.200. El pipeline de entrenamiento esta publicado en GitHub bajo licencia Apache-2.0.

Los datos de texto provienen de textos en igbo estandar, incluidos la Biblia en igbo y la Wikipedia en igbo (ambos con licencia CC BY-SA), ademas de otros textos en igbo. No se usaron libros del conjunto de test. Las lineas de entrenamiento se generaron con `text2image` a partir de 58 fuentes de licencia abierta (Liberation, DejaVu, Noto y otras) en estilos regular, cursiva y negrita, y se anadio un segundo conjunto con dano de tipo fotografico: desenfoque, cambios de trazo y ruido. Esta segunda parte explica la capacidad declarada de leer fotografias de movil sin preprocesado.

## Capacidades

- Reconocimiento de texto impreso en igbo estandar: las 36 letras Onwu, con las letras punteadas ị, ọ, ụ y ṅ en NFC.
- Reconocimiento de letras inglesas adicionales (c, q, x), digitos, puntuacion y el simbolo ₦.
- Manejo de los puntos diacriticos con una tasa de error declarada del 3,0% (frente al 23,2% del modelo `yor` de Tesseract).
- Lectura directa de fotografias de movil de paginas de libro, con tolerancia a desenfoque e impresion irregular, sin paso de limpieza previo.
- Salida de texto sin marcas de tono.
- Integracion con cualquier programa basado en Tesseract (OCRmyPDF, gImageReader, etc.) mediante el flag `-l ibo`.
- Demo en navegador disponible en Hugging Face Spaces, con procesado local en el dispositivo del usuario.

## Casos de uso

- Digitalizacion de libros en igbo: colocar `ibo.traineddata` en la carpeta `tessdata` y ejecutar `tesseract page.jpg out -l ibo` para convertir paginas escaneadas o fotografiadas en texto editable; el modelo esta entrenado especificamente para fotografias de movil sin preprocesado.
- Creacion de corpus para investigacion en procesamiento de lenguaje natural en igbo: extraer texto de libros y documentos impresos para alimentar modelos de lenguaje o sistemas de traduccion en un idioma de bajos recursos.
- Pipelines de OCR masivo con OCRmyPDF: aplicar OCR a PDFs escaneados en igbo para hacerlos buscables e indexables, aprovechando que el modelo funciona dentro del ecosistema Tesseract existente.
- Preservacion digital de patrimonio documental: digitalizar publicaciones historicas o religiosas en igbo (por ejemplo, textos biblicos) con un modelo que respeta las letras punteadas, criticas para la ortografia correcta del idioma.
- Extraccion de datos de documentos administrativos o comerciales: el soporte de digitos, puntuacion y el simbolo ₦ permite procesar recibos o formularios impresos en igbo.
- Aplicaciones de accesibilidad: integrar el modelo en lectores de documentos o herramientas de lectura asistida para usuarios de igbo, mediante la demo en navegador o la libreria Tesseract embebida.
- Procesamiento de imagenes de baja resolucion: el autor recomienda ampliar 2-3 veces las imagenes pequenas antes de la lectura, lo que permite usar el modelo en capturas de pantalla o escaneos de baja calidad.

## Benchmarks y rendimiento

Metricas declaradas sobre 984 lineas reales de dos libros en igbo fotografiados con movil. El autor advierte que estas lineas proceden de los libros de entrenamiento y que el texto de referencia contiene errores, por lo que deben leerse como orientativas y no como puntuacion de test.

| Modelo | Error de caracter | Error de palabra | Error de punto |
|---|---|---|---|
| IgboOCR v0.2 | 11,8% | 28,5% | 3,0% |
| Tesseract `yor` (yoruba) | 15,0% | 43,1% | 23,2% |

## Requisitos de hardware

- VRAM: no aplica; Tesseract es un motor OCR de CPU y el entrenamiento se realizo en CPU.
- GPU: no requiere GPU; funciona en cualquier CPU donde corra Tesseract 5.
- Cabe en cualquier equipo consumer, incluidos portatiles modestos y dispositivos embebidos.
- Despliegue: Tesseract 5 (CLI `tesseract page.jpg out -l ibo`), OCRmyPDF, gImageReader y cualquier programa basado en Tesseract; la demo en Hugging Face Spaces se ejecuta en el propio dispositivo del usuario.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Idioma | Error de caracter | Error de palabra | Error de punto | Licencia |
|---|---|---|---|---|---|
| IgboOCR v0.2 | Igbo | 11,8% | 28,5% | 3,0% | CC BY-SA 4.0 |
| Tesseract `yor` | Yoruba | 15,0% | 43,1% | 23,2% | no disponible en la informacion |
| Tesseract nativo igbo | Igbo | no existe | no existe | no existe | no aplica |

El modelo `yor` de Tesseract es la alternativa mas cercana disponible, segun el autor. Tesseract no dispone de modelo propio para igbo.

## Limitaciones y advertencias

- Version preview: las metricas se midieron sobre lineas de los libros de entrenamiento, no sobre paginas reservadas para test; la puntuacion de test llegara con v0.3.
- El error de caracter (11,8%) aun no alcanza el objetivo de menos del 5% fijado para versiones posteriores.
- El texto con marcas de tono se lee mal: los acentos sobre las letras confunden al modelo y los puntos pueden perderse.
- Las paginas a dos columnas pueden mezclar el contenido de ambas columnas.
- Las fuentes inusuales (decorativas o de display) producen muchos mas errores.
- Los bordes de pagina en fotografias pueden generar lineas basura.
- No soporta escritura manuscrita.
- En paginas borrosas aparecen errores de letra por pagina (por ejemplo, e leida como c, h como B).
- Licencia CC BY-SA 4.0 para los pesos: el uso comercial es posible, pero con obligacion de atribucion y de compartir bajo la misma licencia las obras derivadas; conviene revisar las implicaciones antes de integrarlo en productos propietarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Veduschy/igboocr
- Demo en navegador: https://huggingface.co/spaces/Veduschy/igboocr-demo
- Codigo del pipeline de entrenamiento (Apache-2.0): en GitHub, segun la model card (enlace no disponible en la informacion proporcionada)
