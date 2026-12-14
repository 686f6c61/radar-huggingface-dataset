# small-models-for-glam/historic-newspaper-photo-detector-dfine

## Resumen

El Historic Newspaper Photograph Detector — D-FINE-Medium es un modelo de detección de objetos de clase única, entrenado específicamente para localizar fotografías impresas en páginas escaneadas de periódicos de los siglos XIX y XX. Lo desarrolla el colectivo small-models-for-glam dentro del ámbito GLAM (galerías, bibliotecas, archivos y museos), y parte del checkpoint ustc-community/dfine-medium-coco, afinado sobre una mezcla de páginas históricas estadounidenses y europeas. Resuelve un problema concreto de digitalización patrimonial: separar las fotografías reales (semitono, rotograbado, fotograbado) de otros elementos gráficos como grabados, viñetas, caricaturas, mapas y gráficos, que el modelo debe ignorar de forma explícita.

La arquitectura es D-FINE (DFineForObjectDetection), un transformer de detección con 19,4 millones de parámetros que opera a una resolución de entrada de 1024×1024 y devuelve cajas delimitadoras con una única clase, photograph. El repositorio incluye pesos nativos en safetensors para transformers, un modelo ONNX en FP32 de 75 MB y un script predict.py con utilidades de post-proceso para extracción masiva en archivos.

Su relevancia actual radica en que permite automatizar la extracción de ilustraciones fotográficas a escala de archivo completo, con un coste computacional bajo (ejecutable en CPU) y una licencia permisiva Apache-2.0. El modelo forma parte de una familia con dos variantes: la versión RF-DETR, recomendada por defecto por su mayor precisión, y esta D-FINE, que prioriza la integración directa con transformers y la velocidad en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE (DFineForObjectDetection), transformer de detección de objetos |
| Parametros totales | 19,4 M (19.520.157 según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 1024×1024) |
| Tipos de cuantizacion | FP32 en ONNX; pesos safetensors nativos; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo visual; entrenado con páginas en inglés, francés, alemán y otras lenguas europeas, pero no procesa texto de forma nativa) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors), ONNX (onnx/model.onnx, 75 MB) |

## Arquitectura y entrenamiento

El modelo se basa en D-FINE, una familia de detectores que reformula la regresión de cajas como una transformación de distribución de probabilidad sobre coordenadas, lo que mejora la localización sin necesidad de mecanismos adicionales de refinamiento. El checkpoint parte de ustc-community/dfine-medium-coco y se afina para una única clase, photograph, a resolución 1024×1024. La cabeza de detección devuelve cajas y puntuaciones de confianza por cada fotografía detectada.

El entrenamiento combina anotaciones humanas del proyecto de la Library of Congress biglam/loc_beyond_words con páginas etiquetadas automáticamente de Europeana y otras colecciones públicas de periódicos (Teklia/Newspapers-finlam, ai-historian/german-newspaper-pages, biglam/britannica-illustrated-pages y NewsEye). Se incluyeron más de 4.900 páginas de negativos duros (páginas en blanco, escaneos degradados y páginas con bordes oscuros de escáner), junto con aumentos sintéticos de desvanecimiento, binarización a 1 bit y dobles páginas. El checkpoint seleccionado corresponde a la época 8, elegido mediante una puntuación compuesta sobre Beyond Words, EU-360 y las cinco colecciones adicionales. No se documenta el uso de RLHF ni DPO, algo esperable en un modelo de detección.

## Capacidades

- Detección de fotografías en páginas de periódico escaneadas: devuelve caja delimitadora (coordenadas xyxy en píxeles de la imagen original) y puntuación de confianza por cada fotografía.
- Reconocimiento de fotografías en semitono, rotograbado y fotograbado, incluidas las presentes en escaneos de microfilm en blanco y negro.
- Inclusión de reproducciones en semitono de pinturas y otras obras de arte impresas en reseñas de prensa.
- Exclusión explícita de xilografías, grabados, dibujos lineales, caricaturas, mapas y gráficos.
- Post-proceso integrado en predict.py: función apply_photo_guardrails que elimina cajas duplicadas o anidadas y filtra cajas grandes que cubren áreas en blanco.
- Ejecución en CPU mediante ONNX Runtime o mediante el backend nativo de transformers.
- Salida en JSON con cajas y puntuaciones, con opción de guardar una página anotada.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni procesamiento de lenguaje natural; es un detector visual puro.

## Casos de uso

- Extracción masiva de fotografías en archivos de prensa digitalizada: el modelo procesa páginas completas y devuelve las cajas de cada fotografía, lo que permite recortar y catalogar automáticamente las ilustraciones de una colección entera. Es adecuado por su bajo coste en CPU y su script de post-proceso pensado para lotes.
- Enriquecimiento de metadatos en bibliotecas digitales: a partir de las detecciones se pueden generar registros de presencia de fotografía por página, útiles para búsquedas facetadas y para la descripción archivística automatizada.
- Filtrado previo en pipelines de OCR: al identificar qué regiones son fotografías, se pueden excluir del OCR y evitar errores de reconocimiento en zonas sin texto, mejorando la calidad del texto extraído.
- Análisis de la evolución de la fotografía en prensa: la detección sistemática a lo largo de décadas permite estudiar cuándo y con qué frecuencia aparecen fotografías frente a grabados en distintas cabeceras y países.
- Digitalización de colecciones con microfilm degradado: el entrenamiento con negativos duros y aumentos de desvanecimiento y binarización hace que el modelo sea robusto ante escaneos de baja calidad, un escenario habitual en archivos históricos.
- Selección de material para exposiciones o publicaciones: localizar rápidamente fotografías relevantes dentro de un fondo permite priorizar la revisión humana y agilizar la curaduría.
- Investigación en humanidades digitales: la salida estructurada (cajas y puntuaciones) facilita estudios cuantitativos sobre la composición visual de la prensa histórica.

## Benchmarks y rendimiento

Evaluación sobre 8 archivos (1.703 páginas en total) con los filtros de post-proceso de predict.py. Max F1 es el mejor F1 entre los umbrales probados y puede diferir ligeramente del F1 a 0,55. El checkpoint D-FINE corresponde a la época 8, seleccionado con una puntuación compuesta.

| Archivo | Páginas | Fotos etiquetadas | AP@50 | Max F1 | Notas |
|---|---:|---:|---:|---:|---|
| EU-360 (6 bibliotecas Europeana) | 360 | 52 | 0,9122 | 0,8952 | 0 falsos positivos en páginas anteriores a 1890 con umbral 0,30 |
| US Beyond Words val (LoC, 1900–1922) | 712 | 879 | 0,8380 | 0,8186 | AP50:95 0,7244 (0,8505 AP@50 bruto); la verdad de referencia colaborativa de 2017 omite algunas fotos |
| Francés (Teklia/Newspapers-finlam) | 98 | 71 | 0,9439 | 0,9231 | Cabeceras francesas reservadas para evaluación |
| Alemán (ai-historian/german-newspaper-pages) | no disponible en el extracto | no disponible | no disponible | no disponible | Datos truncados en la información disponible |

La información proporcionada no incluye resultados completos para los ocho archivos; solo se detallan parcialmente los cuatro primeros.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo ONNX en FP32 ocupa 75 MB y los pesos safetensors son de tamaño similar, por lo que cabe holgadamente en cualquier GPU con al menos 1–2 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna; no requiere A100 ni H100. Una RTX 4090 o una GPU de gama media (RTX 3060, T4) son más que suficientes.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual e incluso en iGPU.
- Ejecución en CPU: viable y documentada; el modelo está pensado para correr en CPU con ONNX Runtime, lo que lo hace adecuado para servidores sin GPU.
- Opciones de despliegue: transformers (AutoModelForObjectDetection), ONNX Runtime, y el script predict.py con backends onnx o dfine. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector visual).
- Latencia y throughput: no se publican cifras concretas; el autor indica que D-FINE es más rápido en CPU que la variante RF-DETR (75 MB ONNX frente a 128 MB).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Historic Newspaper Photograph Detector — D-FINE-Medium (este) | 19,4 M | Imagen 1024×1024 | AP@50 0,84–0,94 según archivo; más rápido en CPU | Apache-2.0 | Hugging Face, ONNX + safetensors |
| Historic Newspaper Photograph Detector — RF-DETR (small-models-for-glam) | no disponible | no disponible | Mayor precisión según el autor; 0 falsos positivos en 261 páginas sin fotos; usado para extraer 99.086 fotografías en biglam/europeana-newspaper-photographs | Apache-2.0 | Hugging Face |
| D-FINE-Medium COCO (ustc-community/dfine-medium-coco) | ~19 M | Imagen 1024×1024 | Detección genérica de 80 clases COCO; no especializado en prensa histórica | Apache-2.0 | Hugging Face |

La comparativa se limita a las variantes de la misma familia y al modelo base, ya que la información disponible no incluye otros detectores especializados en patrimonio documental.

## Limitaciones y advertencias

- El autor recomienda RF-DETR como opción por defecto por su mayor precisión; D-FINE se ofrece por su integración nativa con transformers y su velocidad en CPU.
- El umbral de confianza afecta de forma directa al equilibrio entre falsos positivos y falsos negativos: umbrales altos (0,60–0,65) reducen falsos positivos en escaneos ruidosos pero pueden omitir fotografías desvaídas.
- La verdad de referencia del conjunto Beyond Words (crowdsourcing de 2017) omite algunas fotografías, por lo que las métricas de ese archivo pueden subestimar el rendimiento real.
- Algunos títulos de periódico aparecen tanto en entrenamiento como en evaluación en años distintos; no hay separación estricta por cabecera.
- El modelo excluye por diseño xilografías, grabados, dibujos lineales, caricaturas, mapas y gráficos; no debe usarse para detectar esos elementos.
- No procesa texto ni comprende el contenido semántico de las imágenes; es un detector de presencia y localización.
- No se documentan sesgos demográficos o geográficos específicos, pero el entrenamiento se concentra en prensa estadounidense y europea, lo que puede limitar su generalización a otras tradiciones tipográficas.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución; no se imponen restricciones adicionales conocidas.
- Para producción a gran escala conviene validar el umbral sobre una muestra de la colección propia antes de procesar el archivo completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/small-models-for-glam/historic-newspaper-photo-detector-dfine
- Variante RF-DETR: https://huggingface.co/small-models-for-glam/historic-newspaper-photo-detector-rfdetr
- Modelo base: https://huggingface.co/ustc-community/dfine-medium-coco
- Dataset de fotografías extraídas: https://huggingface.co/datasets/biglam/europeana-newspaper-photographs
- Dataset Library of Congress Beyond Words: https://huggingface.co/datasets/biglam/loc_beyond_words
- Dataset Europeana Newspapers Images: https://huggingface.co/datasets/biglam/europeana_newspapers_images
- Dataset Teklia Newspapers-finlam: https://huggingface.co/datasets/Teklia/Newspapers-finlam
- Dataset German Newspaper Pages: https://huggingface.co/datasets/ai-historian/german-newspaper-pages
- Dataset Britannica Illustrated Pages: https://huggingface.co/datasets/biglam/britannica-illustrated-pages
