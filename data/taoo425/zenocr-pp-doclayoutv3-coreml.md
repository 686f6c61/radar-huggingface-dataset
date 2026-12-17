# Taoo425/zenocr-pp-doclayoutv3-coreml

## Resumen

`zenocr-pp-doclayoutv3-coreml` es una conversión a Core ML (formato `mlprogram`) del modelo de detección de layout documental PP-DocLayoutV3 de PaddlePaddle, publicada por el usuario Taoo425 como parte de la aplicación macOS ZenOCR. El modelo original está pensado para analizar la estructura de páginas de documentos (títulos, párrafos, tablas, fórmulas, imágenes, encabezados, pies, referencias, sellos, etc.) y devolver tanto las cajas delimitadoras de cada elemento como su orden de lectura. Esta versión empaqueta los pesos en float32 y añade las modificaciones necesarias para que la red sea convertible y numéricamente correcta bajo Core ML.

La relevancia de esta ficha radica en que permite ejecutar detección de layout documental completamente en local sobre Apple Silicon (macOS 14 o superior), sin depender de servicios en la nube ni de frameworks de Python en tiempo de inferencia. El repositorio ocupa aproximadamente 0,2 GB e incluye el paquete `.mlpackage` en dos formatos (Apple Archive y ZIP) junto con el script de conversión. La licencia es Apache 2.0, heredada del modelo original de PaddlePaddle.

Al tratarse de un modelo de visión para layout detection y no de un modelo de lenguaje, no dispone de parámetros de lenguaje natural, ventana de contexto textual ni capacidades generativas: su entrada es una imagen RGB de 800×800 y su salida son logits de clase, cajas normalizadas y logits de orden de lectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de layout documental basado en transformer con atención deformable multi-escala (PP-DocLayoutV3, familia DETR-like de PaddlePaddle) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada fija de imagen 800×800) |
| Tipos de cuantizacion | float32 (única precisión publicada en este repositorio) |
| Idiomas soportados | no disponible (modelo de visión; las etiquetas de clase están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML `mlprogram` empaquetado como `.mlpackage` (dentro de `.aar` Apple Archive LZFSE y `.zip`) |
| Modelo base | PaddlePaddle/PP-DocLayoutV3_safetensors (revisión `e4f489dc536556fc1be02b973ba06756e0d4a2ac`) |
| Entrada | `pixel_values` `[1, 3, 800, 800]` float32, RGB, redimensionado bicúbico sin preservar aspecto, dividido por 255, formato CHW |
| Salidas | `logits` `[1, 300, 25]` (aplicar sigmoid), `pred_boxes` `[1, 300, 4]` en `cx, cy, w, h` normalizados, `order_logits` `[1, 300, 300]` |
| Número de clases | 25 (abstract, algorithm, aside_text, chart, content, display_formula, doc_title, figure_title, footer, footer_image, footnote, formula_number, header, header_image, image, inline_formula, number, paragraph_title, reference, reference_content, seal, table, text, vertical_text, vision_footnote) |
| Requisito mínimo de despliegue | macOS 14 |
| Tamaño del repositorio | ~0,2 GB |

## Arquitectura y entrenamiento

El modelo subyacente, PP-DocLayoutV3, es un detector de objetos para documentos de la familia DETR: procesa la imagen mediante un backbone y un encoder con atención deformable multi-escala, y produce un conjunto fijo de 300 consultas (*queries*), cada una con logits de clase, una caja delimitadora normalizada y logits de orden de lectura entre pares de consultas (matriz 300×300). Esta formulación permite obtener en una sola pasada tanto la localización de los elementos como su secuencia de lectura, algo útil para reconstruir el flujo de un documento antes de aplicar OCR o extracción de contenido.

La conversión a Core ML no modifica los pesos. Para hacer la red convertible y correcta bajo Core ML se aplican cuatro reescrituras numéricamente equivalentes al código PyTorch original: (1) precomputar el *embedding* posicional sinusoidal 2D como constante; (2) evitar la asignación in-place por *slice* en la generación de anclas; (3) reescribir la atención deformable multi-escala para batch 1 y tensores de rango ≤ 5; y (4) calcular `mask_to_box_coordinate` como dos reducciones (ancho y luego alto) en lugar de `select → flatten → reduce`, porque en macOS 27 el backend CPU de Core ML devolvía resultados incorrectos (mayoritariamente ceros) con el patrón original mientras la GPU era correcta. Las funciones parcheadas están adaptadas de `modeling_pp_doclayout_v3.py` de Transformers (Apache 2.0). El entorno de conversión fijado es torch 2.15.0, transformers 5.26.0, coremltools 9.0, numpy 2.3.5 y Python 3.12.

No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento ni si hubo etapas de ajuste con RLHF o DPO, ya que esta ficha describe una conversión y no el entrenamiento del modelo original.

## Capacidades

- Detección de layout documental: identifica hasta 25 tipos de elementos (títulos, párrafos, tablas, fórmulas en línea y en bloque, imágenes, gráficos, encabezados, pies, notas al pie, referencias, sellos, texto vertical, etc.).
- Localización con cajas delimitadoras normalizadas (`cx, cy, w, h`) por cada consulta.
- Predicción del orden de lectura mediante `order_logits` `[1, 300, 300]`, lo que permite ordenar los elementos detectados sin heurísticas externas.
- Inferencia completamente en local en Apple Silicon mediante Core ML, con soporte para `.cpuOnly`, `.cpuAndGPU`, `.cpuAndNeuralEngine` y `.all`.
- Compatibilidad verificada con macOS 14 como objetivo mínimo de despliegue.
- No incluye capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni procesamiento multilingüe: es un modelo exclusivamente de visión para análisis estructural.
- El post-procesado (aplicación de sigmoid, umbral de puntuación, construcción del orden de lectura) no está dentro del modelo y debe implementarse aparte; la model card remite a `PPDocLayoutV3ImageProcessor.post_process_object_detection` de Transformers.

## Casos de uso

- Digitalización de documentos escaneados en macOS: la app puede pasar cada página como imagen 800×800 al modelo y obtener las cajas de cada bloque (texto, tabla, imagen, fórmula) para segmentar antes de lanzar OCR sobre cada región, evitando mezclar columnas o leer tablas como texto plano.
- Reconstrucción del orden de lectura en PDFs complejos: usando `order_logits` junto con las cajas detectadas, se puede reordenar el contenido de páginas con columnas, notas al pie o texto vertical para generar una transcripción lineal coherente.
- Extracción de tablas y fórmulas en pipelines documentales: al distinguir `table`, `display_formula`, `inline_formula` y `formula_number`, el sistema puede enrutar cada región a un extractor especializado (por ejemplo, un modelo de table structure recognition o un OCR matemático) en lugar de aplicar un OCR genérico.
- Archivado y clasificación de expedientes: detectar `header`, `footer`, `seal`, `reference` o `doc_title` permite extraer metadatos estructurales (cabeceras institucionales, sellos, títulos) para indexar documentos administrativos o legales sin abrir el contenido completo.
- Preprocesado para sistemas RAG sobre documentos: antes de trocear un documento en fragmentos para un índice vectorial, el detector de layout permite dividir por secciones lógicas (títulos, párrafos, referencias) y evitar cortes a mitad de tabla o fórmula.
- Aplicaciones de accesibilidad: la detección de bloques y su orden de lectura sirve para generar una descripción estructurada de la página que un lector de pantalla pueda recorrer en el orden correcto, útil en macOS para usuarios con discapacidad visual.
- Análisis de formularios y documentos financieros: la distinción entre `number`, `text`, `table` y `seal` facilita localizar campos numéricos y sellos en facturas o extractos bancarios procesados localmente por privacidad.
- Herramientas de anotación y revisión documental: los desarrolladores pueden usar las cajas y el orden de lectura como propuesta inicial en interfaces de etiquetado, reduciendo el trabajo manual de delimitar regiones en corpus de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta una verificación de equivalencia funcional: las detecciones son idénticas a las del modelo PyTorch sin parchear en 31 imágenes de prueba (27 páginas de documento más imágenes en blanco, negra, gris y de ruido) sobre todos los *compute units* (`.cpuOnly`, `.cpuAndGPU`, `.cpuAndNeuralEngine`, `.all`), probado en macOS 27 sobre Apple M2. No se proporcionan métricas como mAP, latencia o throughput.

## Requisitos de hardware

- VRAM/unified memory estimada: no disponible de forma explícita; el repositorio ocupa ~0,2 GB en float32, por lo que la huella en memoria del modelo es del orden de cientos de MB, a lo que hay que sumar la imagen de entrada (800×800×3 float32) y los tensores intermedios.
- GPU recomendadas: el modelo está pensado para Apple Silicon (verificado en Apple M2). No se documenta soporte para GPU NVIDIA ni CUDA.
- Cabe en hardware de consumo: sí, en equipos Apple Silicon con macOS 14 o superior; también puede ejecutarse en `.cpuOnly` si se prefiere.
- Opciones de despliegue: Core ML (`mlprogram`) mediante el runtime de Apple; el paquete se distribuye como `.mlpackage` dentro de `.aar` (extraíble con `aa extract` o el framework AppleArchive) y como `.zip`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. La model card solo confirma corrección numérica en todos los *compute units*, sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Taoo425/zenocr-pp-doclayoutv3-coreml` | Detector de layout documental (Core ML) | no disponible | Imagen 800×800 fija | Apache 2.0 | Hugging Face (este repo) |
| `PaddlePaddle/PP-DocLayoutV3_safetensors` | Detector de layout documental (PyTorch/safetensors) | no disponible | Imagen 800×800 fija | Apache 2.0 | Hugging Face |
| Otros detectores de layout (p. ej. modelos tipo LayoutLMv3, DiT, YOLO-doc) | Detección de layout | no disponible en esta ficha | Variable | variable | no disponible |

La comparativa se limita al modelo original de PaddlePaddle, del que esta conversión deriva directamente y con el que comparte pesos y arquitectura; la diferencia principal es el formato de despliegue (Core ML frente a PyTorch) y las cuatro reescrituras necesarias para Core ML. No se dispone de datos suficientes para comparar con otros detectores de layout de forma cuantitativa.

## Limitaciones y advertencias

- Es un modelo de visión para layout detection, no un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- El post-procesado (sigmoid, umbral de puntuación, construcción del orden de lectura) no está incluido en el paquete Core ML y debe implementarse por separado; la model card remite a `PPDocLayoutV3ImageProcessor.post_process_object_detection` de Transformers.
- La entrada está fijada a 800×800 sin preservar el aspecto de la imagen original (redimensionado bicúbico), lo que puede distorsionar documentos muy alargados o muy apaisados y afectar a la precisión en esos casos.
- La tabla de índices de clase del repositorio (25 clases) no coincide exactamente con el `id2label` de Transformers, que fusiona algunas clases (5/15 → formula, 8/9 → footer, 12/13 → header, 22/23 → text); usar la tabla de la model card para interpretar los logits.
- En macOS 27 se detectó un fallo en el backend CPU de Core ML con el patrón `select → flatten → reduce_min` original; la conversión lo evita, pero conviene validar en la versión de macOS objetivo antes de desplegar en producción.
- No se han publicado métricas de precisión (mAP, recall) ni de latencia; la única validación reportada es de equivalencia numérica frente al modelo PyTorch en 31 imágenes.
- Requiere macOS 14 o superior; no es portable a Linux, Windows o GPU NVIDIA sin reconversión.
- La licencia Apache 2.0 permite uso comercial, pero al ser una obra derivada de PP-DocLayoutV3 conviene conservar los avisos de licencia y la atribución al proyecto original de PaddlePaddle.
- No se dispone de información sobre sesgos del modelo ni sobre su comportamiento en idiomas distintos del inglés en las etiquetas de clase.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Taoo425/zenocr-pp-doclayoutv3-coreml
- Modelo base: https://huggingface.co/PaddlePaddle/PP-DocLayoutV3_safetensors
- Documentación de PaddlePaddle sobre PP-DocLayoutV3: no disponible en la información proporcionada
- Paper o blog del modelo original: no disponible en la información proporcionada
- Repositorio de la aplicación ZenOCR: no disponible en la información proporcionada
