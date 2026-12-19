# qualcomm/Segment-Anything-Model

## Resumen

Segment-Anything-Model de Qualcomm es una exportación optimizada del modelo SAM (Segment Anything Model) de Meta para su despliegue en dispositivos con chips Qualcomm (Snapdragon, Dragonwing y plataformas SA). Se trata de un modelo de segmentación de imágenes basado en prompts: el usuario indica mediante puntos o máscaras qué región desea segmentar y el modelo genera la máscara correspondiente sin necesidad de reentrenamiento.

La arquitectura sigue el esquema encoder-decoder de SAM: un encoder ViT-B genera embeddings de la imagen y un decoder ligero (5,11 millones de parámetros, 19,6 MB) opera sobre esos embeddings para producir las máscaras. Qualcomm distribuye los pesos ya exportados en formatos ONNX y TFLite, compilados con QAIRT 2.51 para ejecutarse en la NPU de los chipsets Qualcomm, con tiempos de inferencia del decoder entre 2,6 y 9 ms según el dispositivo.

Su relevancia radica en que permite ejecutar segmentación de imágenes de alta calidad en dispositivos móviles y de borde sin conexión a la nube, con un consumo de memoria reducido y latencias de milisegundos, lo que habilita casos de uso en visión por computador embebida, edición de fotos en móvil o robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (SAM, checkpoint vit_b) |
| Parametros totales | No disponible para el modelo completo; el decoder tiene 5,11 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; resolución de entrada 720p, 720x1280) |
| Tipos de cuantizacion | float (ONNX y TFLite); no se listan otras precisiones |
| Idiomas soportados | No disponible (modelo de visión, sin entrada de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, TFLite (exportados para QAIRT 2.51 y ONNX Runtime 1.30.0) |

## Arquitectura y entrenamiento

El modelo es una adaptación de SAM (Segment Anything Model) de Meta, cuya arquitectura combina un encoder de visión basado en Vision Transformer (variante ViT-B en este checkpoint) y un decoder ligero que recibe los embeddings de la imagen junto con prompts (puntos, cajas o máscaras) para producir máscaras de segmentación. El encoder se divide en dos partes (sam_encoder_part_1 y siguientes) para facilitar su despliegue en NPU, y el decoder (sam_decoder) es la pieza que se ejecuta por cada prompt.

Qualcomm no ha entrenado el modelo desde cero: parte de la implementación de referencia de Meta (facebookresearch/segment-anything) y realiza una exportación y optimización para sus chipsets mediante Qualcomm AI Hub Workbench. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO en la documentación proporcionada, ya que corresponden al modelo original de Meta y no se detallan en esta ficha.

## Capacidades

- Segmentación de imágenes guiada por prompts: puntos, cajas o máscaras como entrada para indicar la región a segmentar.
- Segmentación sin entrenamiento adicional (zero-shot) sobre nuevas imágenes.
- Generación de embeddings de imagen reutilizables para múltiples prompts sobre la misma imagen.
- Ejecución en NPU de chipsets Qualcomm con latencias de milisegundos.
- Exportación personalizable con pesos ajustados, formas de entrada propias y configuraciones de dispositivo mediante la librería Qualcomm AI Hub Models.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es exclusivamente un modelo de visión.

## Casos de uso

- Edición de fotos en dispositivos móviles: el usuario toca un objeto en la pantalla y el modelo genera la máscara para recortarlo o aplicar efectos, con latencias de decoder de 2,6-9 ms en NPU que permiten interactividad en tiempo real.
- Segmentación en aplicaciones de realidad aumentada: superponer elementos virtuales sobre objetos reales detectados mediante prompts de punto, aprovechando la ejecución local sin latencia de red.
- Visión por computador en robótica embebida: segmentar objetos del entorno en plataformas con Snapdragon o Dragonwing para tareas de manipulación o navegación, con consumo de memoria contenido (hasta ~2,3 GB en el encoder en algunos chipsets).
- Análisis de imágenes médicas o industriales en el borde: aislar regiones de interés en inspección de calidad o diagnóstico asistido sin enviar datos sensibles a la nube.
- Automatización de flujos de anotación: generar máscaras preliminares para datasets de entrenamiento de otros modelos de visión, reduciendo el trabajo manual de etiquetado.
- Aplicaciones de accesibilidad: selección de objetos por voz o toque en pantallas táctiles para personas con dificultades motoras, usando el decoder ligero para respuesta inmediata.
- Segmentación interactiva en herramientas de diseño: recortar fondos o elementos en aplicaciones de escritorio o móvil con chips Qualcomm, con la opción de exportar el modelo con formas de entrada personalizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (mIoU, Dice, etc.) en la información disponible. La model card proporciona métricas de rendimiento de inferencia por dispositivo:

| Modelo | Runtime | Precision | Chipset | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|---|
| sam_decoder | ONNX | float | Snapdragon 8 Elite For Galaxy | 3,033 | 0-211 | NPU |
| sam_decoder | ONNX | float | Snapdragon X2 Elite | 2,681 | 4-4 | NPU |
| sam_decoder | ONNX | float | Snapdragon X Elite | 6,084 | 11-11 | NPU |
| sam_decoder | ONNX | float | Snapdragon 8 Gen 1 | 8,988 | 5-232 | NPU |
| sam_decoder | TFLITE | float | Snapdragon 8 Elite For Galaxy | 2,608 | 0-187 | NPU |
| sam_decoder | TFLITE | float | Snapdragon 8 Gen 1 | 7,148 | 0-211 | NPU |
| sam_encoder_part_1 | ONNX | float | Snapdragon 8 Elite For Galaxy | 82,484 | 27-1842 | NPU |
| sam_encoder_part_1 | ONNX | float | Snapdragon X2 Elite | 64,094 | 32-32 | NPU |
| sam_encoder_part_1 | ONNX | float | Snapdragon X Elite | 201,252 | 51-51 | NPU |
| sam_encoder_part_1 | ONNX | float | Snapdragon 8 Gen 1 | 223,639 | 4-2269 | NPU |

## Requisitos de hardware

- VRAM/RAM estimada: el decoder requiere entre 4 y 232 MB de memoria pico según el chipset; el encoder requiere entre 32 MB y ~2,3 GB en los dispositivos listados. El repositorio completo ocupa 7,8 GB.
- GPU recomendadas: el modelo está optimizado para NPU de chipsets Qualcomm (Snapdragon 8 Elite, 8 Gen 1, X Elite, X2 Elite, Dragonwing IQ-8275, QCS8550, QCS8450, SA8775P, SA8650P, SA8255P, SA8295P, entre otros).
- No está pensado para GPU de consumo (RTX 4090, etc.) en esta exportación; para ejecución en GPU convencional habría que usar la implementación original de Meta.
- Opciones de despliegue: ONNX Runtime 1.30.0 y QAIRT 2.51 (TFLite); exportación personalizada mediante la librería Qualcomm AI Hub Models (v0.70.0).
- Latencia y throughput: decoder entre 2,6 y 9 ms; encoder entre 64 y 224 ms según dispositivo. No se proporciona throughput en imágenes por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Segment-Anything-Model (Qualcomm) | Decoder 5,11 M; encoder ViT-B | Imagen 720x1280 | 2,6-9 ms decoder en NPU Qualcomm | Apache 2.0 | Hugging Face (qualcomm) |
| SAM original (Meta) | ViT-B/H/L (~90 M a ~600 M) | Imagen 1024x1024 | No disponible en esta ficha | Apache 2.0 | GitHub facebookresearch |
| Otros modelos de segmentación (p. ej. MobileSAM, FastSAM) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Es un modelo de visión: no procesa texto ni idiomas, por lo que no aplica la evaluación de sesgos lingüísticos.
- Riesgo de alucinación en el sentido de máscaras imprecisas o incompletas en objetos ambiguos, oclusiones o imágenes de baja calidad; SAM original tiene limitaciones conocidas en segmentación de objetos pequeños o finos.
- La resolución de entrada está fijada en 720p (720x1280) para esta exportación; imágenes de otra relación de aspecto requieren reescalado o exportación personalizada.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los componentes de Qualcomm AI Hub y QAIRT.
- El modelo está optimizado para NPU Qualcomm; en otros hardware el rendimiento puede degradarse o requerir conversión.
- No se proporcionan métricas de precisión (mIoU) en la documentación, por lo que la calidad de segmentación debe validarse en el caso de uso concreto.
- El tamaño del repositorio (7,8 GB) incluye múltiples artefactos exportados; el despliegue real solo necesita el subconjunto correspondiente al dispositivo.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Segment-Anything-Model
- Qualcomm AI Hub (modelo SAM): https://aihub.qualcomm.com/models/sam
- Repositorio Qualcomm AI Hub Models (SAM): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/sam
- Implementación original de SAM (Meta): https://github.com/facebookresearch/segment-anything
- Paper SAM (arXiv:2304.02643): https://arxiv.org/abs/2304.02643
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Descarga ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/sam/releases/v0.70.0/sam-onnx-float.zip
- Descarga TFLite float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/sam/releases/v0.70.0/sam-tflite-float.zip
