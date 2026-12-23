# Sainath001/stomatabench_neurips_weights

## Resumen

StomataBench NeurIPS weights es un repositorio de pesos que contiene 15 detectores de estomas entrenados y evaluados en el marco del benchmark StomataBench, un trabajo presentado en NeurIPS que mide la generalizacion taxonomica en la deteccion de estomas en imagenes de microscopia. El repositorio lo publica Sainath Reddy Gummi junto con Hankui K. Zhang, Chulwoo Pack, Shyam Solanki y Young Chang, y acompana al articulo disponible en OpenReview, al dataset StomataBench y a un repositorio de codigo de evaluacion.

El problema que aborda es la fenotipificacion vegetal automatizada: contar y localizar estomas (poros microscopios de las hojas que regulan el intercambio de gases) de forma fiable a traves de distintas especies y condiciones de imagen. La contribucion relevante es que no se trata de un unico modelo, sino de un conjunto de 15 detectores de cinco familias de arquitectura (Faster R-CNN, RetinaNet, YOLO, RT-DETR y SAM 3, mas un detector zero-shot basado en Grounding DINO) entrenados todos sobre el mismo conjunto OD-Train con una unica clase `stomata`, lo que permite comparar familias de forma controlada.

El repositorio ocupa 17,2 GB y no es un modelo generativo: es un paquete de checkpoints de deteccion de objetos con licencias heterogeneas por modelo (CC-BY-SA-3.0, Apache-2.0, AGPL-3.0 y SAM License). Su interes practico es servir como referencia reproducible para quien necesite un detector de estomas ya entrenado o quiera evaluar la generalizacion taxonomica de detectores genericos en un dominio cientifico muy especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multiples familias: Faster R-CNN (R50/R101/X101 con FPN), RetinaNet (R50/R101 con FPN), YOLOv8, YOLOv11, YOLOv12, YOLOv26, RT-DETRv2, RT-DETRv4, Grounding DINO (GDINO-SB) y SAM 3 (SAM3-OD) |
| Parametros totales | No disponible (15 checkpoints distintos; no se publican recuentos por modelo) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de deteccion de objetos sobre imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision; no procesa texto salvo el prompt de clase en GDINO-SB) |
| Licencia | Variable por modelo: CC-BY-SA-3.0 (pesos) y Apache-2.0 (codigo) en Faster R-CNN y RetinaNet; AGPL-3.0 en YOLOv8/v11/v12/v26; Apache-2.0 en RT-DETRv2, RT-DETRv4 y GDINO-SB; SAM License en SAM3-OD |
| Formato de pesos | `.pth` (Detectron2, Ultralytics, RT-DETRv4, SAM 3), `.pt` (Ultralytics, SAM 3), `model.safetensors` (RT-DETRv2, GDINO-SB) |
| Tarea | Deteccion de objetos (`pipeline_tag: object-detection`), clase unica `stomata` |
| Framework de inferencia | Detectron2, Ultralytics, HuggingFace Transformers, codigo oficial de RT-DETRv4 y de SAM 3 |
| Tamano del repositorio | 17,2 GB |

## Arquitectura y entrenamiento

El repositorio agrupa 15 detectores pertenecientes a cinco familias arquitectonicas, segun la seccion de trabajos relacionados del articulo. Los detectores convolucionales de dos etapas (Faster R-CNN) generan propuestas de region agnosticas de clase mediante una Region Proposal Network y luego refinan esos candidatos con un clasificador y un regresor de cajas de segunda etapa; el articulo senala que este diseno de propuesta-refinamiento sigue siendo un baseline fuerte para objetos pequenos porque las regiones candidatas se revisitan explicitamente antes de la prediccion final. Los detectores convolucionales de una etapa (RetinaNet) eliminan la etapa de propuestas y predicen directamente sobre la piramide de caracteristicas. A estas se suman los detectores YOLO (v8, v11, v12 y v26) de Ultralytics, los detectores basados en transformer RT-DETRv2 y RT-DETRv4, un detector zero-shot basado en Grounding DINO (GDINO-SB) y una variante de SAM 3 para deteccion de objetos (SAM3-OD).

Todos los detectores se ajustaron una sola vez sobre el conjunto OD-Train con una unica clase `stomata`, lo que hace que las comparaciones entre familias sean homogeneas en datos y etiquetado. La evaluacion se realiza sin reentrenamiento sobre OD-Valid y sobre cuatro conjuntos de test retenidos (T-MAWP, T-DCWP, T-MSWP y T-GSH), empleando metricas de localizacion COCO junto con medidas de recuento y densidad. El articulo no se incluye en la informacion disponible, por lo que no se detallan el numero de tokens, la composicion del dataset ni si hubo tecnicas de aumento o regularizacion especificas mas alla de lo indicado.

Detalles operativos relevantes del empaquetado: la carpeta `RT-DETRv2/` incluye ademas ficheros de estado del Trainer de HuggingFace (`optimizer.pt`, `rng_state.pth`, `scaler.pt`, `scheduler.pt`, `trainer_state.json`, `training_args.bin`) que no son necesarios para inferencia; la carpeta `RT-DETRv4/` solo contiene el checkpoint; y `GDINO-SB/` no incluye ficheros de tokenizer, por lo que el procesador debe cargarse desde `IDEA-Research/grounding-dino-base`, tal como se registra en el campo `processor_id` de los ficheros de prediccion.

## Capacidades

- Deteccion de objetos de clase unica (`stomata`) en imagenes de microscopia de tejido vegetal.
- Localizacion con cajas delimitadoras y puntuaciones de confianza por instancia, en el formato nativo de cada framework (COCO, Detectron2, Ultralytics).
- Recuento y estimacion de densidad de estomas por imagen, a partir de las detecciones.
- Deteccion zero-shot mediante prompt de texto en la variante GDINO-SB (Grounding DINO), que permite condicionar la deteccion a una descripcion textual en lugar de a una clase fija.
- Segmentacion/deteccion promptable en la variante SAM3-OD, heredada de SAM 3.
- Evaluacion de generalizacion taxonomica: los pesos estan pensados para medirse en conjuntos de test de especies no vistas (T-MAWP, T-DCWP, T-MSWP, T-GSH).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, capacidades de agente ni soporte multilingue: es un modelo puramente de vision por computador.

## Casos de uso

- Fenotipificacion de estomas en investigacion vegetal: cargar cualquiera de los 15 checkpoints y ejecutar inferencia sobre imagenes de microscopia para obtener cajas y recuentos de estomas por campo; la existencia de varias familias permite elegir el compromiso entre precision y velocidad que mejor encaje con el pipeline del laboratorio.
- Cribado de tolerancia a sequia y estres hidrico: el indice estomatico y la densidad de estomas son marcadores habituales de adaptacion de la planta; un detector ya entrenado permite procesar lotes de imagenes histologicas sin anotar manualmente cada campo.
- Comparativa metodologica reproducible: el repositorio sirve para replicar la evaluacion del benchmark StomataBench sobre OD-Valid y los cuatro conjuntos de test retenidos, usando los scripts de `inference/` y `scripts/run_inference_*.sh` del repositorio de codigo.
- Seleccion de arquitectura para produccion: comparar Faster R-CNN (dos etapas, fuerte en objetos pequenos), RetinaNet y YOLO (una etapa, menor coste) sobre el mismo dato de entrenamiento para decidir que familia desplegar en un servidor de analisis de imagenes.
- Deteccion zero-shot en especies no anotadas: usar GDINO-SB con un prompt textual para explorar deteccion de estomas en taxones sin datos de entrenamiento, cargando el procesador desde `IDEA-Research/grounding-dino-base`.
- Integracion en pipelines de analisis de imagen con HuggingFace Transformers: RT-DETRv2 y GDINO-SB se cargan con `AutoImageProcessor` y `AutoModelForObjectDetection` / `AutoModelForZeroShotObjectDetection` usando `subfolder`, lo que facilita su inclusion en servicios ya basados en Transformers.
- Uso como baseline en nuevos articulos: al estar todos los detectores ajustados con la misma receta y la misma clase, son un punto de partida controlado para comparar tecnicas nuevas de deteccion de objetos pequenos en microscopia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que "this card reports no results" y remite al articulo y al repositorio del dataset para los resultados de evaluacion (metricas COCO de localizacion, recuento y densidad sobre OD-Valid y los conjuntos T-MAWP, T-DCWP, T-MSWP y T-GSH). No se reproducen numeros porque no constan en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia de orden de magnitud, los checkpoints de Faster R-CNN y RetinaNet con backbone ResNet-50/101 y FPN, los YOLO y RT-DETRv2 son modelos de deteccion de rango medio que en inferencia a resolucion de imagen habitual suelen requerir entre 2 y 8 GB de VRAM segun backbone y tamano de lote; los backbones X101 y los modelos basados en transformer (RT-DETRv4, SAM 3, Grounding DINO) tienen requisitos mayores. Estas cifras son estimaciones generales de la categoria, no datos publicados por el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada. Para los modelos de dos etapas y los basados en transformer se recomienda una GPU con al menos 16 GB (por ejemplo, A100, H100, L40S o RTX 4090) si se procesan lotes; para los YOLO y RT-DETRv2 es razonable una GPU consumer de gama media-alta.
- Cabe en GPU consumer: previsiblemente si para las variantes YOLO, RT-DETRv2 y los Faster R-CNN y RetinaNet con backbone ResNet-50; no hay confirmacion publicada en la informacion disponible.
- Opciones de despliegue: Detectron2 (`DefaultPredictor`) para Faster R-CNN y RetinaNet; Ultralytics para YOLOv8, YOLOv11, YOLOv12 y YOLOv26; HuggingFace Transformers para RT-DETRv2 y GDINO-SB; codigo oficial de RT-DETRv4 y de SAM 3 para esas dos variantes. No se mencionan exportaciones a ONNX, TensorRT, llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No hay datos de rendimiento publicados en la informacion disponible para comparar estos detectores con alternativas externas. La comparativa que si puede hacerse es interna al repositorio, entre las familias incluidas, todas entrenadas sobre el mismo OD-Train y con la misma clase:

| Modelo | Familia | Backbone / base | Licencia | Formato de pesos | Framework |
|---|---|---|---|---|---|
| FRCNN-R50-1×, FRCNN-R50-3× | Dos etapas convolucional | ResNet-50 + FPN | CC-BY-SA-3.0 (pesos), Apache-2.0 (codigo) | `.pth` | Detectron2 |
| FRCNN-R101-1× | Dos etapas convolucional | ResNet-101 + FPN | CC-BY-SA-3.0 (pesos), Apache-2.0 (codigo) | `.pth` | Detectron2 |
| FRCNN-X101 | Dos etapas convolucional | ResNeXt-101 + FPN | CC-BY-SA-3.0 (pesos), Apache-2.0 (codigo) | `.pth` | Detectron2 |
| Retina-R50-1×, Retina-R50-3× | Una etapa convolucional | ResNet-50 + FPN | CC-BY-SA-3.0 (pesos), Apache-2.0 (codigo) | `.pth` | Detectron2 |
| Retina-R101-3× | Una etapa convolucional | ResNet-101 + FPN | CC-BY-SA-3.0 (pesos), Apache-2.0 (codigo) | `.pth` | Detectron2 |
| YOLOv8, YOLOv11, YOLOv12, YOLOv26 | Una etapa convolucional/tiempo real | No disponible | AGPL-3.0 | `.pt` | Ultralytics |
| RT-DETRv2 | Transformer en tiempo real | No disponible | Apache-2.0 | `model.safetensors` | HuggingFace Transformers |
| RT-DETRv4 | Transformer en tiempo real | No disponible (profesor DINOv3) | Apache-2.0 (con salvedad sobre el profesor DINOv3) | `.pth` | Codigo oficial RT-DETRv4 |
| GDINO-SB | Zero-shot abierto | Grounding DINO base | Apache-2.0 | `model.safetensors` | HuggingFace Transformers |
| SAM3-OD | Segmentacion/deteccion promptable | SAM 3 | SAM License | `.pt` | Codigo oficial SAM 3 |

## Limitaciones y advertencias

- No se publican resultados de evaluacion en la model card; cualquier afirmacion de rendimiento debe verificarse en el articulo o en el repositorio del dataset antes de usar los pesos en produccion.
- Licencias heterogeneas por modelo: los YOLO estan bajo AGPL-3.0, lo que impone obligaciones de copyleft en servicios en red si no se dispone de licencia comercial de Ultralytics; SAM3-OD esta bajo SAM License, con condiciones propias; y RT-DETRv4 arrastra una salvedad relativa al profesor DINOv3. Es imprescindible revisar la seccion de licencias del repositorio antes de un uso comercial.
- La clase es unica (`stomata`) y el entrenamiento se hizo una sola vez sobre OD-Train; el comportamiento fuera de la distribucion de ese conjunto (otras especies, otras modalidades de microscopia, otras resoluciones) no esta garantizado y es precisamente lo que el benchmark mide.
- El repositorio mezcla formatos y frameworks (`.pth`, `.pt`, `.safetensors`), por lo que no existe una unica via de carga: cada carpeta requiere su framework y, en RT-DETRv4 y SAM3-OD, clonar el codigo oficial.
- `GDINO-SB/` no incluye tokenizer ni procesador; hay que cargarlos desde `IDEA-Research/grounding-dino-base`, y omitir este paso provoca fallos de carga.
- `RT-DETRv2/` incluye ficheros de estado del Trainer que no son necesarios para inferencia y anaden peso al repositorio (17,2 GB en total).
- No hay informacion sobre sesgos, dominios de imagen cubiertos, resolucion de entrada soportada ni requisitos minimos de hardware; en un contexto cientifico conviene validar el detector sobre imagenes propias antes de confiar en los recuentos.
- Riesgo de falsos positivos y negativos en objetos pequenos y en imagenes con solapamiento o baja calidad de tincion, comun en deteccion de objetos pequenos en microscopia; no se cuantifica en la informacion disponible.
- El repositorio tiene un uso muy bajo (26 descargas, 1 like en el momento de la consulta) y no consta soporte activo del autor.

## Enlaces

- Repositorio de pesos en Hugging Face: https://huggingface.co/Sainath001/stomatabench_neurips_weights
- Dataset StomataBench: https://huggingface.co/datasets/Sainath001/StomataBench
- DOI del dataset: https://doi.org/10.57967/hf/8667
- DOI del repositorio de pesos: https://doi.org/10.57967/hf/11473
- Articulo (OpenReview): https://openreview.net/forum?id=kUdZ3znDlI
- Pagina del proyecto: https://gummi001.github.io/StomataBench/
- Codigo de evaluacion: https://github.com/gummi001/stomatabench_neurips_eval
- Codigo oficial de RT-DETRv4: https://github.com/RT-DETRs/RT-DETRv4
- Codigo oficial de SAM 3: https://github.com/facebookresearch/sam3
- Procesador para GDINO-SB: https://huggingface.co/IDEA-Research/grounding-dino-base
- Referencias arXiv citadas en las etiquetas: arxiv:2407.17140 y arxiv:2508.10104
