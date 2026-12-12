# tinylens/table-detector-small

## Resumen

`tinylens/table-detector-small` es un modelo de detección de objetos especializado en localizar tablas sobre imágenes de páginas de documentos. Lo desarrolla tinylens y se presenta como la pieza de entrada de una cadena de extracción de tablas: detecta cada tabla de la página y devuelve una caja delimitadora por tabla, que después puede recortarse y pasarse a un detector de estructura (filas, columnas y cabeceras) como `tinylens/table-structure-detector-small`.

Técnicamente es un D-FINE small afinado desde `ustc-community/dfine-small-coco`, con 10.248.621 parámetros y un peso int8 ONNX de 16 MB. Se ha entrenado exclusivamente con páginas de PubTables-1M y DocLayNet, lo que lo sitúa en el nicho de document AI y análisis de layout, no en detección de objetos genérica. Su relevancia actual radica en la relación entre precisión y coste: con una fracción de los parámetros de los detectores de layout generalistas, obtiene resultados competitivos en detección de tablas y puede ejecutarse en CPU.

La licencia Apache-2.0 y la disponibilidad de pesos en safetensors y ONNX (fp32 e int8) facilitan su integración tanto en pipelines de `transformers` como en despliegues ligeros con ONNX Runtime, incluido el navegador.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE small (detector transformer, familia DETR) |
| Parametros totales | 10.248.621 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 960x960 px) |
| Tipos de cuantizacion | fp32 (ONNX, 46 MB), int8 (ONNX, 16 MB); safetensors en precisión original |
| Idiomas soportados | no disponible (modelo de visión, independiente del idioma del texto de la página) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

El modelo es un D-FINE small, un detector de la familia DETR con 10,2 M de parámetros, afinado desde el checkpoint `ustc-community/dfine-small-coco`. La entrada es una imagen RGB normalizada a [0, 1] y redimensionada a 960x960 sin preservar la relación de aspecto. La salida son 300 consultas (queries), cada una con una puntuación sigmoide de probabilidad de tabla y una caja en formato centro x, centro y, ancho y alto relativos a la imagen. Se recomienda aplicar supresión de cajas solapadas con IoU superior a 0,5, conservando la de mayor puntuación.

El entrenamiento se realizó únicamente con páginas de PubTables-1M (artículos científicos de PubMed Central) y DocLayNet (informes financieros, manuales, artículos científicos, legislación, patentes y licitaciones), ambos con licencias CDLA-Permissive. No se documenta en la información disponible el número de tokens ni detalles de RLHF/DPO, algo esperable en un detector. La innovación práctica es la cuantización int8 a ONNX con resultados equivalentes a los pesos PyTorch según el autor, lo que permite inferencia en CPU a unos 122 ms por página.

## Capacidades

- Detección de tablas sobre imágenes de páginas de documentos, devolviendo una caja por tabla.
- Manejo de tablas rotadas: en la evaluación de PubTables-1M se cuentan tanto "table" como "table rotated" como tabla.
- Salida con puntuaciones de confianza por consulta, lo que permite ajustar el umbral (el autor usa 0,5 en el ejemplo y 0,001 en la evaluación comparativa).
- Integración nativa con `transformers` mediante `DFineForObjectDetection` y `AutoImageProcessor`, sin código remoto.
- Exportación ONNX con entrada `pixel_values` y salidas `scores` y `boxes`, ejecutable con ONNX Runtime.
- Capacidad de ejecución en navegador (la demo del autor no sube la imagen a ningún servidor).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un detector visual.
- Capacidades multilingües no aplicables; el rendimiento depende del layout de la página, no del idioma.

## Casos de uso

- Digitalización de artículos científicos: detectar las tablas de PDFs de PubMed Central para recortarlas y pasarlas a un extractor de estructura; el modelo se entrenó con PubTables-1M, el mismo dominio.
- Procesamiento de informes financieros: localizar tablas en estados financieros y memorias anuales, un dominio presente en DocLayNet, antes de extraer cifras con OCR y un detector de estructura.
- Extracción de tablas en manuales técnicos: identificar tablas de especificaciones y parámetros en documentación de producto para convertirlas en datos estructurados.
- Análisis de patentes y legislación: detectar tablas en documentos legales y de propiedad intelectual, donde el layout es heterogéneo y las tablas aparecen intercaladas con texto.
- Pipeline de document AI en CPU: desplegar el modelo int8 ONNX (16 MB, ~122 ms/página) en servidores sin GPU para preprocesar grandes volúmenes de páginas antes de etapas más costosas.
- Preprocesado para RAG documental: segmentar páginas y aislar tablas para que un sistema de recuperación aumentada trate las tablas como unidades independientes y no las mezcle con el texto corrido.
- Herramienta interactiva en navegador: usar la demo o el ONNX int8 en el cliente para resaltar tablas en una página sin enviar el documento a un servidor, útil en entornos con requisitos de privacidad.

## Benchmarks y rendimiento

AP estilo COCO para la clase tabla (IoU 0,50:0,95, hasta 100 detecciones por página) sobre dos conjuntos de test. Tiempo de CPU medido con el modelo int8 ONNX y ONNX Runtime para este modelo, y con PyTorch para los comparados; el autor lo califica de aproximado.

| Modelo | Params | Licencia | PubTables-1M test AP (AP50) | DocLayNet test AP (AP50) | ms CPU / página |
|---|---|---|---|---|---|
| tinylens/table-detector-small (este modelo) | 10,2M | apache-2.0 | 98,98 (98,99) | 86,83 (91,50) | 122 |
| tinylens/table-detector-base | 19,4M | apache-2.0 | 98,98 (98,98) | 87,23 (91,75) | 232 |
| TATR detection | 28,8M | mit | 97,51 (99,00) | 38,16 (52,01) | 136 |
| detr-doc-table-detection | 41,5M | apache-2.0 | 68,68 (94,85) | 37,75 (50,45) | 415 |
| docling-layout-heron | 42,8M | apache-2.0 | 82,69 (98,87) | 83,75 (87,80) | 306 |
| docling-layout-egret-medium | 19,5M | apache-2.0 | 81,68 (98,88) | 84,24 (88,61) | 156 |
| docling-layout-egret-large | 31,1M | apache-2.0 | 82,52 (98,77) | 85,69 (89,99) | 231 |
| docling-layout-egret-xlarge | 62,5M | apache-2.0 | 82,93 (98,87) | 84,13 (88,69) | 407 |

Según el autor, este modelo queda por detrás del mejor comparado en AP50 sobre PubTables-1M test (98,99 frente a 99,00 de TATR detection) y en AP global de DocLayNet frente a `table-detector-base` y `docling-layout-egret-large`. El resto de la comparación detallada no está disponible en la información proporcionada.

## Requisitos de hardware

- Inferencia en CPU viable: el ONNX int8 ocupa 16 MB y tarda unos 122 ms por página en la máquina de referencia del autor.
- El ONNX fp32 ocupa 46 MB; los pesos safetensors están en el repositorio de 0,1 GB.
- VRAM estimada para GPU: no disponible; por el tamaño (10,2 M de parámetros) es un modelo que cabe holgadamente en cualquier GPU consumer, incluidas RTX 3060 o superiores, aunque no se publican cifras de VRAM ni de throughput en GPU.
- Despliegue con ONNX Runtime (CPU o GPU), con `transformers` (`DFineForObjectDetection`) y con el `AutoImageProcessor` correspondiente.
- No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un detector visual.
- Latencia de referencia: 122 ms/página en CPU con int8; el modelo base tarda 232 ms en las mismas condiciones.

## Comparativa con modelos similares

| Modelo | Params | Contexto/entrada | AP DocLayNet (AP50) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tinylens/table-detector-small | 10,2M | 960x960 px | 86,83 (91,50) | apache-2.0 | HF, ONNX fp32/int8, demo en navegador |
| tinylens/table-detector-base | 19,4M | no disponible | 87,23 (91,75) | apache-2.0 | HF |
| TATR detection | 28,8M | lado mayor 800 px | 38,16 (52,01) | mit | HF |
| docling-layout-egret-large | 31,1M | 640x640 px | 85,69 (89,99) | apache-2.0 | HF |

Frente a TATR detection, el modelo de tinylens es más pequeño, más preciso en DocLayNet y con licencia Apache-2.0, aunque ligeramente por detrás en AP50 sobre PubTables-1M. Frente a los modelos docling, ofrece un AP global de DocLayNet comparable con menos parámetros y menor latencia en CPU, aunque docling cubre todas las regiones del layout y no solo tablas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse solo con PubTables-1M y DocLayNet, puede rendir peor en layouts ausentes de esos corpus (por ejemplo, formularios escaneados o tablas manuscritas).
- Riesgo de falsos positivos: en DocLayNet se incluyen páginas sin tablas en la evaluación, de modo que las alarmas falsas cuentan; el umbral de 0,5 del ejemplo debe calibrarse según el caso.
- El redimensionado a 960x960 no preserva la relación de aspecto, lo que deforma páginas muy alargadas; conviene revisar el impacto en documentos con proporciones extremas.
- Solo detecta tablas: no extrae filas, columnas ni cabeceras; para eso hay que encadenar `tinylens/table-structure-detector-small` o `-base`.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las licencias de los datasets de entrenamiento (CDLA-Permissive-2.0 y CDLA-Permissive-1.0) si se redistribuyen derivados.
- Los tiempos de CPU son aproximados y dependen de la máquina; no se publican cifras de latencia en GPU.
- El modelo se creó y actualizó en diciembre de 2026 según los metadatos, con solo 32 descargas y 0 likes: ecosistema pequeño y poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tinylens/table-detector-small
- Modelo hermano base: https://huggingface.co/tinylens/table-detector-base
- Detector de estructura de tablas small: https://huggingface.co/tinylens/table-structure-detector-small
- Detector de estructura de tablas base: https://huggingface.co/tinylens/table-structure-detector-base
- Detector de layout de documento small: https://huggingface.co/tinylens/document-layout-detector-small
- Demo en navegador: https://huggingface.co/spaces/tinylens/table-detector
- Modelo base: https://huggingface.co/ustc-community/dfine-small-coco
- Dataset PubTables-1M: https://huggingface.co/datasets/bsmock/pubtables-1m
- Dataset DocLayNet-v1.2: https://huggingface.co/datasets/docling-project/DocLayNet-v1.2
- TATR detection (comparado): https://huggingface.co/microsoft/table-transformer-detection
- detr-doc-table-detection (comparado): https://huggingface.co/TahaDouaji/detr-doc-table-detection
- docling-layout-heron (comparado): https://huggingface.co/docling-project/docling-layout-heron
- docling-layout-egret-medium (comparado): https://huggingface.co/docling-project/docling-layout-egret-medium
- docling-layout-egret-large (comparado): https://huggingface.co/docling-project/docling-layout-egret-large
- docling-layout-egret-xlarge (comparado): https://huggingface.co/docling-project/docling-layout-egret-xlarge
