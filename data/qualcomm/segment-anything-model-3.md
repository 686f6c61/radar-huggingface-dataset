# qualcomm/Segment-Anything-Model-3

## Resumen

Segment-Anything-Model-3 (SAM3, "Segment Anything with Concepts") es un modelo de segmentación de imágenes de código abierto desarrollado originalmente por Meta (repositorio `facebookresearch/sam3`) y empaquetado por Qualcomm para su despliegue optimizado en dispositivos con chips Snapdragon y Dragonwing. SAM3 extiende SAM2 incorporando segmentación de vocabulario abierto: a partir de una descripción en lenguaje natural, el modelo produce cajas delimitadoras y máscaras de los objetos que coinciden con esa descripción, sin necesidad de entrenamiento específico por categoría.

Esta ficha corresponde al repositorio de Qualcomm (`qualcomm/Segment-Anything-Model-3`), que no distribuye pesos pre-exportados por restricciones de licencia, sino que proporciona la librería Qualcomm AI Hub Models para compilar y exportar el modelo con configuraciones propias (pesos ajustados, formas de entrada personalizadas y configuraciones de dispositivo/runtime). El modelo se compone de dos módulos principales: un backbone de visión (SAM3Backbone, 33,5 M de parámetros, 128 MB en float) y un transformador (SAM3Transformer, 6,22 M de parámetros, 23,7 MB en float), con una resolución de entrada de 1008×1008 píxeles.

Es relevante ahora porque permite llevar segmentación de vocabulario abierto a dispositivos móviles y de borde con aceleración NPU, con tiempos de inferencia del orden de 200-600 ms por componente en chipsets Snapdragon de última generación, lo que habilita aplicaciones de visión por computador en tiempo real sin depender de la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone de visión (SAM3Backbone) + transformador (SAM3Transformer); segmentación de vocabulario abierto basada en SAM2 |
| Parámetros totales | 39,72 M (33,5 M backbone + 6,22 M transformer) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; entrada de imagen 1008×1008) |
| Tipos de cuantización | Float (precisión float en los benchmarks publicados); cuantizaciones adicionales no disponibles |
| Idiomas soportados | No disponible (prompts en lenguaje natural; idiomas no especificados) |
| Licencia | other (restricciones de licencia impiden distribuir los assets pre-exportados) |
| Formato de pesos | PyTorch; exportable a QNN ONNX y QNN Context Binary para NPU de Qualcomm |

## Arquitectura y entrenamiento

SAM3 se basa en la familia Segment Anything: un backbone de visión que extrae características de la imagen y un transformador que procesa las consultas (incluido el prompt en lenguaje natural) para predecir cajas y máscaras. La innovación principal frente a SAM2 es la segmentación de vocabulario abierto ("Segment Anything with Concepts"), que permite especificar el objeto a segmentar mediante texto en lugar de puntos, cajas o máscaras de referencia.

Los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. El repositorio de Qualcomm no incluye detalles del entrenamiento original de Meta; solo documenta el empaquetado y la optimización para dispositivos Qualcomm mediante Qualcomm AI Hub Workbench, que compila, perfila y evalúa el modelo para ejecutarse en la NPU.

## Capacidades

- Segmentación de imágenes con vocabulario abierto: genera máscaras y cajas delimitadoras a partir de un prompt en lenguaje natural.
- Segmentación guiada por conceptos: identifica objetos que coinciden con una descripción textual, sin entrenamiento específico por categoría.
- Producción conjunta de cajas delimitadoras y máscaras para cada objeto detectado.
- Ejecución optimizada en NPU de chipsets Qualcomm (Snapdragon y Dragonwing) con runtime QNN.
- Exportación configurable: permite compilar con pesos personalizados (checkpoints ajustados), formas de entrada personalizadas y configuraciones de dispositivo/runtime.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multimodalidad de audio en la información disponible.

## Casos de uso

- Segmentación interactiva en aplicaciones móviles: el usuario escribe o dicta una descripción ("el perro marrón") y el modelo devuelve la máscara del objeto; los tiempos de 200-600 ms por componente en Snapdragon 8 Elite lo hacen viable en un flujo de cámara en vivo.
- Edición de fotos y vídeo en el dispositivo: recorte y sustitución de fondos o eliminación de objetos seleccionados por texto, ejecutando el modelo en la NPU sin subir imágenes a la nube por privacidad.
- Automatización de inventario y comercio electrónico: segmentar productos en imágenes de catálogo a partir de descripciones textuales para generar máscaras limpias de recorte.
- Visión para robótica y vehículos de borde: detección y segmentación de objetos relevantes en chipsets Dragonwing (IQ-8275, IQ-9075, SA8650P) con latencias de 500-540 ms por componente, adecuadas para tareas de percepción no críticas en tiempo real.
- Análisis de imágenes médicas o industriales asistido por texto: localizar y delimitar regiones descritas por el operador ("grieta en la soldadura") sin reentrenar el modelo.
- Prototipado rápido de pipelines de segmentación: usar la librería Qualcomm AI Hub Models para exportar el modelo con formas de entrada y checkpoints propios y evaluar su rendimiento en el dispositivo objetivo antes de integrarlo en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (mIoU, AP, etc.) en la información disponible. Sí se publican métricas de rendimiento de inferencia por componente en chipsets Qualcomm (precisión float, unidad de cómputo NPU):

| Componente | Chipset | Runtime | Tiempo de inferencia (ms) | Memoria pico (MB) |
|---|---|---|---|---|
| head | Snapdragon 8 Elite Extreme Gen 6 Mobile | PRECOMPILED_QNN_ONNX | 185,904 | 156-165 |
| head | Snapdragon 8 Elite Gen 5 For Galaxy | PRECOMPILED_QNN_ONNX | 231,432 | 131-143 |
| head | Snapdragon X2 Elite | PRECOMPILED_QNN_ONNX | 210,407 | 132 |
| head | Snapdragon X Elite | PRECOMPILED_QNN_ONNX | 519,914 | 665 |
| head | Dragonwing IQ-9075 | PRECOMPILED_QNN_ONNX | 540,05 | 68-178 |
| vision_backbone | Snapdragon 8 Elite Extreme Gen 6 Mobile | PRECOMPILED_QNN_ONNX | 614,545 | 123-131 |
| vision_backbone | Snapdragon 8 Elite Gen 5 For Galaxy | PRECOMPILED_QNN_ONNX | 872,484 | 126-137 |
| vision_backbone | Snapdragon X2 Elite | PRECOMPILED_QNN_ONNX | 782,434 | 529 |
| vision_backbone | Snapdragon X Elite | PRECOMPILED_QNN_ONNX | 2077,724 | 949 |
| vision_backbone | Dragonwing IQ-9075 | PRECOMPILED_QNN_ONNX | 2366,34 | 105-121 |

Con runtime QNN_CONTEXT_BINARY los tiempos son similares (por ejemplo, head en Snapdragon 8 Elite Extreme Gen 6: 187,91 ms; vision_backbone: 898,927 ms en Snapdragon 8 Elite Gen 5 For Galaxy).

## Requisitos de hardware

- VRAM/RAM estimada: el modelo en float ocupa aproximadamente 152 MB (128 MB backbone + 23,7 MB transformer); la memoria pico medida en dispositivo varía entre 0 y 949 MB según chipset y runtime.
- GPU recomendadas: no aplica GPU de escritorio; el modelo está optimizado para NPU de chipsets Qualcomm (Snapdragon 8 Elite, 8 Elite Gen 5 y Gen 6, X Elite, X2 Elite; Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750; SA8650P, SA8255P, SA8295P).
- Cabe en dispositivo móvil y de borde: sí, con memoria pico de 131-165 MB en los Snapdragon 8 Elite Gen 5/Gen 6 para el head y 40-137 MB para el backbone.
- Opciones de despliegue: Qualcomm AI Hub Models (compilación y exportación), Qualcomm AI Hub Workbench, runtime QNN (PRECOMPILED_QNN_ONNX y QNN_CONTEXT_BINARY) sobre NPU. No se documentan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de segmentación).
- Latencia y throughput: 185-592 ms para el head y 614-2466 ms para el vision_backbone según chipset, en precisión float sobre NPU; no se publica throughput en imágenes por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAM3 (Qualcomm, este repo) | 39,72 M | Imagen 1008×1008 | 185-2466 ms por componente en NPU Qualcomm | other | Pesos no distribuidos; exportación vía Qualcomm AI Hub Models |
| SAM2 (Meta) | No disponible en la información | No disponible | No disponible | No disponible | Repositorio facebookresearch |
| SAM original (Meta) | No disponible en la información | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas; los modelos citados se mencionan solo como referencia de la familia SAM.

## Limitaciones y advertencias

- Restricciones de licencia: el repositorio no puede distribuir los assets pre-exportados; es obligatorio compilar y exportar el modelo con la librería Qualcomm AI Hub Models usando pesos propios. La licencia "other" debe revisarse antes de uso comercial.
- Dependencia de hardware Qualcomm: el rendimiento documentado corresponde a NPU de chipsets Snapdragon y Dragonwing; no hay datos de ejecución en GPU de escritorio ni en CPU.
- Riesgo de alucinación de máscaras: como modelo de vocabulario abierto, puede segmentar objetos que no coinciden con el prompt textual o producir máscaras imprecisas en escenas complejas; no se publican métricas de precisión para cuantificar este riesgo.
- Idiomas: no se especifican los idiomas soportados para los prompts en lenguaje natural.
- Datos de entrenamiento no disponibles: no se puede evaluar la composición del dataset ni posibles sesgos heredados del entrenamiento original de Meta.
- Resolución de entrada fija de 1008×1008: imágenes de mayor resolución requerirán redimensionado o dividido en parches, con posible pérdida de detalle en objetos pequeños.
- Los tiempos de inferencia publicados son por componente (head y vision_backbone) y en precisión float; el coste total del pipeline completo no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Segment-Anything-Model-3
- Implementación original de SAM3 (Meta): https://github.com/facebookresearch/sam3
- Qualcomm AI Hub Models (librería de exportación): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/sam3
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Artículo arXiv referenciado: arxiv:2511.16719
- Web de Qualcomm: https://www.qualcomm.com/
