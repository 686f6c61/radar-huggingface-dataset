# tinylens/table-structure-detector-small

## Resumen

tinylens/table-structure-detector-small es un modelo de detección de objetos especializado en reconocer la estructura interna de una tabla a partir de su imagen. Devuelve cajas delimitadoras para seis clases: la tabla completa, sus columnas, sus filas, las cabeceras de columna, las cabeceras de fila proyectadas y las celdas con spanning (combinadas). Lo desarrolla el usuario tinylens y se publica bajo licencia Apache-2.0.

Se trata de un modelo muy compacto (3,75 millones de parámetros) derivado de D-FINE nano, inicializado desde los pesos de ustc-community/dfine-nano-coco y afinado exclusivamente sobre PubTables-1M y PubTables-v2. Su interés radica en la relación entre tamaño y precisión: con 3,7 M de parámetros alcanza un AP medio de 90,45 en PubTables-1M y 83,28 en PubTables-v2, superando a los modelos Table Transformer (TATR) de Microsoft, que tienen 28,8 M de parámetros, en el conjunto PubTables-v2.

El modelo no localiza tablas dentro de una página completa: espera como entrada una imagen de una sola tabla recortada con un margen pequeño. La estrategia de uso prevista es intersecar las filas y columnas detectadas para construir la rejilla de celdas y, después, aplicar OCR sobre cada celda. Está pensado para pipelines de document AI ligeros, con despliegue en CPU o en GPU de gama baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE nano (detector transformer con decodificacion fine-grained), basado en ustc-community/dfine-nano-coco |
| Parametros totales | 3.751.337 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen 960x960) |
| Tipos de cuantizacion | fp32 (ONNX, 18 MB) e int8 (ONNX, 14 MB) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8), config.json, preprocessor_config.json |

## Arquitectura y entrenamiento

El modelo es un D-FINE nano, una familia de detectores que refina las predicciones de cajas mediante un mecanismo de distribución fina (fine-grained distribution refinement) sobre un transformer de detección. Se inicializa desde los pesos de detección genérica de objetos de ustc-community/dfine-nano-coco y se afina para la tarea de reconocimiento de estructura de tablas, con seis clases de salida. La entrada es una imagen RGB normalizada a [0, 1] y redimensionada a 960x960 sin preservar la relación de aspecto. La salida son 300 consultas, cada una con una puntuación sigmoide por clase y una caja en coordenadas de centro, ancho y alto relativas a la imagen.

El entrenamiento se realizó únicamente sobre PubTables-1M (bsmock/pubtables-1m) y PubTables-v2 (kensho/PubTables-v2), ambos con licencia CDLA-Permissive-2.0. No se documenta en la información disponible el número de tokens ni detalles de RLHF o DPO, algo esperable en un modelo de visión. Una particularidad de diseño es que una misma consulta puede superar el umbral para más de una clase (por ejemplo, una fila de cabecera suele puntuar también como fila), lo cual es intencionado y debe tenerse en cuenta al filtrar detecciones.

## Capacidades

- Detección de la caja de la tabla completa en la imagen de entrada.
- Detección de filas y columnas individuales, lo que permite reconstruir la rejilla de celdas por intersección.
- Detección de cabeceras de columna (column header).
- Detección de cabeceras de fila proyectadas (projected row header).
- Detección de celdas con spanning (celdas combinadas que ocupan varias filas o columnas).
- Salida multi-etiqueta por consulta: una misma caja puede pertenecer a varias clases simultáneamente.
- Inferencia en CPU eficiente (46 ms por imagen en int8 ONNX según el autor) y despliegue en navegador mediante la demo pública.
- Compatibilidad con transformers (DFineForObjectDetection, sin código remoto) y con ONNX Runtime.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión por computador.

## Casos de uso

- Extracción de tablas en pipelines de document AI: se recibe una imagen de tabla ya recortada (por ejemplo, tras un detector de tablas de página completa), se ejecuta el modelo para obtener filas y columnas, se intersecan para generar la rejilla de celdas y se aplica OCR celda a celda para producir una tabla estructurada (CSV, JSON o DataFrame).
- Digitalización de tablas en artículos científicos: el modelo está entrenado sobre PubTables-1M, procedente de PubMed Central, por lo que es adecuado para tablas de publicaciones académicas con cabeceras y celdas combinadas.
- Procesamiento de tablas financieras y de informes largos: PubTables-v2 incluye tablas largas o anchas (30 o más filas o 12 o más columnas), escenario en el que el modelo mantiene un AP medio de 83,28 frente al 38,85 de TATR v1.
- Despliegue en el navegador o en el borde: con 14 MB en int8 ONNX y 46 ms por imagen en CPU, encaja en aplicaciones web que procesan documentos localmente sin enviar datos a un servidor, como demuestra la demo del autor.
- Extracción de tablas en entornos con recursos limitados: al caber en CPU y en GPU de consumo, permite procesar lotes de documentos en servidores sin GPU dedicada o en dispositivos de gama baja.
- Preprocesado para sistemas RAG sobre documentos: convertir tablas de PDF o imágenes en texto estructurado antes de indexarlo en un motor de búsqueda vectorial, usando la rejilla de celdas como base para la serialización.
- Automatización de auditorías de documentos: verificar la estructura de tablas en facturas, informes regulatorios o formularios escaneados, detectando cabeceras y celdas combinadas para validar que el OCR posterior se aplica en las regiones correctas.

## Benchmarks y rendimiento

Resultados del autor en AP estilo COCO (IoU 0,50:0,95, hasta 300 detecciones por imagen), media de las seis clases, sobre dos conjuntos de test:

| Modelo | Parametros | Licencia | PubTables-1M test AP medio (AP50) | PubTables-v2 test AP medio (AP50) | ms CPU / imagen |
|---|---|---|---|---|---|
| tinylens/table-structure-detector-small (este modelo) | 3,7 M | Apache-2.0 | 90,45 (94,92) | 83,28 (91,41) | 46 |
| tinylens/table-structure-detector-base | 10,2 M | Apache-2.0 | 95,58 (97,56) | 90,93 (95,77) | 122 |
| TATR v1 | 28,8 M | MIT | 89,74 (96,94) | 38,85 (66,95) | 140 |
| TATR v1.1-all | 28,8 M | MIT | 84,09 (96,20) | 78,93 (92,78) | 143 |
| TATR v1.1-pub | 28,8 M | MIT | 83,67 (96,07) | 79,58 (92,94) | 143 |
| TATR v1.1-fin | 28,8 M | MIT | 58,24 (79,59) | 58,79 (78,50) | 143 |

AP por clase en PubTables-1M test (datos parciales en la información disponible):

| Modelo | table | column | row | column header | projected row header | spanning cell |
|---|---|---|---|---|---|---|
| tinylens/table-structure-detector-small | 98,99 | 97,27 | 94,59 | 91,34 | 88,96 | 71,56 |

La clase más difícil es la de celdas con spanning (71,56 AP), seguida de las cabeceras de fila proyectadas. Los tiempos de CPU son orientativos y corresponden al modelo int8 ONNX con ONNX Runtime para los modelos tinylens y a PyTorch para TATR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 y en torno a 0,5 GB en int8; el modelo pesa 18 MB (fp32) y 14 MB (int8) en disco.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; funciona en A100, H100, RTX 4090, RTX 3060 y similares, aunque no las necesita.
- Cabe en cualquier GPU de consumo e incluso en CPU: 46 ms por imagen en int8 ONNX según el autor.
- Opciones de despliegue: ONNX Runtime (recomendado para CPU), transformers con DFineForObjectDetection, y exportación a otros runtimes ONNX compatibles; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de visión de este tipo.
- Latencia y throughput: 46 ms por imagen en CPU (int8 ONNX) y 122 ms para el modelo base de 10,2 M; el throughput en GPU no está documentado en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | AP medio PubTables-1M | AP medio PubTables-v2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tinylens/table-structure-detector-small | 3,7 M | imagen 960x960 | 90,45 | 83,28 | Apache-2.0 | Hugging Face, ONNX y safetensors |
| tinylens/table-structure-detector-base | 10,2 M | imagen 960x960 | 95,58 | 90,93 | Apache-2.0 | Hugging Face |
| TATR v1.1-all (Microsoft) | 28,8 M | imagen, lado mayor 1000 px | 84,09 | 78,93 | MIT | Hugging Face |
| TATR v1 (Microsoft) | 28,8 M | imagen, lado mayor 1000 px | 89,74 | 38,85 | MIT | Hugging Face |

Frente a los Table Transformer de Microsoft, el modelo de tinylens ofrece entre 7 y 8 veces menos parámetros, licencia Apache-2.0 (frente a MIT) y un rendimiento claramente superior en PubTables-v2, el conjunto con tablas largas o anchas no vistas por TATR. La variante base del mismo autor mejora la precisión a costa de casi triplicar el tamaño y el tiempo de CPU.

## Limitaciones y advertencias

- No localiza tablas en una página completa: requiere una imagen de una sola tabla recortada con un margen pequeño; si se parte de páginas enteras, hace falta un detector de tablas previo.
- La entrada se redimensiona a 960x960 sin preservar la relación de aspecto, lo que puede distorsionar tablas con proporciones extremas.
- La clase de celdas con spanning es la menos precisa (71,56 AP en PubTables-1M); las tablas con muchas celdas combinadas pueden requerir post-procesado o revisión manual.
- Una misma consulta puede puntuar por encima del umbral para varias clases, lo que es intencionado pero obliga a filtrar duplicados por IoU (el autor sugiere descartar la caja de menor puntuación en pares con IoU superior a 0,5).
- Riesgo de alucinación estructural: en tablas con líneas tenues, escaneos de baja calidad o layouts no representados en PubTables, puede generar filas o columnas espurias o fusionar celdas incorrectamente.
- Sesgo de dominio: el entrenamiento se limita a PubTables-1M y PubTables-v2 (artículos científicos y tablas de diversa procedencia); el rendimiento en dominios muy distintos (formularios manuscritos, tablas de periódicos antiguos) no está documentado.
- No procesa texto: la extracción del contenido de cada celda depende de un OCR externo, cuyos errores se suman a los del detector.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (CDLA-Permissive-2.0) si se redistribuyen datos derivados.
- El modelo se publicó con 0 descargas y 0 likes en el momento de la consulta y su fecha de creación es 2026-12-08, por lo que no hay validación independiente de los resultados reportados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tinylens/table-structure-detector-small
- Modelo hermano (base, 10,2 M): https://huggingface.co/tinylens/table-structure-detector-base
- Demo en el navegador: https://huggingface.co/spaces/tinylens/table-structure-detector
- Modelo base D-FINE nano COCO: https://huggingface.co/ustc-community/dfine-nano-coco
- Dataset PubTables-1M: https://huggingface.co/datasets/bsmock/pubtables-1m
- Dataset PubTables-v2: https://huggingface.co/datasets/kensho/PubTables-v2
- TATR v1 (Microsoft): https://huggingface.co/microsoft/table-transformer-structure-recognition
- TATR v1.1-all (Microsoft): https://huggingface.co/microsoft/table-transformer-structure-recognition-v1.1-all
- TATR v1.1-pub (Microsoft): https://huggingface.co/microsoft/table-transformer-structure-recognition-v1.1-pub
- TATR v1.1-fin (Microsoft): https://huggingface.co/microsoft/table-transformer-structure-recognition-v1.1-fin
