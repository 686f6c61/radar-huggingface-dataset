# qualcomm/ControlNet-Canny

## Resumen

ControlNet-Canny de Qualcomm es una exportación optimizada para dispositivos Qualcomm de la conocida implementación ControlNet-Canny (lllyasviel/ControlNet), un modelo de generación de imágenes condicionada que utiliza mapas de bordes Canny junto con un prompt de texto para guiar la síntesis de imágenes mediante Stable Diffusion. El modelo resuelve el problema del control espacial preciso en la generación de imágenes: a diferencia de un modelo texto-a-imagen convencional, permite imponer la estructura de una imagen de referencia (sus contornos) sobre la imagen generada, manteniendo la fidelidad estructural mientras se varía el estilo y el contenido semántico.

Qualcomm distribuye este repositorio con artefactos precompilados en formato QNN ONNX y QNN Context Binary cuantizados a w8a16, orientados a la ejecución en NPU y GPU de chipsets Snapdragon y Dragonwing (desde smartphones hasta plataformas de PC y IoT). El repositorio ocupa 87,6 GB, lo que refleja el conjunto de compilaciones y cuantizaciones por chipset más que un único juego de pesos. Su relevancia actual radica en la posibilidad de ejecutar generación de imágenes condicionada de alta resolución completamente en el dispositivo, sin depender de la nube, con licencia Apache 2.0 y soporte de la librería Qualcomm AI Hub Models para exportar con configuraciones personalizadas.

El modelo está etiquetado en Hugging Face con el pipeline `unconditional-image-generation`, aunque en la práctica se trata de generación condicionada por texto e imagen (mapa Canny), tal y como describe su model card.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional tipo ControlNet acoplada a Stable Diffusion (U-Net con bloques de control), según la implementación de lllyasviel/ControlNet |
| Parametros totales | No disponible en la información proporcionada |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de imagen); resolución de salida no indicada, la model card menciona "high-resolution image synthesis" |
| Tipos de cuantizacion | w8a16 (pesos 8 bits, activaciones 16 bits) en las exportaciones precompiladas |
| Idiomas soportados | No disponible (generación de imágenes a partir de prompts de texto; idiomas no declarados) |
| Licencia | apache-2.0 |
| Formato de pesos | PRECOMPILED_QNN_ONNX y QNN_CONTEXT_BINARY (QAIRT 2.51, ONNX Runtime 1.30.0); pesos PyTorch en la librería original |

## Arquitectura y entrenamiento

ControlNet-Canny sigue la arquitectura presentada en el paper arXiv:2302.05543: toma una copia de los bloques del U-Net de Stable Diffusion, congela los pesos originales y entrena copias paralelas con conexiones de cero-convolución que inyectan la señal de control (aquí, un mapa de bordes Canny) en el proceso de difusión. Así, el modelo aprende a respetar la estructura del mapa Canny mientras el modelo base aporta el conocimiento visual del prompt de texto. La implementación de referencia procede del repositorio lllyasviel/ControlNet.

Qualcomm no detalla en la información disponible los datos de entrenamiento, el número de tokens de imagen, la composición del dataset ni si hubo fases de RLHF o DPO; estos extremos corresponden al modelo original de lllyasviel y no se recogen en este repositorio. La innovación principal de esta versión es la cadena de exportación y cuantización de Qualcomm AI Hub Models: compilación a QNN para distintos chipsets, cuantización w8a16 y generación de binarios de contexto QNN listos para desplegar en dispositivos con NPU Hexagon, medido y perfilado con Qualcomm AI Hub Workbench.

## Capacidades

- Generación de imágenes condicionada por un mapa de bordes Canny y un prompt de texto.
- Control estructural preciso de la composición, proporciones y contornos de la imagen generada.
- Síntesis de alta resolución orientada a ejecución en el dispositivo (on-device).
- Ejecución acelerada en NPU/GPU de chipsets Snapdragon y Dragonwing mediante QNN y ONNX Runtime.
- Exportación con configuraciones personalizadas mediante la librería Qualcomm AI Hub Models.
- Perfilado y evaluación en dispositivos Qualcomm reales a través de AI Hub Workbench.
- Soporte de tool calling, agentes, razonamiento multi-paso, multilingüismo y capacidades de visión/audio: no disponibles (no aplican a esta categoría de modelo).

## Casos de uso

- Edición asistida en dispositivos móviles: la aplicación captura la foto del usuario, extrae un mapa Canny y genera una variante estilizada manteniendo la estructura original; el modelo es adecuado porque se ejecuta en la NPU del Snapdragon sin subir la imagen a la nube.
- Bocetado de producto en aplicaciones de diseño: el diseñador dibuja un contorno, se obtiene el mapa Canny y se generan renders fotorrealistas con distintos prompts de material e iluminación, todo en local.
- Generación condicionada en equipos con Snapdragon X Elite / X Plus: integración en aplicaciones de escritorio Windows on Arm para creación de assets gráficos sin conexión.
- Prototipado de interiores en tablets y smartphones: a partir de la planta o el contorno de una habitación, generar variantes de mobiliario y acabados respetando la distribución.
- Realce y restilización de imágenes en aplicaciones de cámara: a partir de una captura se preservan los bordes y se aplican estilos artísticos con un modelo totalmente offline, útil en entornos sin conectividad.
- Despliegue en dispositivos IoT industriales (Dragonwing QCS6490, IQ-8275, QCS8550, IQ-9075): generación de imágenes de referencia para inspección visual o supervisión de procesos, con la ventaja de la cuantización w8a16 y el bajo consumo del NPU.
- Generación condicionada para publicidad y contenidos en dispositivos: misma silueta o logotipo con múltiples variantes controladas por prompt, ejecutando localmente para proteger la propiedad intelectual del material.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una sección de "performance summary" con métricas por dispositivo en Qualcomm AI Hub Workbench, pero no se han proporcionado los valores (latencia, throughput ni calidad de imagen) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; las exportaciones precompiladas son QNN ONNX y QNN Context Binary cuantizadas a w8a16 dentro de un repositorio de 87,6 GB que agrupa compilaciones para más de una docena de chipsets.
- Chipsets soportados según las exportaciones disponibles: Snapdragon 8 Elite Gen 5 for Galaxy, Snapdragon 8 Elite for Galaxy, Snapdragon X2 Elite, Snapdragon X Elite, Snapdragon X Plus 8-Core, Snapdragon 8 Gen 1, Snapdragon 7 Gen 4, Snapdragon 8 Elite Extreme Gen 6, Snapdragon 8 Elite Gen 6, Dragonwing QCS6490, IQ-8275, QCS8550 (Proxy), Q-6690 e IQ-9075.
- Ejecución en GPU de consumo (RTX 4090, etc.): no está soportada por las exportaciones QNN de este repositorio; no se proporcionan artefactos para GPUs NVIDIA.
- Opciones de despliegue: QNN con ONNX Runtime 1.30.0, binarios de contexto QNN con QAIRT 2.51 y la librería Qualcomm AI Hub Models para reexportar. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión condicionada).
- Latencia y throughput estimados: no disponibles en la información proporcionada; se remite a Qualcomm AI Hub Workbench para medirlos por dispositivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ControlNet-Canny (Qualcomm) | No disponible | ControlNet + Stable Diffusion, exportación QNN w8a16 | apache-2.0 | HF Qualcomm, chipsets Snapdragon/Dragonwing | Optimizado para NPU on-device |
| ControlNet-Canny (lllyasviel) | No disponible en la información | ControlNet + Stable Diffusion, PyTorch | No indicada en la información | GitHub lllyasviel/ControlNet | Implementación de referencia, sin optimizar por chipset |
| Otros ControlNet (Depth, Pose, etc.) | No disponible en la información | ControlNet + Stable Diffusion | No disponible | Repositorio original de ControlNet | Diferente señal de control, no son sustitutos directos |

Los modelos comparables de la misma categoría (ControlNet en variantes Canny, Depth, Scribble, etc.) comparten arquitectura y propósito; la diferencia de esta versión es la cadena de compilación y cuantización para dispositivos Qualcomm. La información disponible no incluye datos de rendimiento de los comparables, por lo que no se puede cuantificar la ventaja más allá de la disponibilidad de artefactos precompilados.

## Limitaciones y advertencias

- Los datos de parámetros, benchmarks y calidad de imagen no se han publicado en la información disponible; cualquier evaluación de rendimiento debe realizarse directamente en AI Hub Workbench.
- La salida está condicionada por la calidad y el detalle del mapa Canny: mapas ruidosos o con exceso de detalle degradan la fidelidad estructural.
- Riesgo de alucinación visual y de desviaciones semánticas propias de los modelos de difusión: el prompt de texto puede no corresponderse exactamente con la imagen generada si el mapa Canny entra en conflicto con la semántica solicitada.
- Sesgos heredados del modelo base comprometido de Stable Diffusion y del dataset de entrenamiento de ControlNet; no se proporciona análisis de sesgo en la información disponible.
- Restricción técnica de despliegue: los artefactos son específicos de chipset (NPU/GPU Qualcomm) y de versiones concretas de QAIRT 2.51 y ONNX Runtime 1.30.0; no sirven para GPU NVIDIA, CPU genérica ni Accelerate.
- Licencia Apache 2.0 en este repositorio, pero el uso debe verificar la licencia y las condiciones del modelo base Stable Diffusion asociado a la implementación original.
- El pipeline declarado en Hugging Face es `unconditional-image-generation`, lo que puede llevar a confusión: en la práctica el modelo es condicionado por texto e imagen (Canny).
- El tamaño del repositorio (87,6 GB) puede requerir planificación de almacenamiento y descargas selectivas por chipset.
- No se declaran idiomas soportados para los prompts de texto; no hay garantía de rendimiento uniforme en castellano u otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/ControlNet-Canny
- Implementación original de ControlNet: https://github.com/lllyasviel/ControlNet
- Paper ControlNet: https://arxiv.org/abs/2302.05543
- Librería Qualcomm AI Hub Models (modelo controlnet_canny): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/controlnet_canny
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Web de Qualcomm: https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
- Imagen demo del modelo: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/controlnet_canny/web-assets/model_demo.png
