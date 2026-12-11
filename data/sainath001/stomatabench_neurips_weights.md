# Sainath001/stomatabench_neurips_weights

## Resumen

StomataBench NeurIPS Weights es un repositorio de pesos que agrupa 15 detectores de estomas (poros vegetales) entrenados y evaluados en el marco del benchmark StomataBench, cuyo objetivo es medir la generalizacion taxonomica en la deteccion de estomas en imagenes de microscopia. Lo desarrolla un equipo academico encabezado por Sainath Reddy Gummi, junto con Hankui K. Zhang, Chulwoo Pack, Shyam Solanki y Young Chang, y esta asociado a una publicacion presentada en NeurIPS (OpenReview). El repositorio no es un modelo unico, sino una coleccion de checkpoints de cinco familias de arquitecturas de deteccion de objetos.

Cada detector se ha ajustado una sola vez sobre el conjunto OD-Train con una unica clase `stomata`, y despues se evalua sin modificaciones sobre OD-Valid y sobre cuatro conjuntos de test retenidos (T-MAWP, T-DCWP, T-MSWP, T-GSH) que representan distintas especies y condiciones. El repositorio en si no reporta resultados: las metricas (COCO de localizacion, recuento y densidad) estan en el paper y en el repositorio del dataset. Es relevante ahora porque ofrece una referencia reproducible para comparar arquitecturas clasicas (Faster R-CNN, RetinaNet), YOLO moderno, detectores transformer (RT-DETR) y modelos de segmentacion/deteccion abierta (Grounding DINO, SAM 3) en una tarea cientifica concreta de fenotipado vegetal.

El tamano del repositorio es de 17,2 GB, con pesos en formatos heterogeneos segun la familia (`.pth` de Detectron2, `.pt` de Ultralytics, `safetensors` para Transformers). No es un modelo de lenguaje: no genera texto ni tiene contexto conversacional, sino que produce cajas delimitadoras sobre imagenes de microscopia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coleccion de 15 detectores de 5 familias: Faster R-CNN (R50/R101/X101), RetinaNet (R50/R101), YOLOv8/v11/v12/v26, RT-DETRv2/v4, Grounding DINO (GDINO-SB), SAM 3 |
| Parametros totales | no disponible (depende de cada detector; no se publican recuentos en la informacion disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; no hay ventana de texto) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en precision de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | stomatabench-per-model-licences: CC-BY-SA-3.0 (pesos Detectron2), Apache-2.0 (RT-DETRv2, GDINO-SB, codigo Detectron2), AGPL-3.0 (YOLO), SAM License (SAM3-OD) |
| Formato de pesos | `.pth` (Detectron2, RT-DETRv4, SAM3), `.pt` (Ultralytics), `safetensors` (RT-DETRv2, GDINO-SB) |

## Arquitectura y entrenamiento

El repositorio cubre cinco familias arquitectonicas. Los detectores de dos etapas (Faster R-CNN con backbone ResNet-50, ResNet-101 o ResNeXt-101 y FPN) generan propuestas de region agnosticas de clase mediante una Region Proposal Network y las refinan con un clasificador y regresor de cajas en una segunda etapa. Los detectores de una etapa tipo RetinaNet usan un backbone ResNet con FPN y perdida focal para manejar el desbalance entre primer plano y fondo. La familia YOLO (v8, v11, v12, v26) son detectores de una etapa con cabeceras desacopladas y asignacion dinamica de etiquetas. RT-DETRv2 y RT-DETRv4 son detectores transformer en tiempo real basados en DETR, con decodificacion de consultas; RT-DETRv4 emplea un profesor DINOv3 segun la model card. Grounding DINO (GDINO-SB) es un detector abierto texto-imagen, y SAM 3 se usa en modo deteccion de objetos.

El entrenamiento es homogeneo en cuanto a datos: cada uno de los 15 detectores se ajusta una sola vez sobre OD-Train con una unica clase `stomata`. No se documentan en la informacion disponible el numero de tokens (no aplica), la composicion exacta del dataset, ni si hubo tecnicas de alineacion tipo RLHF/DPO (no aplica a vision). La innovacion metodologica del trabajo no esta en la arquitectura sino en el protocolo de evaluacion: entrenamiento unico y evaluacion sin reajuste sobre cuatro conjuntos de test taxonomicamente retenidos, lo que mide generalizacion entre especies en lugar de rendimiento intra-dominio.

## Capacidades

- Deteccion de objetos de una unica clase (`stomata`) en imagenes de microscopia de tejido vegetal.
- Localizacion mediante cajas delimitadoras con metricas COCO (AP, AP50, AP75, etc.).
- Recuento y estimacion de densidad de estomas por imagen, segun las medidas reportadas en el paper.
- Evaluacion de generalizacion taxonomica: los detectores se aplican sin reajuste a especies no vistas durante el entrenamiento (T-MAWP, T-DCWP, T-MSWP, T-GSH).
- Deteccion abierta con GDINO-SB: soporta condicionamiento por texto (prompt de clase) mediante Grounding DINO, aunque en este repositorio se ha ajustado para la clase `stomata`.
- Segmentacion/deteccion con SAM 3 en modo deteccion de objetos (SAM3-OD).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo linguistico.

## Casos de uso

- Fenotipado vegetal de alto rendimiento: procesar lotes de imagenes de epidermis foliar para contar estomas por unidad de area y estimar densidad estomatica, usando cualquiera de los 15 detectores como linea base reproducible.
- Investigacion en fisiologia vegetal: comparar densidad y distribucion de estomas entre especies o condiciones de cultivo, apoyandose en las metricas de recuento y densidad del benchmark.
- Seleccion de arquitectura para pipelines de microscopia: usar el repositorio como banco de pruebas para decidir entre un detector de dos etapas (Faster R-CNN), uno de una etapa (YOLO/RetinaNet) o un transformer (RT-DETR) segun precision y coste.
- Evaluacion de generalizacion entre especies: desplegar un detector entrenado en OD-Train sobre imagenes de una especie nueva y medir la caida de rendimiento con las metricas COCO, tal como hace el paper.
- Docencia y reproduccion cientifica: los scripts de inferencia y las configuraciones del repositorio de codigo permiten reproducir las predicciones del paper con Detectron2, Ultralytics o Transformers.
- Integracion en herramientas de analisis de imagenes cientificas: cargar RT-DETRv2 o GDINO-SB via `AutoModelForObjectDetection` / `AutoModelForZeroShotObjectDetection` de HuggingFace Transformers para incorporarlos a cuadernos o servicios de analisis.
- Comparativa de detectores abiertos frente a cerrados: usar GDINO-SB (texto-imagen) y SAM3-OD junto a detectores clasicos para estudiar el coste y beneficio de los modelos de base en tareas cientificas especializadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no reporta resultados: las metricas COCO de localizacion, recuento y densidad estan en el paper (OpenReview) y en el repositorio del dataset, no en esta ficha.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; depende de cada detector. Los backbones ResNet-50/101 con FPN y los YOLO pequenos caben holgadamente en GPU de consumo, mientras que SAM 3 y RT-DETRv4 (con profesor DINOv3) son los mas exigentes del conjunto.
- GPU recomendadas: no se documentan en la informacion disponible. Por familia, los detectores tipo YOLO y Faster R-CNN con ResNet-50 son aptos para GPU de consumo; los modelos con backbone ResNeXt-101, RT-DETRv4 y SAM 3 requieren GPU de datacenter (A100, H100) para entrenamiento y para inferencia por lotes a alta resolucion.
- Cabe en GPU de consumo: probablemente si para YOLO y Faster R-CNN/RetinaNet con ResNet-50; no confirmado para SAM 3 ni RT-DETRv4.
- Opciones de despliegue: Detectron2 (`DefaultPredictor`), Ultralytics (`YOLO`), HuggingFace Transformers (`AutoModelForObjectDetection`, `AutoModelForZeroShotObjectDetection`), y el codigo oficial de RT-DETRv4 y SAM 3. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a vision).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StomataBench (este repo) | Coleccion de 15 detectores de estomas | no disponible | no aplica | Mixta por modelo (CC-BY-SA-3.0, Apache-2.0, AGPL-3.0, SAM License) | HuggingFace, 17,2 GB |
| Faster R-CNN / RetinaNet (Detectron2) | Detectores genericos COCO | no disponible | no aplica | Apache-2.0 (codigo); pesos COCO con licencia propia | Amplia, via Detectron2 |
| YOLOv8/v11 (Ultralytics) | Detectores genericos COCO | no disponible | no aplica | AGPL-3.0 | Amplia, via Ultralytics |
| Grounding DINO base | Detector abierto texto-imagen | no disponible | no aplica | Apache-2.0 | HuggingFace (IDEA-Research) |
| SAM 3 | Segmentacion/deteccion promptable | no disponible | no aplica | SAM License | Codigo oficial de Meta |

La comparativa relevante no es de rendimiento (no hay datos publicados en la informacion disponible) sino de proposito: StomataBench ofrece checkpoints ya ajustados a la clase `stomata` y un protocolo de evaluacion taxonomica, mientras que los modelos genericos de la tabla requieren ajuste propio y no incluyen conjuntos de test retenidos entre especies.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes; cualquier uso conversacional es inaplicable.
- Dominio muy estrecho: una unica clase (`stomata`) y un unico tipo de imagen (microscopia de tejido vegetal). Fuera de ese dominio el rendimiento no esta caracterizado.
- Sesgos conocidos: no documentados en la informacion disponible; cabe esperar sesgo hacia las especies y condiciones representadas en OD-Train, que es precisamente lo que el benchmark mide.
- Riesgo de alucinacion: en deteccion se traduce en falsos positivos y cajas espurias; no se reportan tasas en esta ficha.
- Limitaciones de contexto o idioma: no aplica contexto textual; no hay soporte multilingue.
- Restricciones de licencia: la licencia es distinta por modelo. Los pesos Detectron2 son CC-BY-SA-3.0 (copyleft, obliga a compartir derivados bajo la misma licencia), los YOLO son AGPL-3.0 (copyleft fuerte, problematica para uso comercial cerrado), RT-DETRv2, GDINO-SB y el codigo Detectron2 son Apache-2.0, y SAM3-OD usa la SAM License. Verificar la licencia concreta del detector elegido antes de uso comercial.
- Caveat de produccion: el repositorio incluye ficheros de estado del entrenador en `RT-DETRv2/` (optimizer, scheduler, etc.) que no son necesarios para inferencia; conviene filtrarlos al empaquetar. GDINO-SB no incluye tokenizer, por lo que el procesador debe tomarse de `IDEA-Research/grounding-dino-base`. RT-DETRv4 y SAM3-OD requieren el codigo oficial de sus repositorios, no bastan las librerias estandar.
- El repositorio no reporta resultados: cualquier afirmacion de rendimiento debe contrastarse con el paper y el repositorio del dataset.

## Enlaces

- HuggingFace (pesos): https://huggingface.co/Sainath001/stomatabench_neurips_weights
- Dataset: https://huggingface.co/datasets/Sainath001/StomataBench
- Paper (OpenReview): https://openreview.net/forum?id=kUdZ3znDlI
- Pagina del proyecto: https://gummi001.github.io/StomataBench/
- Codigo de evaluacion: https://github.com/gummi001/stomatabench_neurips_eval
- DOI de los pesos: https://doi.org/10.57967/hf/11473
- DOI del dataset: https://doi.org/10.57967/hf/8667
- arXiv referenciado en tags: arxiv:2407.17140, arxiv:2508.10104
- Codigo oficial RT-DETRv4: https://github.com/RT-DETRs/RT-DETRv4
- Codigo oficial SAM 3: https://github.com/facebookresearch/sam3
- Procesador de Grounding DINO base: https://huggingface.co/IDEA-Research/grounding-dino-base
