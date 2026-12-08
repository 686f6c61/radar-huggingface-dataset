# tinylens/table-structure-detector-base

## Resumen

tinylens/table-structure-detector-base es un modelo de deteccion de objetos especializado en reconocimiento de estructura de tablas a partir de imagenes. Desarrollado por tinylens, toma como entrada la imagen de una tabla recortada y devuelve cajas delimitadoras para seis clases: la tabla completa, sus filas, sus columnas, las cabeceras de columna, las cabeceras de fila proyectadas y las celdas con spanning. Es el mismo conjunto de clases que los modelos de estructura de Microsoft Table Transformer (TATR), lo que facilita la sustitucion en pipelines existentes.

El modelo se construye sobre D-FINE small (10,2 millones de parametros) y se afina exclusivamente con PubTables-1M y PubTables-v2, ambos bajo licencia CDLA-Permissive-2.0. Su relevancia radica en la relacion tamano-rendimiento: con 10,2 M de parametros supera en AP medio a los TATR de 28,8 M en los dos conjuntos de evaluacion, y su version int8 ONNX ocupa 16 MB y se ejecuta en CPU a unos 122 ms por imagen.

La salida es puramente geometrica (cajas), no textual: el flujo tipico consiste en intersecar filas y columnas para obtener la rejilla de celdas y leer cada celda con un OCR externo. No localiza tablas dentro de una pagina completa; para ese caso hay que anteponer un detector de tablas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE small (detector de objetos transformer con decodificacion fine-grained) |
| Parametros totales | 10.255.041 (10,2 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen fija a 960x960) |
| Tipos de cuantizacion | fp32 (ONNX, 46 MB) e int8 (ONNX, 16 MB) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8), config.json y preprocessor_config.json |
| Modelo base | ustc-community/dfine-small-coco |
| Pipeline | object-detection |
| Clases de salida | table, table column, table row, table column header, table projected row header, table spanning cell |
| Resolucion de entrada | 960x960 RGB en [0, 1], sin preservar relacion de aspecto |
| Salidas | scores (1, 300, 6) y boxes (1, 300, 4) en formato cx, cy, w, h normalizado |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo parte de D-FINE small, un detector de objetos basado en transformer con decodificacion fine-grained, preentrenado en COCO (ustc-community/dfine-small-coco) y afinado para la tarea de estructura de tablas. La cabeza de deteccion emite hasta 300 consultas, cada una con seis puntuaciones sigmoideas independientes (una por clase) y una caja. Esta independencia por clase permite que una misma consulta puntue alto en varias clases a la vez, comportamiento intencionado: una fila de cabecera suele ser simultaneamente "table row" y "table column header".

El entrenamiento se realizo unicamente con PubTables-1M (articulos cientificos de PubMed Central) y PubTables-v2 (tablas largas o anchas, de 30 o mas filas o 12 o mas columnas), ambos de licencia permisiva. No se documenta en la informacion disponible el numero exacto de tokens ni el uso de RLHF o DPO, algo esperable al tratarse de un modelo de vision. La entrada se redimensiona a 960x960 sin mantener la relacion de aspecto, lo que implica que las cajas de salida se expresan en coordenadas normalizadas y deben reescalarse a las dimensiones originales de la imagen.

## Capacidades

- Deteccion de la region de la tabla completa dentro de la imagen de entrada.
- Deteccion de filas y columnas individuales, base para reconstruir la rejilla de celdas.
- Deteccion de cabeceras de columna y de cabeceras de fila proyectadas.
- Deteccion de celdas con spanning (celdas combinadas).
- Salida multiclase por consulta, que permite etiquetas solapadas coherentes (una cabecera es tambien una fila).
- Ejecucion en CPU con ONNX Runtime, sin necesidad de GPU.
- Compatibilidad con la API estandar de transformers mediante `DFineForObjectDetection`, sin codigo remoto.
- Integracion con pipelines de document AI: la rejilla de celdas se obtiene intersecando filas y columnas y se lee con OCR externo.
- No realiza OCR, no extrae texto ni interpreta contenido semantico de las celdas.
- No localiza tablas en paginas completas; requiere un recorte previo alrededor de la tabla.

## Casos de uso

- Extraccion de tablas en articulos cientificos: el modelo identifica filas, columnas y cabeceras en recortes de PubTables-1M, y un OCR posterior rellena cada celda de la rejilla, lo que permite convertir tablas de PDF en CSV o JSON estructurado.
- Digitalizacion de facturas y albaranes: tras localizar la tabla con un detector de pagina, este modelo reconstruye la rejilla de lineas de detalle, incluidas cabeceras y celdas combinadas, para alimentar un sistema de contabilidad.
- Procesamiento de informes financieros: las tablas anchas y largas de PubTables-v2 son el caso de entrenamiento especifico, con buen rendimiento en tablas de 30 o mas filas o 12 o mas columnas, habituales en estados financieros.
- Pipelines de document AI en produccion con CPU: la version int8 ONNX de 16 MB se ejecuta a unos 122 ms por imagen en CPU, lo que permite desplegar el reconocimiento de estructura en servidores sin GPU.
- Enriquecimiento de bases de datos documentales: la salida de cajas permite anotar cada celda con su fila y columna, facilitando la indexacion y busqueda estructurada de tablas escaneadas.
- Migracion desde Microsoft Table Transformer: al usar las mismas seis clases y un formato de salida equivalente, se puede sustituir TATR por este modelo en pipelines existentes para reducir parametros (10,2 M frente a 28,8 M) y mejorar el AP en tablas largas y anchas.
- Preprocesado para modelos de lenguaje: la rejilla extraida y el texto OCR por celda se pueden serializar como Markdown o HTML y pasarse a un LLM para tareas de razonamiento sobre datos tabulares.

## Benchmarks y rendimiento

Resultados de AP estilo COCO (IoU 0,50:0,95, hasta 300 detecciones por imagen) medidos por el autor sobre los conjuntos de test oficiales.

| Modelo | Parametros | Licencia | PubTables-1M test AP medio (AP50) | PubTables-v2 test AP medio (AP50) | ms CPU / imagen |
|---|---|---|---|---|---|
| tinylens/table-structure-detector-small | 3,7 M | Apache-2.0 | 90,45 (94,92) | 83,28 (91,41) | 46 |
| tinylens/table-structure-detector-base | 10,2 M | Apache-2.0 | 95,58 (97,56) | 90,93 (95,77) | 122 |
| TATR v1 | 28,8 M | MIT | 89,74 (96,94) | 38,85 (66,95) | 140 |
| TATR v1.1-all | 28,8 M | MIT | 84,09 (96,20) | 78,93 (92,78) | 143 |
| TATR v1.1-pub | 28,8 M | MIT | 83,67 (96,07) | 79,58 (92,94) | 143 |
| TATR v1.1-fin | 28,8 M | MIT | 58,24 (79,59) | 58,79 (78,50) | 143 |

AP por clase en PubTables-1M test (segun los datos disponibles):

| Modelo | table | column | row | column header | projected row header | spanning cell |
|---|---|---|---|---|---|---|
| table-structure-detector-small | 98,99 | 97,27 | 94,59 | 91,34 | 88,96 | 71,56 |
| table-structure-detector-base | no disponible en el extracto | no disponible | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- Inferencia en CPU viable: la version int8 ONNX (16 MB) se ejecuta con ONNX Runtime a unos 122 ms por imagen en la CPU de referencia del autor.
- La version fp32 ONNX ocupa 46 MB y requiere mas memoria y computo, pero sigue siendo apta para CPU.
- GPU: no se documentan requisitos especificos; por tamano (10,2 M de parametros) cabe holgadamente en cualquier GPU consumer, incluida una RTX 3060 o superior, con margen amplio de VRAM.
- Despliegue con transformers (`DFineForObjectDetection`) en PyTorch, o con ONNX Runtime para la ruta cuantizada.
- No se documentan cifras de throughput en GPU ni latencia en aceleradores en la informacion disponible.
- El modelo es lo bastante pequeno para ejecutarse en el navegador, como demuestra la demo del autor en Hugging Face Spaces.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | AP medio PubTables-1M | AP medio PubTables-v2 | Licencia |
|---|---|---|---|---|---|
| tinylens/table-structure-detector-base | 10,2 M | imagen 960x960 | 95,58 | 90,93 | Apache-2.0 |
| tinylens/table-structure-detector-small | 3,7 M | imagen 960x960 | 90,45 | 83,28 | Apache-2.0 |
| microsoft/table-transformer-structure-recognition (v1) | 28,8 M | imagen, lado largo 1000 px | 89,74 | 38,85 | MIT |
| microsoft/table-transformer-structure-recognition-v1.1-all | 28,8 M | imagen, lado largo 1000 px | 84,09 | 78,93 | MIT |

El modelo base de tinylens ofrece el mejor AP medio en ambos conjuntos con menos de la mitad de parametros que los TATR. La diferencia es especialmente marcada en PubTables-v2 (tablas largas y anchas), donde TATR v1 cae a 38,85 de AP medio frente a 90,93 de este modelo.

## Limitaciones y advertencias

- Solo procesa la imagen de una tabla ya recortada; no detecta tablas dentro de una pagina completa.
- El redimensionado a 960x960 no preserva la relacion de aspecto, por lo que hay que reescalar las cajas a las dimensiones originales para usarlas.
- Una misma consulta puede superar el umbral en varias clases; es intencionado, pero conviene aplicar supresion por IoU superior a 0,5 si aparecen cajas casi duplicadas.
- No realiza OCR ni extraccion de texto: el contenido de las celdas debe leerse con un motor externo.
- El entrenamiento se limita a dominios cientifico y financiero (PubTables-1M y PubTables-v2); el rendimiento en tablas de otros dominios (formularios, tickets, tablas manuscritas) no esta documentado.
- No se documentan sesgos especificos ni tasas de alucinacion (no genera texto), pero al ser un detector puede producir falsos positivos o cajas imprecisas en tablas con bordes tenues o estructuras irregulares.
- La licencia Apache-2.0 permite uso comercial, pero los datasets de entrenamiento tienen su propia licencia (CDLA-Permissive-2.0) que conviene revisar.
- Las cifras de tiempo en CPU son aproximadas y dependen del hardware; no se han publicado mediciones en GPU.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es todavia escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tinylens/table-structure-detector-base
- Modelo hermano (small, 3,7 M): https://huggingface.co/tinylens/table-structure-detector-small
- Demo en el navegador: https://huggingface.co/spaces/tinylens/table-structure-detector
- Modelo base D-FINE small COCO: https://huggingface.co/ustc-community/dfine-small-coco
- TATR v1: https://huggingface.co/microsoft/table-transformer-structure-recognition
- TATR v1.1-all: https://huggingface.co/microsoft/table-transformer-structure-recognition-v1.1-all
- TATR v1.1-pub: https://huggingface.co/microsoft/table-transformer-structure-recognition-v1.1-pub
- TATR v1.1-fin: https://huggingface.co/microsoft/table-transformer-structure-recognition-v1.1-fin
- Dataset PubTables-1M: https://huggingface.co/datasets/bsmock/pubtables-1m
- Dataset PubTables-v2: https://huggingface.co/datasets/kensho/PubTables-v2
