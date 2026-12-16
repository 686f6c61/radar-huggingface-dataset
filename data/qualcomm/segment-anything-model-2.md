# qualcomm/Segment-Anything-Model-2

## Resumen

Segment-Anything-Model-2 (SAM 2) es un modelo fundacional de segmentacion de imagenes y video desarrollado originalmente por Meta AI, del que Qualcomm publica una version pre-exportada y optimizada para sus dispositivos (Snapdragon, Dragonwing y plataformas QCS). El modelo resuelve la segmentacion de objetos "promptable": dado un prompt (punto, caja, mascara o conjunto de ellos), devuelve la mascara del objeto correspondiente, con generalizacion zero-shot y capacidad de propagar mascaras a lo largo de fotogramas de video.

La version distribuida por Qualcomm corresponde al checkpoint `sam2.1_hiera_t` (variante tiny de la familia Hiera), con un encoder de 33,5 M de parametros y un decoder de 6,22 M, lo que suma aproximadamente 39,7 M de parametros. Se ofrece en formatos compilados para aceleracion en NPU (ONNX, QNN_DLC y TFLite) con cuantizacion w8a8 y precision float, lo que permite ejecutar el decoder en tiempos de inferencia de 1,2 a 14 ms segun el chipset. Es relevante ahora porque lleva la segmentacion de video en tiempo real al borde (edge), sin depender de GPU de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hiera (transformer jerarquico) como encoder de imagen + decoder de mascaras con memoria para video (SAM 2) |
| Parametros totales | ~39,7 M (encoder 33,5 M + decoder 6,22 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; resolucion de entrada 720p, 720x1280) |
| Tipos de cuantizacion | w8a8 (entero 8 bits pesos y activaciones) y float |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, QNN_DLC, TFLite (pre-exportados); PyTorch (libreria) |

## Arquitectura y entrenamiento

SAM 2 es un modelo unificado y promptable para segmentacion de imagenes y video. El encoder es una red Hiera (transformer jerarquico) que extrae caracteristicas multi-escala de la imagen; el decoder combina esas caracteristicas con los prompts del usuario y, en el caso de video, con un banco de memoria que almacena informacion de fotogramas previos para propagar las mascaras de forma consistente. La variante publicada aqui es `sam2.1_hiera_t`, la mas pequena de la familia, pensada para despliegue en dispositivos con recursos limitados.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. La model card indica que el modelo se basa en la implementacion oficial de Meta en `facebookresearch/sam2` y que Qualcomm AI Hub Workbench se utiliza para compilar, perfilar y evaluar el modelo. La innovacion destacable en este repositorio es la exportacion optimizada para NPU de Qualcomm, con cuantizacion w8a8 y soporte de QNN_DLC, que reduce el coste computacional frente a la ejecucion en float.

## Capacidades

- Segmentacion de imagenes promptable: acepta puntos, cajas, mascaras o combinaciones como entrada y devuelve la mascara del objeto.
- Segmentacion y seguimiento de video: propaga mascaras a traves de fotogramas mediante el mecanismo de memoria del modelo.
- Generalizacion zero-shot: no requiere reentrenamiento para segmentar objetos no vistos durante el entrenamiento.
- Segmentacion semantica (pipeline `image-segmentation` en Hugging Face).
- Procesamiento en tiempo real en dispositivos de borde gracias a la aceleracion en NPU.
- No dispone de capacidades de generacion de texto, razonamiento, codigo ni tool calling (es un modelo puramente de vision).

## Casos de uso

- Edicion de video en movil: propagar la mascara de un objeto a lo largo de una secuencia para aplicar efectos o recortes, aprovechando la inferencia sub-10 ms del decoder en Snapdragon.
- Realidad aumentada: segmentar personas u objetos en tiempo real para superponer elementos virtuales, con latencia de 1,2-4 ms en chipsets de gama alta.
- Automatizacion de flujos de vision por computador: generar mascaras de entrenamiento para modelos de deteccion en pipelines de anotacion.
- Videovigilancia y analitica en el borde: seguir objetos en camaras IP con SoC Dragonwing o QCS, sin enviar video a la nube.
- Robotica y drones: segmentar obstaculos o superficies de agarre en tiempo real sobre plataformas con NPU Qualcomm.
- Herramientas de accesibilidad: recortar o aislar objetos en capturas de pantalla y fotos desde el propio dispositivo.
- Analisis de imagen medica o industrial (con fine-tuning): aislar regiones de interes en imagenes de inspeccion, reexportando el modelo con pesos personalizados mediante la libreria de AI Hub Models.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (mIoU, J&F, etc.) en la informacion disponible. Si se incluyen metricas de rendimiento de inferencia del decoder por chipset:

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) |
|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | w8a8 | 1,224 | 1 - 145 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a8 | 1,512 | 1 - 152 |
| Snapdragon 8 Elite Mobile | ONNX | w8a8 | 1,646 | 0 - 119 |
| Snapdragon 8 Gen 3 Mobile | ONNX | w8a8 | 1,902 | 4 - 147 |
| Snapdragon 8 Gen 1 Mobile | ONNX | w8a8 | 3,577 | 4 - 144 |
| Snapdragon X Elite | ONNX | w8a8 | 3,214 | 9 - 9 |
| Dragonwing QCS6490 | ONNX | w8a8 | 10,223 | 6 - 14 |
| Dragonwing Q-6690 | ONNX | w8a8 | 13,932 | 4 - 234 |
| Snapdragon 8 Elite For Galaxy Mobile | QNN_DLC | float | 3,15 | 0 - 200 |
| Snapdragon 8 Gen 3 Mobile | QNN_DLC | float | 3,635 | 0 - 203 |
| Snapdragon X Elite | QNN_DLC | float | 6,226 | 0 - 0 |

Todos los datos corresponden al decoder; no se proporcionan tiempos del encoder en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el encoder en float ocupa 128 MB y el decoder 23,7 MB (unos 152 MB en float); en w8a8 el peso se reduce aproximadamente a la cuarta parte, y la memoria pico medida en NPU oscila entre 0 y 236 MB segun chipset.
- GPU recomendadas: el repositorio esta orientado a NPU de Qualcomm (Snapdragon 8 Gen 1 a 8 Elite Gen 6, Snapdragon X Elite/X2 Elite, Dragonwing QCS6490, QCS8550, QCS8450, IQ-8275, IQ-9075, IQ-X7181, Q-6690, Q-7790, Q-8750, QCS8450). Para GPU NVIDIA/AMD no se ofrecen artefactos especificos; seria necesario exportar desde PyTorch.
- Cabe en GPU de consumo: si, el modelo es pequeno (39,7 M de parametros) y cabe holgadamente en cualquier GPU consumer, aunque los artefactos publicados estan pensados para NPU.
- Opciones de despliegue: ONNX Runtime (1.30.0), Qualcomm QAIRT (2.51) con QNN_DLC, TFLite, y la libreria Qualcomm AI Hub Models para reexportar con configuraciones personalizadas.
- Latencia y throughput: decoder entre 1,224 ms y 13,932 ms segun chipset y runtime (ver tabla de benchmarks). El throughput no se indica explicitamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| SAM 2 (esta ficha, `sam2.1_hiera_t`) | ~39,7 M | 720p (720x1280) | Apache 2.0 | Hugging Face (qualcomm), AI Hub |
| SAM 2 original (Meta, variantes tiny/base/large) | Hasta ~224 M en large | 1024x1024 | Apache 2.0 | `facebookresearch/sam2` |
| SAM (v1, Meta) | 91 M a 636 M | 1024x1024 | Apache 2.0 | Repositorio Meta |
| YOLOv8-seg | 3 M a 68 M | Variable | AGPL-3.0 / comercial | Ultralytics |

No se dispone de datos de calidad (mIoU) en la informacion proporcionada para comparar objetivamente el rendimiento frente a estas alternativas.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo de vision, puede heredar sesgos del dataset de entrenamiento original de Meta.
- Riesgo de alucinacion: en segmentacion se traduce en mascaras imprecisas o erroneas ante prompts ambiguos u objetos poco representados.
- Limitaciones de contexto: la resolucion de entrada de los artefactos pre-exportados es fija a 720p (720x1280); para otras resoluciones hay que reexportar.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los runtimes y SDK de Qualcomm (QAIRT, AI Hub Workbench) que se usan para ejecutar los artefactos.
- Caveat de produccion: los tiempos publicados son del decoder; el coste del encoder y del banco de memoria en video debe medirse aparte. Ademas, los artefactos estan atados a versiones concretas de SDK (QAIRT 2.51, ONNX Runtime 1.30.0).
- El repositorio tiene muy pocas descargas (42) y likes (2), por lo que la validacion comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Segment-Anything-Model-2
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/sam2
- Repositorio AI Hub Models (SAM 2): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/sam2
- Implementacion original SAM 2 (Meta): https://github.com/facebookresearch/sam2
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Paper SAM 2 (arXiv:2408.00714): https://arxiv.org/abs/2408.00714
