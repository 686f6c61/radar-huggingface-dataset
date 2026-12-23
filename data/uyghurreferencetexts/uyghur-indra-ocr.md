# UyghurReferenceTexts/uyghur-indra-ocr

## Resumen

uyghur-indra-ocr es un modelo de reconocimiento óptico de caracteres (OCR) especializado en texto impreso en uigur con escritura árabe, desarrollado por el proyecto independiente UyghurReferenceTexts. Se trata de un ajuste fino (finetune) del modelo Indra OCR de Datalab, orientado a la preservación lingüística de una lengua de bajos recursos mediante la digitalización de diccionarios y libros impresos en uigur.

El modelo se distribuye en formato ONNX y está diseñado para ejecutarse de forma totalmente offline en una CPU convencional, sin necesidad de GPU. Su innovación principal es un lector de líneas en escritura árabe reentrenado sobre 4.078 imágenes de línea verificadas manualmente, complementado con un pequeño modelo de lenguaje de secuencias de letras construido a partir de diccionarios digitalizados propios.

Es relevante ahora porque demuestra que es posible mejorar drásticamente la precisión OCR en lenguas de bajos recursos con volúmenes de datos muy reducidos (60 páginas) y cómputo modesto, reduciendo los errores de letras del 0,83 % al 0,04 % en las páginas de prueba del diccionario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OCR basado en Indra OCR (lector de líneas en escritura árabe) con modelo de lenguaje de secuencias de letras |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa imágenes de línea, no texto con ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el modelo base se distribuye en formato ONNX) |
| Idiomas soportados | uigur (ug), escritura árabe |
| Licencia | datalab-openrail-m (AI Pubs OpenRAIL-M modificada); scripts en Apache 2.0 |
| Formato de pesos | ONNX (rec_rtl.onnx, lm_rtl.npz, meta.json) |

## Arquitectura y entrenamiento

El modelo parte de los pesos de Indra OCR v1.2.0 de Datalab. El componente principal modificado es `rec_rtl.onnx`, el lector de líneas en escritura árabe, que se reentrenó durante 30 épocas sobre 4.078 imágenes de línea extraídas de 60 páginas del diccionario explicativo uigur de 2011. Cada línea fue verificada manualmente contra la página original, y algunas aparecen dos veces (una desde la página escaneada y otra desde la página enderezada). Se añade además `lm_rtl.npz`, un pequeño modelo de lenguaje de secuencias de letras (hasta 5 letras) construido a partir de texto digitalizado propio del diccionario ortográfico de 2009 y del diccionario explicativo de 2011, cuyos parámetros se configuran en `meta.json` bajo `lm_params`.

El resto de archivos `.onnx` y `lm.npz` son los originales de Datalab sin cambios. Los scripts de la carpeta `tools` son propios del proyecto. No se incluyen las imágenes de página ni las etiquetas de línea por estar las obras bajo derechos de autor. El modelo no es compatible con `transformers`: requiere el paquete `indra-ocr` (probado con la versión 1.3.1).

## Capacidades

- Reconocimiento OCR de texto impreso en uigur con escritura árabe, línea a línea.
- Ejecución offline en CPU convencional mediante ONNX Runtime.
- Procesamiento por lotes de carpetas de imágenes de página, generando un archivo de texto con una línea por línea impresa.
- Modo `--mixed` para listas de palabras que combinan uigur con chino o inglés, separando columnas con tabuladores.
- Herramienta de enderezado de páginas curvadas cerca del lomo (`tools/straighten.py`).
- Conversión automática de números circulados (① ② ③) que el modelo reconoce como ١ ٢ ٣.
- Integración con el comando estándar de Indra (`indra-ocr page.png --model-dir . --format text --no-math`).
- No dispone de tool calling, capacidades de agente, visión general ni razonamiento multi-paso: es un modelo específico de OCR.

## Casos de uso

- Digitalización de diccionarios uigur impresos: el modelo lee páginas completas de diccionarios explicativos y ortográficos, produciendo texto alineado línea a línea; su entrenamiento específico sobre páginas de diccionario reduce los errores de letras al 0,04 % y los errores de entradas (headwords) a 0 de 107 en las páginas de prueba.
- Preservación lingüística en archivos y bibliotecas: instituciones con colecciones de libros uigur pueden digitalizar volúmenes completos en hardware modesto (CPU) sin conexión a internet, lo que facilita la conservación de material en una lengua de bajos recursos.
- Procesamiento de listas de vocabulario bilingües: con la opción `--mixed`, el modelo separa columnas de uigur y chino o inglés en listas de palabras impresas, útil para construir glosarios y bases de datos léxicas.
- Digitalización de libros de historia y textos generales: el modelo mantiene un 0,3 % de palabras erróneas en un libro de historia de 17 páginas (0,03 % con la corrección de líneas de corte), lo que lo hace adecuado para digitalizar libros impresos con nitidez.
- Corrección y normalización ortográfica asistida: el modelo de lenguaje de secuencias de letras integrado favorece la ortografía posterior a 2009, útil para normalizar textos digitalizados de ediciones recientes.
- Flujos de trabajo en entornos sin GPU: al ejecutarse en CPU con ONNX Runtime, puede desplegarse en portátiles, servidores sin acelerador o entornos aislados, integrándose en scripts de procesamiento por lotes de carpetas de escaneos.
- Investigación en OCR de lenguas de bajos recursos: el repositorio GitHub incluye scripts de entrenamiento y resultados completos de test, sirviendo de base reproducible para adaptar Indra OCR a otras escrituras o lenguas con pocos datos.

## Benchmarks y rendimiento

Resultados publicados por el autor (solo letras; espacios, puntuación y números de acepción no se cuentan; ninguna página de prueba se usó en entrenamiento):

| Prueba | Indra original 1.3.1 | Este modelo |
|---|---|---|
| Diccionario explicativo uigur 2011, 8 páginas: letras erróneas | 0,83 % | 0,04 % |
| Mismas páginas: entradas (headwords) erróneas | 28 de 107 | 0 de 107 |
| Mismas páginas: números de acepción, * y ← erróneos | 75 de 109 | 3 de 109 |
| Libro de historia, 17 páginas: palabras erróneas | 2,6 % | 0,3 % (0,03 % con la corrección de líneas de corte) |

La puntuación del diccionario corresponde al libro con el que se entrenó el modelo; el libro de historia muestra el rendimiento esperable en otro libro impreso con nitidez. No se han medido otras fuentes tipográficas ni escaneos de baja calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está pensado para ejecutarse en CPU sin GPU.
- GPU recomendadas: no aplica; el autor indica ejecución offline en una CPU convencional.
- Cabe en cualquier equipo con Python 3.10 o superior y CPU; no requiere GPU de consumo.
- Opciones de despliegue: ONNX Runtime mediante el paquete `indra-ocr` (probado con 1.3.1) y los scripts `tools/indra_book.py` y `tools/straighten.py`; no es un modelo de `transformers`, por lo que no se despliega con vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| uyghur-indra-ocr | OCR (finetune de Indra OCR) | uigur (árabe) | datalab-openrail-m | ONNX | Especializado en uigur; ejecución en CPU; 0,04 % de letras erróneas en diccionario |
| Indra OCR (datalab-to/indra-ocr) | OCR multimodal | Multilingüe (incluye árabe) | datalab-openrail-m | ONNX / paquete indra-ocr | Modelo base; 0,83 % de letras erróneas en el mismo diccionario uigur |
| gheyret/UyghurOCR | OCR para uigur | uigur | no disponible | no disponible | Trabajo abierto previo citado por el autor |
| WarisWorks/uyghur-ocr | OCR para uigur | uigur | no disponible | no disponible | Trabajo abierto previo citado por el autor |

## Limitaciones y advertencias

- Los números circulados (① ② ③) se reconocen como ١ ٢ ٣; el script `indra_book.py` los revierte, pero el uso directo del modelo no lo hace.
- El modelo de lenguaje se construyó solo con ortografía posterior a 2009, por lo que en libros antiguos puede inclinarse hacia la grafía nueva.
- El modelo copia el texto tal como está impreso, incluidos los errores de imprenta.
- Puntos débiles conocidos: palabras latinas y fórmulas dentro de frases en uigur, marcas de tono del pinyin, transcripción fonética entre corchetes, chino sin `--mixed`, espacios alrededor de guiones y longitud de las rayas.
- No se han medido otras fuentes tipográficas ni escaneos de baja calidad.
- La licencia AI Pubs OpenRAIL-M modificada restringe el uso comercial por parte de empresas grandes y de competidores de Datalab, e incluye términos sobre el texto producido (secciones 6 a 8); quien use o comparta el modelo debe cumplirla, incluidas las restricciones de uso del anexo A.
- No es un modelo de `transformers`; requiere el paquete `indra-ocr` y Python 3.10 o superior.
- El proyecto es independiente y no está respaldado por Datalab.
- No se incluyen imágenes de página ni etiquetas de línea por derechos de autor, lo que limita la reproducibilidad completa del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/UyghurReferenceTexts/uyghur-indra-ocr
- Repositorio GitHub: https://github.com/UyghurReferenceTexts/uyghur-indra-ocr
- Resultados detallados: https://github.com/UyghurReferenceTexts/uyghur-indra-ocr/blob/main/docs/results.md
- DOI: https://doi.org/10.5281/zenodo.25554930
- Modelo base Indra OCR: https://huggingface.co/datalab-to/indra-ocr
- Repositorio Indra OCR: https://github.com/datalab-to/indra
- Datalab: https://www.datalab.to
- gheyret/UyghurOCR: https://github.com/gheyret/UyghurOCR
- WarisWorks/uyghur-ocr: https://github.com/WarisWorks/uyghur-ocr
- Dataset relacionado: https://huggingface.co/datasets/UyghurReferenceTexts/uyghur-headword-lists
