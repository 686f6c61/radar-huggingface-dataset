# tinylens/table-detector-base

## Resumen

tinylens/table-detector-base es un modelo de deteccion de objetos especializado en localizar tablas sobre imagenes de paginas de documento. Lo desarrolla tinylens y deriva de D-FINE medium (ustc-community/dfine-medium-coco), afinado para una unica clase: tabla. Devuelve una caja por tabla detectada, que despues puede recortarse y pasarse a un detector de estructura (por ejemplo, tinylens/table-structure-detector-base) para leer filas, columnas y cabeceras.

Con 19,52 millones de parametros y un peso int8 ONNX de 26 MB, esta pensado para pipelines de Document AI que necesitan preprocesar paginas escaneadas o PDF antes de la extraccion de contenido. Su interes practico esta en la relacion precision/tamano: alcanza 98,98 AP en el test de PubTables-1M y 87,23 AP en DocLayNet, con 232 ms por pagina en CPU, y se distribuye bajo licencia Apache-2.0.

El modelo se entreno exclusivamente con paginas de PubTables-1M y DocLayNet, ambos con licencias permisivas (CDLA-Permissive-2.0 y CDLA-Permissive-1.0), lo que facilita su uso comercial. No procesa texto ni estructura interna: solo delimita la region de cada tabla en la pagina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE (detector transformer con refinamiento de cajas), derivado de ustc-community/dfine-medium-coco |
| Parametros totales | 19.520.157 (19,4 M en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 960x960) |
| Tipos de cuantizacion | fp32 (ONNX, 84 MB) e int8 (ONNX cuantizado, 26 MB) |
| Idiomas soportados | no disponible (no procesa texto; la deteccion es independiente del idioma de la pagina) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

El modelo es un D-FINE, una familia de detectores transformer que refina iterativamente las cajas predichas, partiendo de los pesos de dfine-medium-coco. La salida son 300 consultas (queries), cada una con una puntuacion sigmoide de probabilidad de tabla y una caja expresada como centro x, centro y, ancho y alto relativos a la imagen. La entrada es la pagina en RGB normalizada a [0, 1] y redimensionada a 960x960 sin preservar la relacion de aspecto.

El afinado se hizo solo con paginas de PubTables-1M (articulos cientificos de PubMed Central) y DocLayNet (informes financieros, manuales, articulos cientificos, legislacion, patentes y licitaciones). La model card no detalla el numero de tokens ni la composicion exacta del dataset de entrenamiento, ni menciona fases de RLHF o DPO, algo esperable en un detector. La innovacion principal es el propio esquema de refinamiento de D-FINE aplicado a una tarea de una sola clase, con un modelo resultante muy compacto.

## Capacidades

- Deteccion de tablas sobre imagenes de pagina completa, con una caja por tabla.
- Deteccion de tablas rotadas (la model card indica que tanto "table" como "table rotated" cuentan como tabla en la evaluacion).
- Salida compatible con el pipeline de object-detection de transformers mediante DFineForObjectDetection, sin codigo remoto.
- Exportacion a ONNX fp32 e int8 para inferencia en CPU con ONNX Runtime.
- Integracion con detectores de estructura de tabla de la misma familia para extraer filas, columnas y cabeceras.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un detector de vision puro.

## Casos de uso

- Digitalizacion de facturas y albaranes: se detecta cada tabla de la pagina y se recorta con un margen de 10 px para enviarla a un extractor de estructura; el modelo es adecuado porque localiza tablas incluso en maquetas densas con varias tablas por pagina.
- Procesamiento de articulos cientificos: en PDF de PubMed Central, el detector aisla las tablas de resultados para extraerlas a CSV; su entrenamiento en PubTables-1M lo hace especialmente afin a este dominio.
- Analisis de informes financieros y memorias anuales: DocLayNet incluye este tipo de documentos, por lo que el modelo reconoce tablas en maquetas corporativas con graficos y texto alrededor.
- Enriquecimiento de pipelines RAG documental: antes de trocear un PDF, se detectan y recortan las tablas para tratarlas como unidades independientes y evitar que el chunking parta una tabla por la mitad.
- Procesamiento de legislacion y licitaciones: DocLayNet cubre ambos dominios; el detector sirve para localizar tablas de plazos, importes o articulado tabulado.
- Extraccion por lotes en CPU: con 232 ms por pagina en int8 ONNX, permite procesar grandes volumenes de documentos en servidores sin GPU.
- Preprocesado en navegador o en el borde: el peso int8 de 26 MB y la demo en Hugging Face Spaces permiten ejecucion local sin subir documentos a un servidor.

## Benchmarks y rendimiento

AP estilo COCO para la clase tabla (IoU 0,50:0,95, hasta 100 detecciones por pagina) sobre dos conjuntos de test:

| Modelo | Parametros | Licencia | PubTables-1M test AP (AP50) | DocLayNet test AP (AP50) | ms CPU / pagina |
|---|---|---|---|---|---|
| tinylens/table-detector-small | 10,2 M | Apache-2.0 | 98,98 (98,99) | 86,83 (91,50) | 122 |
| tinylens/table-detector-base (este modelo) | 19,4 M | Apache-2.0 | 98,98 (98,98) | 87,23 (91,75) | 232 |
| TATR detection | 28,8 M | MIT | 97,51 (99,00) | 38,16 (52,01) | 136 |
| detr-doc-table-detection | 41,5 M | Apache-2.0 | 68,68 (94,85) | 37,75 (50,45) | 415 |
| docling-layout-heron | 42,8 M | Apache-2.0 | 82,69 (98,87) | 83,75 (87,80) | 306 |
| docling-layout-egret-medium | 19,5 M | Apache-2.0 | 81,68 (98,88) | 84,24 (88,61) | 156 |
| docling-layout-egret-large | 31,1 M | Apache-2.0 | 82,52 (98,77) | 85,69 (89,99) | 231 |
| docling-layout-egret-xlarge | 62,5 M | Apache-2.0 | 82,93 (98,87) | 84,13 (88,69) | 407 |

La model card senala que este modelo queda por detras del mejor comparable en AP50 sobre el test de PubTables-1M (98,98 frente a 99,00 de TATR detection); el resto de la comparativa no se detalla en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo es muy pequeno; con fp32 ONNX (84 MB) o safetensors cabe holgadamente en cualquier GPU con 1 GB o mas. El int8 ONNX (26 MB) esta pensado para CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier RTX 4090, A100 o H100 lo ejecuta con margen sobrado. Para produccion en CPU es suficiente un servidor convencional.
- Cabe en GPU de consumo: si, en cualquier GPU consumer, incluida una GTX 1050 o una iGPU con soporte ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (recomendado para int8 en CPU), transformers con DFineForObjectDetection y AutoImageProcessor. No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a un detector de vision.
- Latencia y throughput: 232 ms por pagina en CPU con el modelo int8 ONNX (medicion aproximada de la model card); en GPU el tiempo por pagina sera sensiblemente menor, aunque no se publica una cifra concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | PubTables-1M AP | DocLayNet AP | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tinylens/table-detector-base | 19,4 M | imagen 960x960 | 98,98 | 87,23 | Apache-2.0 | Hugging Face, ONNX int8 |
| tinylens/table-detector-small | 10,2 M | imagen 960x960 | 98,98 | 86,83 | Apache-2.0 | Hugging Face |
| TATR detection | 28,8 M | lado mayor 800 px | 97,51 | 38,16 | MIT | Hugging Face |
| docling-layout-egret-medium | 19,5 M | imagen 640x640 | 81,68 | 84,24 | Apache-2.0 | Hugging Face |
| docling-layout-egret-large | 31,1 M | imagen 640x640 | 82,52 | 85,69 | Apache-2.0 | Hugging Face |

Frente a TATR, la mejora en DocLayNet es muy amplia (87,23 frente a 38,16 AP), aunque TATR obtiene un AP50 ligeramente superior en PubTables-1M. Frente a los modelos docling de tamano similar, el detector de tinylens gana en PubTables-1M y en DocLayNet AP global, con un coste de CPU comparable al egret-large.

## Limitaciones y advertencias

- Solo detecta tablas: no reconoce texto, estructura de filas y columnas ni cabeceras; para eso hay que encadenar un detector de estructura.
- No se han documentado sesgos especificos; al entrenarse solo con PubTables-1M y DocLayNet, puede degradarse en dominios no representados (por ejemplo, formularios manuscritos o tablas muy estilizadas).
- Riesgo de falsos positivos: la evaluacion en DocLayNet incluye paginas sin tablas, de modo que las alarmas falsas penalizan; en produccion conviene aplicar un umbral de puntuacion (la model card usa 0,5) y fusionar cajas con IoU superior a 0,5 quedandose con la de mayor puntuacion.
- La entrada se redimensiona a 960x960 sin preservar la relacion de aspecto, lo que puede deformar tablas muy alargadas.
- No procesa idiomas: la deteccion es independiente del idioma, pero no hay soporte linguistico que evaluar.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las licencias de los datasets de entrenamiento (CDLA-Permissive-2.0 y CDLA-Permissive-1.0) si se redistribuyen derivados.
- El numero de descargas (33) y de likes (0) es bajo, por lo que la validacion comunitaria es todavia escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tinylens/table-detector-base
- Modelo hermano pequeno: https://huggingface.co/tinylens/table-detector-small
- Detector de estructura (small): https://huggingface.co/tinylens/table-structure-detector-small
- Detector de estructura (base): https://huggingface.co/tinylens/table-structure-detector-base
- Detector de layout completo: https://huggingface.co/tinylens/document-layout-detector-small
- Demo en el navegador: https://huggingface.co/spaces/tinylens/table-detector
- Modelo base: https://huggingface.co/ustc-community/dfine-medium-coco
- Dataset PubTables-1M: https://huggingface.co/datasets/bsmock/pubtables-1m
- Dataset DocLayNet: https://huggingface.co/datasets/docling-project/DocLayNet-v1.2
- TATR detection (comparativa): https://huggingface.co/microsoft/table-transformer-detection
- detr-doc-table-detection (comparativa): https://huggingface.co/TahaDouaji/detr-doc-table-detection
- docling-layout-heron (comparativa): https://huggingface.co/docling-project/docling-layout-heron
- docling-layout-egret-medium (comparativa): https://huggingface.co/docling-project/docling-layout-egret-medium
- docling-layout-egret-large (comparativa): https://huggingface.co/docling-project/docling-layout-egret-large
- docling-layout-egret-xlarge (comparativa): https://huggingface.co/docling-project/docling-layout-egret-xlarge
