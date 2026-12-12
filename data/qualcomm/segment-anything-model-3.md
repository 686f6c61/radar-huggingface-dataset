# qualcomm/Segment-Anything-Model-3

## Resumen

Segment-Anything-Model-3 (SAM3) es un modelo de segmentación de imágenes con vocabulario abierto desarrollado originalmente por Meta (Facebook Research) y empaquetado por Qualcomm para su despliegue optimizado en dispositivos con SoC Snapdragon. A diferencia de las versiones previas de la familia SAM, SAM3 introduce la segmentación guiada por conceptos: a partir de un prompt en lenguaje natural, el modelo genera cajas delimitadoras y máscaras para los objetos que coinciden con esa descripción, sin necesidad de ejemplos visuales previos.

La versión publicada en este repositorio no es el checkpoint original de Meta, sino una exportación pensada para ejecutarse sobre la NPU de Qualcomm mediante el runtime QNN. Qualcomm no distribuye los pesos pre-exportados por restricciones de licencia; en su lugar, proporciona la librería Qualcomm AI Hub Models para que el usuario compile y exporte el modelo con sus propios pesos y configuraciones de entrada.

El modelo se compone de dos submodelos: un backbone visual (SAM3Backbone) de 33,5 M de parámetros y 128 MB en float, y un transformador (SAM3Transformer) de 6,22 M de parámetros y 23,7 MB. La resolución de entrada es de 1008x1008 píxeles y la inferencia se ejecuta íntegramente en la NPU, con latencias que van de los 186 ms a los 2,5 s según el chipset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone visual (SAM3Backbone) + transformador (SAM3Transformer) |
| Parametros totales | 39,72 M (33,5 M backbone + 6,22 M transformer) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | float (los benchmarks publicados usan precisión float) |
| Idiomas soportados | no disponible (prompts en lenguaje natural, idioma no especificado) |
| Licencia | other (restricciones de licencia impiden distribuir los pesos exportados) |
| Formato de pesos | PyTorch; exportación a QNN ONNX y QNN Context Binary |
| Resolución de entrada | 1008x1008 píxeles |
| Tamaño del checkpoint | 128 MB (backbone) + 23,7 MB (transformer) en float |
| Pipeline | image-segmentation |
| Runtime objetivo | QNN (NPU de Qualcomm) |

## Arquitectura y entrenamiento

SAM3 sigue el esquema de la familia Segment Anything: un backbone visual que extrae características de la imagen y un transformador que combina esas características con el prompt para producir máscaras y cajas. La variante empaquetada por Qualcomm separa explícitamente ambos componentes en dos submodelos exportables de forma independiente (SAM3Backbone y SAM3Transformer), lo que permite perfilar y optimizar cada uno por separado en la NPU.

La innovación principal de SAM3 respecto a SAM2 es la segmentación de vocabulario abierto: el modelo acepta una descripción en lenguaje natural ("el perro", "la taza roja") y devuelve las regiones que coinciden, en lugar de requerir puntos, cajas o máscaras de ejemplo. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos deben consultarse en el repositorio original de Meta. Qualcomm no aporta detalles sobre el proceso de exportación más allá de que usa Qualcomm AI Hub Workbench para compilar, perfilar y evaluar el modelo.

## Capacidades

- Segmentación de imágenes guiada por prompt en lenguaje natural (vocabulario abierto).
- Generación de máscaras de segmentación y cajas delimitadoras para los objetos que coinciden con el prompt.
- Segmentación semántica a resolución 1008x1008.
- Ejecución en NPU de Qualcomm mediante runtime QNN, con soporte para ONNX precompilado y QNN Context Binary.
- Exportación con pesos personalizados (checkpoints fine-tuned), formas de entrada personalizadas y configuraciones de dispositivo/runtime a medida mediante la librería AI Hub Models.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá de la imagen y el prompt textual.

## Casos de uso

- Segmentación interactiva en aplicaciones móviles: el usuario escribe o dicta el nombre de un objeto y el modelo devuelve su máscara en tiempo real sobre la NPU del teléfono, con latencias de 186-322 ms en chipsets de la gama Snapdragon 8 Elite Gen 6.
- Edición fotográfica en dispositivo: selección automática de sujetos (personas, animales, objetos) para aplicar recortes, desenfoques o reemplazos de fondo sin enviar la imagen a la nube.
- Visión para robótica y automoción: los SoC de la familia Dragonwing (IQ-8275, IQ-9075, SA8650P, SA8295P) ejecutan el backbone en 2,3-2,5 s y el transformer en unos 520-590 ms, suficiente para tareas de percepción en vehículos y drones.
- Análisis de imágenes médicas o industriales asistido por prompt: el operador describe la estructura de interés ("válvula", "lesión") y el modelo genera la máscara correspondiente para revisión posterior.
- Preprocesado en pipelines de aumento de datos: generación automática de máscaras de objetos para entrenar otros modelos de segmentación o detección con menos etiquetado manual.
- Aplicaciones de realidad aumentada: seguimiento y recorte de objetos concretos en el flujo de cámara, aprovechando la ejecución local en NPU para preservar la privacidad y evitar la latencia de red.

## Benchmarks y rendimiento

Los datos publicados corresponden a latencia de inferencia y memoria pico por submodelo y chipset, no a métricas de calidad de segmentación (IoU, mAP). Se muestran los valores más representativos:

| Submodelo | Runtime | Chipset | Inferencia (ms) | Memoria pico (MB) |
|---|---|---|---|---|
| head | PRECOMPILED_QNN_ONNX | Snapdragon 8 Elite Extreme Gen 6 | 185,9 | 156-165 |
| head | PRECOMPILED_QNN_ONNX | Snapdragon 8 Elite Gen 5 For Galaxy | 231,4 | 131-143 |
| head | QNN_CONTEXT_BINARY | Snapdragon 8 Elite Gen 5 For Galaxy | 215,3 | 0-8 |
| head | PRECOMPILED_QNN_ONNX | Snapdragon X2 Elite | 210,4 | 132 |
| head | PRECOMPILED_QNN_ONNX | Snapdragon 8 Gen 3 | 403,7 | 131-140 |
| vision_backbone | PRECOMPILED_QNN_ONNX | Snapdragon 8 Elite Extreme Gen 6 | 614,5 | 123-131 |
| vision_backbone | PRECOMPILED_QNN_ONNX | Snapdragon 8 Elite Gen 5 For Galaxy | 872,5 | 126-137 |
| vision_backbone | PRECOMPILED_QNN_ONNX | Snapdragon X2 Elite | 782,4 | 529 |
| vision_backbone | PRECOMPILED_QNN_ONNX | Snapdragon 8 Gen 3 | 1670,7 | 20-30 |
| vision_backbone | PRECOMPILED_QNN_ONNX | Dragonwing IQ-8275 | 2466,6 | 83-99 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otras métricas de segmentación) en la información disponible.

## Requisitos de hardware

- El modelo está pensado para ejecutarse en la NPU de SoC Qualcomm, no en GPU convencionales; los benchmarks publicados cubren exclusivamente chipsets Snapdragon y Dragonwing.
- Memoria pico observada: 131-165 MB para el head y 20-949 MB para el vision_backbone, según chipset y runtime.
- Chipsets validados: Snapdragon 8 Elite Extreme Gen 6, 8 Elite Gen 6, 8 Elite Gen 5 For Galaxy, 8 Elite For Galaxy, 8 Gen 3, X2 Elite, X Elite; Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750; SA8650P, SA8255P, SA8295P.
- No se documenta despliegue en vLLM, llama.cpp, Ollama ni TGI (el modelo no es de lenguaje).
- Opciones de despliegue: QNN Context Binary o QNN ONNX precompilado a través de Qualcomm AI Hub Workbench; exportación personalizada con la librería AI Hub Models (v0.68.0).
- Latencia total estimada (head + backbone) en el chipset más rápido documentado: aproximadamente 800 ms (185,9 + 614,5 ms); en Snapdragon 8 Gen 3: aproximadamente 2,1 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| SAM3 (este repo, Qualcomm) | 39,72 M | Segmentación de vocabulario abierto, optimizado para NPU Qualcomm | other (sin pesos distribuidos) | Solo mediante exportación con AI Hub Models |
| SAM2 (Meta) | no disponible en la información | Segmentación con prompts visuales (puntos, cajas, máscaras) | no disponible en la información | Repositorio original de Meta |
| SAM original (Meta) | no disponible en la información | Segmentación con prompts visuales | no disponible en la información | Repositorio original de Meta |

No se dispone de datos de benchmarks comparativos entre SAM3 y las versiones anteriores en la información proporcionada.

## Limitaciones y advertencias

- Qualcomm no distribuye los pesos pre-exportados por restricciones de licencia; es imprescindible compilar y exportar el modelo con la librería AI Hub Models y pesos propios.
- La licencia "other" no especifica en la información disponible los términos exactos de uso comercial; debe consultarse el repositorio original de Meta y la licencia del checkpoint SAM3.
- El modelo está optimizado exclusivamente para hardware Qualcomm; no se documenta su funcionamiento en GPU NVIDIA, AMD o CPU convencionales.
- No hay datos publicados sobre sesgos, tasas de alucinación (falsos positivos de segmentación) ni robustez ante prompts ambiguos.
- El idioma de los prompts en lenguaje natural no está especificado; el rendimiento multilingüe es desconocido.
- La resolución de entrada está fijada en 1008x1008; formas personalizadas requieren reexportación.
- Los benchmarks publicados miden latencia y memoria, no calidad de segmentación; no deben interpretarse como indicadores de precisión.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Segment-Anything-Model-3
- Repositorio original de SAM3 (Meta): https://github.com/facebookresearch/sam3
- Qualcomm AI Hub Models – SAM3: https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/sam3
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Paper (arXiv:2511.16719): https://arxiv.org/abs/2511.16719
- Qualcomm: https://www.qualcomm.com/
