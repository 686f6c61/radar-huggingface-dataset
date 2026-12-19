# qualcomm/Segment-Anything-Model-2

## Resumen

Segment-Anything-Model-2 (SAM 2) es un modelo fundacional de segmentacion de imagenes y video, desarrollado originalmente por Meta y redistribuido por Qualcomm en una version optimizada para sus dispositivos (Snapdragon, Dragonwing y plataformas QCS). Resuelve el problema de la segmentacion de objetos "promptable": dado un punto, una caja o una mascara de entrada, devuelve la mascara del objeto correspondiente, tanto en imagenes estaticas como en fotogramas de video con seguimiento temporal.

Esta ficha corresponde al paquete de Qualcomm, no al checkpoint original de Meta. El repositorio contiene artefactos pre-exportados en ONNX, QNN_DLC y TFLITE, compilados con QAIRT 2.51, listos para ejecutarse en la NPU de chipsets Qualcomm. El checkpoint de referencia es `sam2.1_hiera_t`, la variante "tiny" de la familia Hiera, con unos 39,7 M de parametros en total (33,5 M en el encoder y 6,22 M en el decoder) y una resolucion de entrada de 720p (720x1280).

Su relevancia actual radica en que demuestra que un modelo de segmentacion promptable de calidad puede ejecutarse en tiempo real en hardware movil de bajo consumo, con latencias de decoder del orden de 1 a 14 ms segun el chipset, lo que habilita casos de uso en camaras, edicion movil, realidad aumentada y vision por computador en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2 con backbone Hiera (variante tiny, `sam2.1_hiera_t`); encoder de imagen + memoria y decoder de mascaras promptable |
| Parametros totales | Aproximadamente 39,7 M (33,5 M encoder + 6,22 M decoder) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de entrada de 720p (720x1280) |
| Tipos de cuantizacion | w8a8 (entero 8 bits para pesos y activaciones) y float (sin cuantizar) |
| Idiomas soportados | No disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, QNN_DLC (Qualcomm), TFLITE; libreria PyTorch |
| Tamano del repositorio | 2,1 GB |
| Tamano del modelo (float) | Encoder: 128 MB; decoder: 23,7 MB |
| Resolucion de entrada | 720p (720x1280) |
| Pipeline | image-segmentation |

## Arquitectura y entrenamiento

SAM 2 es un modelo unificado y promptable para segmentacion de imagenes y video. Usa un backbone de vision tipo Hiera (transformer jerarquico) que extrae caracteristicas de cada fotograma, una memoria de caracteristicas que propaga informacion entre fotogramas para el seguimiento temporal en video, y un decoder de mascaras ligero que, a partir de prompts (puntos, cajas o mascaras previas), produce las mascaras de salida. En esta distribucion de Qualcomm, el modelo se divide en encoder y decoder, y se exporta a formatos de runtime especificos de Qualcomm (ONNX, QNN_DLC, TFLITE) para ejecutarse en la NPU.

Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. La model card indica que esta implementacion se basa en el repositorio oficial de Meta (`facebookresearch/sam2`) y que el checkpoint de referencia es `sam2.1_hiera_t`. La innovacion tecnica destacable de esta version es la exportacion y compilacion con Qualcomm AI Hub Workbench (QAIRT 2.51), que permite ejecutar el modelo en NPU con cuantizacion w8a8 y obtener latencias de milisegundos en dispositivos moviles. El modelo original de Meta soporta procesamiento en tiempo real y generalizacion zero-shot.

## Capacidades

- Segmentacion de objetos en imagenes a partir de prompts (puntos, cajas, mascaras).
- Segmentacion y seguimiento de objetos en video mediante memoria temporal entre fotogramas.
- Generalizacion zero-shot a objetos y escenas no vistas durante el entrenamiento.
- Modelo promptable: la misma arquitectura responde a distintos tipos de prompt sin reentrenamiento.
- Procesamiento en tiempo real en hardware Qualcomm (NPU), con latencias de decoder de 1 a 14 ms segun chipset.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- Capacidades multilingues: no aplica (modelo puramente visual).

## Casos de uso

- Edicion de imagen en movil: el usuario toca un objeto en la foto y el modelo devuelve su mascara en milisegundos en la NPU del telefono, habilitando recorte, borrado o reemplazo de fondo sin subir la imagen a la nube.
- Seguimiento de objetos en video en camaras y dispositivos de borde: la memoria temporal de SAM 2 permite mantener la mascara de un objeto a lo largo de los fotogramas, util para vigilancia, deportes o analisis de trafico en chipsets Snapdragon/Dragonwing.
- Realidad aumentada: segmentacion en tiempo real del entorno o de personas para superponer elementos virtuales con oclusion correcta, aprovechando latencias de decoder inferiores a 5 ms en chipsets de gama alta.
- Automatizacion de flujos de anotacion: generar mascaras iniciales de objetos para acelerar el etiquetado de datasets de segmentacion, que luego se revisan manualmente.
- Vision por computador en robotica e industria: segmentacion de piezas o personas en lineas de produccion o robots moviles con hardware Qualcomm QCS/IQ, sin depender de GPU dedicada.
- Herramientas de accesibilidad: seleccion de objetos por voz o toque en aplicaciones moviles para personas con dificultades motoras, con procesamiento local que preserva la privacidad.
- Analisis de imagen medica o cientifica en el borde: segmentacion de regiones de interes en dispositivos con NPU Qualcomm, siempre que el caso de uso no requiera precision clinica certificada.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks academicos (mIoU, J&F, etc.). Si publica una tabla de rendimiento de inferencia del decoder por chipset y runtime:

| Runtime | Precision | Chipset | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|---|
| ONNX | w8a8 | Snapdragon 8 Elite Extreme Gen 6 Mobile | 1,224 | 1 - 145 | NPU |
| ONNX | w8a8 | Snapdragon 8 Elite Gen 6 Mobile | 1,509 | 1 - 131 | NPU |
| ONNX | w8a8 | Snapdragon 8 Elite Gen 5 For Galaxy | 1,512 | 1 - 152 | NPU |
| ONNX | w8a8 | Snapdragon 8 Elite For Galaxy | 1,646 | 0 - 119 | NPU |
| ONNX | w8a8 | Snapdragon X2 Elite | 1,575 | 9 - 9 | NPU |
| ONNX | w8a8 | Snapdragon X Elite | 3,214 | 9 - 9 | NPU |
| ONNX | w8a8 | Snapdragon 8 Gen 1 Mobile | 3,577 | 4 - 144 | NPU |
| ONNX | w8a8 | Dragonwing QCS6490 | 10,223 | 6 - 14 | NPU |
| ONNX | w8a8 | Dragonwing Q-6690 | 13,932 | 4 - 234 | NPU |
| QNN_DLC | float | Snapdragon 8 Elite Gen 5 For Galaxy | 2,638 | 0 - 203 | NPU |
| QNN_DLC | float | Snapdragon 8 Elite For Galaxy | 3,15 | 0 - 200 | NPU |
| QNN_DLC | float | Snapdragon X Elite | 6,226 | 0 - 0 | NPU |
| QNN_DLC | float | Snapdragon 8 Gen 1 Mobile | 8,665 | 0 - 210 | NPU |

No se han publicado resultados de benchmarks de calidad de segmentacion (mIoU, J&F) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; el modelo esta disenado para NPU Qualcomm. El encoder en float ocupa 128 MB y el decoder 23,7 MB, por lo que el modelo completo en float ronda los 152 MB de pesos, mas activaciones.
- GPU recomendadas: no disponible; el despliegue objetivo es NPU Qualcomm (Snapdragon, Dragonwing, QCS). En GPU generica se podria ejecutar la version ONNX con ONNX Runtime, pero no hay datos de rendimiento en la model card.
- Cabe en consumer GPU: no hay datos especificos; por tamano (aproximadamente 40 M de parametros) es un modelo muy ligero que cabria en cualquier GPU consumer, pero esta distribucion esta optimizada para NPU movil.
- Opciones de despliegue: ONNX Runtime (1.30.0), QAIRT 2.51 (QNN_DLC), TFLITE; exportacion personalizada mediante la libreria Qualcomm AI Hub Models (v0.70.0). No se mencionan vLLM, llama.cpp ni Ollama (no aplican a un modelo de vision).
- Latencia y throughput estimados: latencias de decoder de 1,224 ms a 13,932 ms segun chipset y runtime (ver tabla de benchmarks); memoria pico entre 0 y 236 MB segun configuracion. No se proporcionan datos de throughput del encoder.
- Requiere cuenta en Qualcomm AI Hub para ejecutar en dispositivo alojado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAM 2 (esta version, Qualcomm, `sam2.1_hiera_t`) | ~39,7 M (33,5 M encoder + 6,22 M decoder) | 720p (720x1280) | Decoder 1,2-14 ms en NPU Qualcomm | Apache 2.0 | Hugging Face (qualcomm/Segment-Anything-Model-2), artefactos ONNX/QNN_DLC/TFLITE |
| SAM 2 original (Meta, `facebookresearch/sam2`) | No disponible en la informacion | No disponible | No disponible | No disponible en la informacion | GitHub facebookresearch/sam2 |
| SAM (version 1, Meta) | No disponible en la informacion | No disponible | No disponible | No disponible en la informacion | No disponible en la informacion |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa numerica rigurosa con alternativas; los modelos citados se mencionan solo como referencia de categoria.

## Limitaciones y advertencias

- Es un modelo de vision: no genera texto, no soporta tool calling, agentes ni razonamiento multi-paso.
- No hay datos publicados de calidad de segmentacion (mIoU, J&F) en esta distribucion; el rendimiento en calidad debe validarse con el checkpoint original de Meta.
- La version de Qualcomm esta optimizada y compilada para NPU Qualcomm; en otros hardware el rendimiento puede diferir y no esta documentado.
- La cuantizacion w8a8 puede introducir perdida de precision en las mascaras frente a la version float; la model card no cuantifica esa perdida.
- El checkpoint de referencia es la variante tiny (`sam2.1_hiera_t`), la de menor capacidad de la familia; variantes mayores no estan incluidas en este repositorio.
- Riesgo de alucinacion de mascaras: como todo modelo promptable, puede segmentar objetos incorrectos o fragmentar objetos complejos; requiere validacion en produccion.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo visual, puede heredar sesgos del dataset de entrenamiento original de Meta, no detallado aqui.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar los terminos de los runtimes de Qualcomm (QAIRT, QNN) que puedan aplicar.
- Requiere cuenta y posible registro en Qualcomm AI Hub para ejecutar en dispositivo alojado; la exportacion personalizada requiere la libreria Qualcomm AI Hub Models v0.70.0.
- No se especifican idiomas ni capacidades multilingues porque no aplica a un modelo de segmentacion.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Segment-Anything-Model-2
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/sam2
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Repositorio Qualcomm AI Hub Models (SAM 2): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/sam2
- Implementacion original de SAM 2 (Meta): https://github.com/facebookresearch/sam2
- Paper de SAM 2: https://arxiv.org/abs/2408.00714
- Descarga ONNX w8a8: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/sam2/releases/v0.70.0/sam2-onnx-w8a8.zip
- Descarga QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/sam2/releases/v0.70.0/sam2-qnn_dlc-float.zip
- Descarga QNN_DLC w8a8: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/sam2/releases/v0.70.0/sam2-qnn_dlc-w8a8.zip
- Descarga TFLITE w8a8: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/sam2/releases/v0.70.0/sam2-tflite-w8a8.zip
- Qualcomm (corporativo): https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
