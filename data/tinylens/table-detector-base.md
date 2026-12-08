# tinylens/table-detector-base

## Resumen

`tinylens/table-detector-base` es un modelo de detección de objetos especializado en localizar tablas sobre imágenes de páginas de documentos. Lo desarrolla el proyecto tinylens y se distribuye con licencia Apache-2.0. Su función es devolver un cuadro delimitador por cada tabla presente en una página, sirviendo como primer paso de una cadena de extracción documental: detectar la tabla, recortarla y enviarla a un segundo modelo que reconstruya filas, columnas y cabeceras.

Técnicamente es un D-FINE medium (arquitectura de detección basada en transformers con decodificación DETR-like) afinado desde `ustc-community/dfine-medium-coco`. Cuenta con 19.520.157 parámetros y se ofrece en tres formatos: safetensors para `transformers`, ONNX fp32 (84 MB) y ONNX int8 (26 MB). No es un modelo de lenguaje: no procesa texto ni mantiene contexto conversacional, sino que opera sobre píxeles.

Su relevancia radica en la relación entre precisión y coste: con 19,4 M de parámetros logra 98,98 AP en PubTables-1M test y 87,23 AP en DocLayNet test, superando en DocLayNet a modelos de hasta 62,5 M de parámetros como docling-layout-egret-xlarge (84,13 AP). Está pensado para ejecutarse en CPU en pipelines de document AI, con 232 ms por página en la versión int8.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | D-FINE medium (detección de objetos DETR-like con decodificación fine-grained) |
| Parámetros totales | 19.520.157 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 960x960) |
| Tipos de cuantización | fp32 (ONNX), int8 (ONNX cuantizado), safetensors fp32 |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (`model.onnx`, `model_quantized.onnx`) |

## Arquitectura y entrenamiento

El modelo parte de `ustc-community/dfine-medium-coco`, un detector D-FINE preentrenado en COCO, y se afina para la clase única "tabla". D-FINE es una familia de detectores que refina las predicciones de cuadros mediante distribución de probabilidad (fine-grained distribution refinement) sobre un esquema de decodificación tipo DETR, lo que permite obtener cajas precisas con un número reducido de consultas (300 en este caso). La entrada es una imagen RGB normalizada a [0, 1] y redimensionada a 960x960 sin preservar la relación de aspecto; las salidas son `scores` (1, 300, 1) con la probabilidad sigmoide de que cada consulta sea una tabla y `boxes` (1, 300, 4) con centro x, centro y, ancho y alto relativos a la imagen.

El entrenamiento se realizó exclusivamente sobre páginas de PubTables-1M (artículos científicos de PubMed Central) y DocLayNet (informes financieros, manuales, artículos científicos, legislación, patentes y licitaciones), ambos con licencias CDLA-Permissive. No se documenta en la información disponible el número de tokens ni si hubo etapas de RLHF o DPO, algo que no aplica a un detector. La model card indica que TATR detection se entrenó con el split de entrenamiento de PubTables-1M, mientras que los modelos docling se entrenaron con el split de entrenamiento de DocLayNet y otros datos, pero ninguno con los splits de test empleados en la evaluación.

## Capacidades

- Detección de tablas en imágenes de páginas de documentos, devolviendo una caja por tabla.
- Manejo de tablas rotadas: en la evaluación de PubTables-1M se cuentan tanto "table" como "table rotated" como tabla.
- Funcionamiento sobre documentos heterogéneos: artículos científicos, informes financieros, manuales, legislación, patentes y licitaciones.
- Inferencia en CPU gracias a la versión ONNX int8 de 26 MB.
- Integración nativa con `transformers` mediante `DFineForObjectDetection` y `AutoImageProcessor`, sin código remoto.
- Uso como primer eslabón de una cadena de extracción: los recortes se pasan a `tinylens/table-structure-detector-small` o `-base` para leer filas, columnas y cabeceras.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo generativo.

## Casos de uso

- Digitalización de artículos científicos: detectar las tablas de PDFs de PubMed Central y recortarlas para extraer sus datos estructurados, aprovechando el 98,98 AP en PubTables-1M test.
- Procesamiento de informes financieros: localizar tablas en documentos contables y pasarlas al detector de estructura para reconstruir balances y estados de resultados.
- Pipeline de document AI en producción: encadenar detección de tabla, recorte con margen de 10 px y estructura, ejecutando el detector int8 en CPU a 232 ms por página sin necesidad de GPU.
- Análisis de disposición documental (document layout analysis): usar las cajas de tabla como una clase más dentro de un sistema que clasifique regiones de la página.
- Extracción de tablas en legislación y licitaciones: identificar tablas en pliegos y normativas para su revisión automatizada, un dominio presente en DocLayNet.
- Indexación y búsqueda documental: preprocesar grandes volúmenes de PDFs para marcar qué páginas contienen tablas y priorizar su revisión o extracción.
- Demo interactiva en navegador: desplegar el modelo ONNX en el Space `tinylens/table-detector` para probar la detección sin subir documentos a un servidor.

## Benchmarks y rendimiento

AP estilo COCO para la clase tabla (IoU 0,50:0,95, hasta 100 detecciones por página) sobre dos conjuntos de test. Tiempo de CPU medido con el modelo int8 ONNX y ONNX Runtime (tinylens) o PyTorch (el resto), por lo que es aproximado.

| Modelo | Parámetros | Licencia | PubTables-1M test AP (AP50) | DocLayNet test AP (AP50) | ms CPU / página |
|---|---|---|---|---|---|
| tinylens/table-detector-small | 10,2 M | Apache-2.0 | 98,98 (98,99) | 86,83 (91,50) | 122 |
| **tinylens/table-detector-base** | 19,4 M | Apache-2.0 | 98,98 (98,98) | 87,23 (91,75) | 232 |
| TATR detection | 28,8 M | MIT | 97,51 (99,00) | 38,16 (52,01) | 136 |
| detr-doc-table-detection | 41,5 M | Apache-2.0 | 68,68 (94,85) | 37,75 (50,45) | 415 |
| docling-layout-heron | 42,8 M | Apache-2.0 | 82,69 (98,87) | 83,75 (87,80) | 306 |
| docling-layout-egret-medium | 19,5 M | Apache-2.0 | 81,68 (98,88) | 84,24 (88,61) | 156 |
| docling-layout-egret-large | 31,1 M | Apache-2.0 | 82,52 (98,77) | 85,69 (89,99) | 231 |
| docling-layout-egret-xlarge | 62,5 M | Apache-2.0 | 82,93 (98,87) | 84,13 (88,69) | 407 |

El modelo queda por detrás del mejor comparado únicamente en AP50 sobre PubTables-1M test (98,98 frente a 99,00 de TATR detection). En DocLayNet test supera a todos los modelos comparados, incluido docling-layout-egret-xlarge con más del triple de parámetros. La versión base iguala a la small en PubTables-1M y la supera en 0,40 puntos en DocLayNet a cambio de 1,9 veces el tiempo de CPU.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, el modelo fp32 de 84 MB en ONNX o los pesos safetensors de ~78 MB caben en cualquier GPU con más de 1 GB de memoria.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer moderna (RTX 3060 en adelante) es suficiente.
- Cabe en GPU consumer: sí, con amplio margen, dado el reducido tamaño del modelo.
- Opciones de despliegue: ONNX Runtime (recomendado para CPU con la versión int8), `transformers` con `DFineForObjectDetection`, y el Space de demostración en navegador.
- Latencia y throughput: 232 ms por página en CPU con el modelo int8, según la medición del autor; no se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | DocLayNet AP | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tinylens/table-detector-base | 19,4 M | imagen 960x960 | 87,23 | Apache-2.0 | Hugging Face, ONNX y safetensors |
| tinylens/table-detector-small | 10,2 M | imagen 960x960 | 86,83 | Apache-2.0 | Hugging Face, ONNX y safetensors |
| TATR detection | 28,8 M | imagen, lado mayor 800 px | 38,16 | MIT | Hugging Face |
| docling-layout-egret-large | 31,1 M | imagen 640x640 | 85,69 | Apache-2.0 | Hugging Face |

Frente a TATR detection, el modelo de tinylens es más preciso en DocLayNet (87,23 frente a 38,16 AP) con menos parámetros, aunque TATR obtiene 99,00 AP50 en PubTables-1M frente a 98,98. Frente a docling-layout-egret-large, gana en DocLayNet (87,23 frente a 85,69) con menos parámetros y un tiempo de CPU comparable (232 frente a 231 ms). La versión small es la alternativa si prima la latencia: 122 ms por página con solo 0,40 puntos menos de AP en DocLayNet.

## Limitaciones y advertencias

- Modelo de un solo dominio: detecta únicamente la clase tabla; no identifica otros elementos de página como figuras, párrafos o encabezados.
- Dependencia de la resolución: la entrada se redimensiona a 960x960 sin preservar la relación de aspecto, lo que puede distorsionar páginas con proporciones muy alejadas del cuadrado.
- Riesgo de falsos positivos y detecciones duplicadas: la model card recomienda descartar cajas con IoU superior a 0,5 conservando la de mayor puntuación, y en DocLayNet se incluyen páginas sin tablas para que los falsos positivos cuenten.
- Generalización limitada a los dominios de entrenamiento (PubTables-1M y DocLayNet): el rendimiento en otros tipos de documento no está documentado.
- No procesa texto ni idiomas: no dispone de capacidades lingüísticas ni multilingües.
- No se documentan sesgos específicos del modelo; al ser un detector visual, los sesgos potenciales provendrían de la distribución de los datasets de entrenamiento.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las licencias de los datasets de entrenamiento (CDLA-Permissive-2.0 y CDLA-Permissive-1.0) si se redistribuyen datos derivados.
- El modelo no reconstruye la estructura interna de la tabla; para filas, columnas y cabeceras es necesario encadenarlo con `tinylens/table-structure-detector-small` o `-base`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tinylens/table-detector-base
- Modelo hermano small: https://huggingface.co/tinylens/table-detector-small
- Detector de estructura small: https://huggingface.co/tinylens/table-structure-detector-small
- Detector de estructura base: https://huggingface.co/tinylens/table-structure-detector-base
- Demo en navegador: https://huggingface.co/spaces/tinylens/table-detector
- Modelo base: https://huggingface.co/ustc-community/dfine-medium-coco
- Dataset PubTables-1M: https://huggingface.co/datasets/bsmock/pubtables-1m
- Dataset DocLayNet-v1.2: https://huggingface.co/datasets/docling-project/DocLayNet-v1.2
- TATR detection: https://huggingface.co/microsoft/table-transformer-detection
- detr-doc-table-detection: https://huggingface.co/TahaDouaji/detr-doc-table-detection
- docling-layout-heron: https://huggingface.co/docling-project/docling-layout-heron
- docling-layout-egret-medium: https://huggingface.co/docling-project/docling-layout-egret-medium
- docling-layout-egret-large: https://huggingface.co/docling-project/docling-layout-egret-large
- docling-layout-egret-xlarge: https://huggingface.co/docling-project/docling-layout-egret-xlarge
