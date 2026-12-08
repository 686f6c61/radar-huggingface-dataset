# tinylens/table-detector-small

## Resumen

tinylens/table-detector-small es un modelo de deteccion de objetos especializado en localizar tablas dentro de imagenes de paginas de documentos. Lo desarrolla tinylens y se distribuye con licencia Apache-2.0. Resuelve un paso concreto del pipeline de document AI: dada una pagina escaneada o renderizada, devolver un cuadro delimitador por cada tabla presente, que despues puede recortarse y pasarse a un detector de estructura (filas, columnas, cabeceras) como tinylens/table-structure-detector-small.

Tecnicamente es un D-FINE small afinado desde ustc-community/dfine-small-coco, con 10.248.621 parametros y un unico clase de salida ("table"). Se entrena sobre paginas de PubTables-1M y DocLayNet, lo que le da una cobertura amplia de dominios: articulos cientificos, informes financieros, manuales, normativa, patentes y pliegos de licitacion. Es relevante ahora porque ofrece deteccion de tablas con precision cercana al estado del arte en un paquete de 16 MB en int8 ONNX que corre en CPU a unos 122 ms por pagina, sin GPU y sin subir documentos a la nube.

El modelo se publica en tres formatos (safetensors para transformers, ONNX fp32 y ONNX int8) y esta pensado para integrarse en pipelines de extraccion documental on-premise o en el navegador, como demuestra su demo en Hugging Face Spaces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE (detector transformer con distribucion fine-grained, derivado de DETR) |
| Parametros totales | 10.248.621 (10,2 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 960x960 px) |
| Tipos de cuantizacion | fp32 (ONNX, 46 MB) e int8 (ONNX, 16 MB); pesos safetensors en fp32 |
| Idiomas soportados | no disponible (modelo de vision, independiente del idioma del texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8), config.json y preprocessor_config.json |

## Arquitectura y entrenamiento

D-FINE es una familia de detectores que parte de la filosofia DETR (consulta de objetos y emparejamiento hungaro) e incorpora una refactorizacion de las predicciones de cajas para mejorar la localizacion fina. El modelo base es dfine-small-coco, preentrenado en COCO, y aqui se afina para una sola clase: tabla. La entrada es una imagen RGB normalizada a [0, 1] y redimensionada a 960x960 sin preservar la relacion de aspecto; la salida son 300 consultas con una puntuacion sigmoide y una caja en coordenadas relativas (centro x, centro y, ancho, alto).

El entrenamiento usa paginas de PubTables-1M (dataset de articulos cientificos de PubMed Central, licencia CDLA-Permissive-2.0) y DocLayNet (licencia CDLA-Permissive-1.0), lo que aporta diversidad de dominios documentales mas alla del articulo cientifico. La model card no detalla el numero de tokens ni la composicion exacta del dataset, ni menciona fases de RLHF o DPO (no aplica a un detector). La innovacion practica es la eficiencia: al ser un D-FINE small con 10,2 M de parametros, mantiene precision alta con un coste de inferencia muy bajo, y la version int8 ONNX iguala los resultados de los pesos PyTorch segun el autor.

## Capacidades

- Deteccion de tablas en imagenes de paginas de documentos: devuelve una caja por tabla con puntuacion de confianza.
- Manejo de tablas rotadas: en la evaluacion de PubTables-1M se cuentan como tabla tanto las tablas normales como las rotadas.
- Robustez multi-dominio: entrenado con articulos cientificos, informes financieros, manuales, normativa, patentes y pliegos.
- Salida compatible con post-proceso COCO (umbral de score, supresion de cajas solapadas con IoU > 0,5).
- Integracion con transformers mediante DFineForObjectDetection y AutoImageProcessor, sin codigo remoto.
- Inferencia en CPU via ONNX Runtime, sin necesidad de GPU.
- Capacidad de ejecutarse en el navegador (demo en Spaces con ONNX).
- No soporta tool calling, agentes, texto, vision general ni audio: es exclusivamente un detector de tablas.

## Casos de uso

- Digitalizacion de facturas y albaranes: el modelo localiza las tablas de lineas de detalle en cada pagina escaneada; el recorte se pasa a un detector de estructura para extraer filas y columnas y alimentar el ERP.
- Procesamiento de articulos cientificos: en pipelines de mineria de literatura, detecta las tablas de resultados en PDF renderizados a imagen y permite indexarlas o extraerlas como datos estructurados.
- Analisis de informes financieros: con cobertura especifica en DocLayNet, localiza tablas de balances y estados de resultados en informes anuales para su posterior extraccion y comparacion.
- Extraccion de normativa y pliegos de licitacion: identifica tablas de requisitos, plazos o precios en documentos legales y administrativos, donde la estructura tabular es critica.
- Pipeline on-premise de document AI: al ser Apache-2.0 y correr en CPU a 122 ms por pagina, encaja en entornos con requisitos de privacidad donde no se pueden enviar documentos a servicios cloud.
- Preprocesado para OCR: recorta solo las regiones con tabla antes de aplicar OCR, reduciendo coste y ruido en paginas densas con mucho texto.
- Herramienta interactiva en navegador: la demo con ONNX permite a un usuario subir una pagina y ver las tablas detectadas sin subir el documento a ningun servidor.

## Benchmarks y rendimiento

AP estilo COCO para la clase tabla (IoU 0,50:0,95, hasta 100 detecciones por pagina) sobre dos conjuntos de test. Tiempo de CPU medido con el modelo int8 ONNX (el propio) o PyTorch (los demas), orientativo.

| Modelo | Parametros | Licencia | PubTables-1M test AP (AP50) | DocLayNet test AP (AP50) | CPU ms/pagina |
|---|---|---|---|---|---|
| tinylens/table-detector-small (este modelo) | 10,2 M | Apache-2.0 | 98,98 (98,99) | 86,83 (91,50) | 122 |
| tinylens/table-detector-base | 19,4 M | Apache-2.0 | 98,98 (98,98) | 87,23 (91,75) | 232 |
| TATR detection | 28,8 M | MIT | 97,51 (99,00) | 38,16 (52,01) | 136 |
| detr-doc-table-detection | 41,5 M | Apache-2.0 | 68,68 (94,85) | 37,75 (50,45) | 415 |
| docling-layout-heron | 42,8 M | Apache-2.0 | 82,69 (98,87) | 83,75 (87,80) | 306 |
| docling-layout-egret-medium | 19,5 M | Apache-2.0 | 81,68 (98,88) | 84,24 (88,61) | 156 |
| docling-layout-egret-large | 31,1 M | Apache-2.0 | 82,52 (98,77) | 85,69 (89,99) | 231 |
| docling-layout-egret-xlarge | 62,5 M | Apache-2.0 | 82,93 (98,87) | 84,13 (88,69) | 407 |

El unico punto donde este modelo queda por detras del mejor comparado es AP50 en PubTables-1M test (98,99 frente a 99,00 de TATR detection). En DocLayNet supera con claridad a TATR y detr-doc-table-detection y queda ligeramente por debajo de las variantes docling egret large y xlarge en AP global, a un coste de CPU notablemente menor. El modelo base iguala en PubTables-1M y mejora 0,40 puntos en DocLayNet a 1,9 veces el tiempo de CPU.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo int8 ONNX ocupa 16 MB y el fp32 46 MB, por lo que cabe en cualquier equipo.
- GPU recomendadas: no necesarias. Si se usa GPU, cualquier tarjeta con al menos 1 GB de memoria es suficiente (RTX 4090, A100, H100 no aportan ventaja practica para este tamano).
- Consumer GPU: si, en cualquier GPU de consumo e incluso en CPU de portatil.
- Despliegue: ONNX Runtime (recomendado para CPU), transformers con DFineForObjectDetection, y exportacion a otros runtimes ONNX. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Latencia: 122 ms por pagina en CPU con el modelo int8; los comparados tardan entre 136 y 415 ms en las mismas condiciones. El throughput depende del numero de nucleos de CPU disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | AP DocLayNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tinylens/table-detector-small | 10,2 M | 960x960 px | 86,83 | Apache-2.0 | Hugging Face, ONNX y safetensors |
| tinylens/table-detector-base | 19,4 M | 960x960 px | 87,23 | Apache-2.0 | Hugging Face |
| TATR detection | 28,8 M | lado mayor 800 px | 38,16 | MIT | Hugging Face |
| docling-layout-egret-large | 31,1 M | 640x640 px | 85,69 | Apache-2.0 | Hugging Face |

La comparativa mas directa es con el hermano base de la misma familia: el small sacrifica 0,40 puntos de AP en DocLayNet a cambio de casi la mitad de tiempo de CPU y la mitad de parametros. Frente a TATR, la diferencia en DocLayNet es enorme (86,83 frente a 38,16) porque TATR esta entrenado solo en PubTables-1M y generaliza peor fuera del articulo cientifico. Frente a docling-layout-egret-large, el small queda 1,14 puntos por debajo en AP pero es mas rapido (122 frente a 231 ms).

## Limitaciones y advertencias

- Solo detecta tablas: no extrae filas, columnas ni cabeceras; para eso hay que encadenar un detector de estructura.
- Entrada fija a 960x960 sin preservar la relacion de aspecto: paginas muy alargadas pueden sufrir distorsion geometrica y degradar la localizacion.
- Riesgo de falsos positivos en paginas sin tablas: en la evaluacion de DocLayNet se incluyen paginas sin tabla y los falsos positivos cuentan, por lo que conviene ajustar el umbral de score (0,5 por defecto) al dominio.
- Cajas solapadas: la model card recomienda quedarse con la de mayor score cuando el IoU supera 0,5.
- Sesgos de dominio: aunque cubre varios tipos documentales, el entrenamiento se limita a PubTables-1M y DocLayNet; documentos con maquetacion atipica (formularios, tablas sin lineas, capturas de pantalla) pueden no estar bien representados.
- Sin datos de sesgo demografico ni linguistico: al ser un detector de layout, el sesgo relevante es de maquetacion, no de contenido.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales, pero los datasets de entrenamiento tienen sus propias licencias (CDLA-Permissive-2.0 y CDLA-Permissive-1.0) que conviene revisar si se redistribuyen datos derivados.
- Sin garantias de produccion: el autor no documenta tests de robustez ante rotaciones extremas, ruido de escaneo o baja resolucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tinylens/table-detector-small
- Modelo hermano base: https://huggingface.co/tinylens/table-detector-base
- Detector de estructura small: https://huggingface.co/tinylens/table-structure-detector-small
- Detector de estructura base: https://huggingface.co/tinylens/table-structure-detector-base
- Demo en el navegador: https://huggingface.co/spaces/tinylens/table-detector
- Modelo base D-FINE small COCO: https://huggingface.co/ustc-community/dfine-small-coco
- Dataset PubTables-1M: https://huggingface.co/datasets/bsmock/pubtables-1m
- Dataset DocLayNet v1.2: https://huggingface.co/datasets/docling-project/DocLayNet-v1.2
- TATR detection (comparado): https://huggingface.co/microsoft/table-transformer-detection
- detr-doc-table-detection (comparado): https://huggingface.co/TahaDouaji/detr-doc-table-detection
- docling-layout-heron (comparado): https://huggingface.co/docling-project/docling-layout-heron
- docling-layout-egret-medium (comparado): https://huggingface.co/docling-project/docling-layout-egret-medium
- docling-layout-egret-large (comparado): https://huggingface.co/docling-project/docling-layout-egret-large
- docling-layout-egret-xlarge (comparado): https://huggingface.co/docling-project/docling-layout-egret-xlarge
