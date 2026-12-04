# qualcomm/MobileSam

## Resumen

MobileSam es un modelo de segmentación de imágenes basado en prompts, publicado por Qualcomm en su organización de Hugging Face. Se trata de una adaptación del MobileSAM original (una versión ligera de Segment Anything de Meta) exportada y optimizada para ejecutarse en dispositivos con chipsets Qualcomm Snapdragon y Dragonwing, incluyendo teléfonos móviles, plataformas de cómputo y sistemas embebidos. El modelo resuelve el problema de la segmentación interactiva de imágenes sin necesidad de reentrenamiento: el usuario proporciona puntos o máscaras como prompt y el modelo devuelve la máscara de segmentación correspondiente.

Arquitectónicamente es un transformer encoder-decoder: un encoder de imagen (checkpoint vit_t) genera embeddings y un decoder ligero opera sobre ellos para producir las máscaras. La suma de parámetros es muy reducida (6,95M en el encoder y 6,16M en el decoder), lo que lo hace apto para inferencia en el NPU de dispositivos móviles con latencias de pocos milisegundos.

La relevancia actual radica en que permite llevar segmentación tipo SAM a producción en el borde (edge computing) sin depender de GPUs de servidor, con artefactos pre-exportados en ONNX, QNN_DLC y TFLITE listos para desplegar en hardware Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (ViT-Tiny + decoder ligero, basado en MobileSAM) |
| Parametros totales | 13,11M (6,95M encoder + 6,16M decoder) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | Float (los artefactos publicados son float; exportación con configuraciones personalizadas disponible vía AI Hub Models) |
| Idiomas soportados | No disponible (modelo de segmentación de imágenes, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (repo), ONNX, QNN_DLC, TFLITE (artefactos pre-exportados) |

## Arquitectura y entrenamiento

MobileSam sigue el paradigma de Segment Anything: un encoder de imagen basado en Vision Transformer (checkpoint vit_t, 6,95M de parámetros) que procesa la imagen de entrada a resolución 720p (720x1280) y genera embeddings; y un decoder ligero (6,16M de parámetros) que recibe esos embeddings junto con los prompts (puntos o máscaras) y produce la segmentación. El tamaño en disco de los pesos en float es de 26,6 MB para el encoder y 23,7 MB para el decoder.

El modelo deriva de la implementación de MobileSAM disponible en el repositorio de Segment Anything de Meta (referencia arXiv:2306.14289). La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o ajuste fino adicional; esa información no está disponible en la documentación proporcionada. La innovación principal de esta publicación de Qualcomm no es el entrenamiento, sino la exportación y optimización para el stack de inferencia de Qualcomm (QNN, ONNX Runtime, TFLite) con ejecución en NPU.

## Capacidades

- Segmentación de imágenes guiada por prompts: puntos y máscaras como entrada para delimitar el objeto a segmentar.
- Segmentación sin entrenamiento adicional (zero-shot) sobre nuevas imágenes.
- Generación de embeddings de imagen reutilizables para múltiples consultas de segmentación.
- Inferencia en NPU de dispositivos Qualcomm con latencias de milisegundos.
- Exportación a múltiples runtimes: ONNX, QNN_DLC y TFLITE.
- Soporte de compilación con pesos personalizados (checkpoints ajustados) y formas de entrada personalizadas mediante la librería AI Hub Models.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni procesamiento de lenguaje; es exclusivamente un modelo de visión.

## Casos de uso

- Edición fotográfica en móvil: el modelo permite seleccionar objetos con un toque (prompt de punto) y generar máscaras precisas en tiempo real en el propio teléfono, con latencias de 2-6 ms en NPU según el chipset.
- Eliminación de fondos en aplicaciones de cámara: el encoder genera el embedding una vez y el decoder produce máscaras sucesivas para distintos prompts, lo que abarata el procesamiento interactivo.
- Anotación asistida de datasets: integrado en herramientas de etiquetado, acelera la creación de máscaras de segmentación para entrenar otros modelos de visión.
- Visión por computador en automoción: los chipsets SA8650P, SA8255P y SA8295P de Qualcomm aparecen en la tabla de rendimiento, lo que indica viabilidad para segmentación en sistemas de asistencia a la conducción (detección de peatones, carriles u obstáculos).
- Realidad aumentada: segmentación de personas u objetos para efectos de sustitución de fondo o superposición de elementos en tiempo real en gafas y móviles con Snapdragon.
- Robótica y drones con plataformas Dragonwing (IQ-8275, IQ-9075, IQ-X7181): segmentación a bordo para tareas de manipulación o navegación sin conexión a la nube.
- Procesamiento por lotes en el borde: dado el bajo consumo de memoria (decenas a pocos cientos de MB en NPU), se puede ejecutar junto a otros modelos en un mismo dispositivo.

## Benchmarks y rendimiento

La model card publica tiempos de inferencia del decoder por chipset y runtime. Se muestran los valores representativos (float, ONNX y QNN_DLC):

| Chipset | Runtime | Inferencia decoder (ms) | Memoria pico (MB) |
|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 | QNN_DLC | 2,047 | 0 - 87 |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | 2,542 | 0 - 213 |
| Snapdragon 8 Elite Gen 5 For Galaxy | QNN_DLC | 2,526 | 0 - 204 |
| Snapdragon 8 Elite For Galaxy | ONNX | 2,961 | 0 - 211 |
| Snapdragon 8 Elite Gen 6 | QNN_DLC | 3,121 | 0 - 197 |
| Snapdragon 8 Gen 3 | QNN_DLC | 3,702 | 4 - 221 |
| Snapdragon X2 Elite | ONNX | 2,62 | 4 - 4 |
| Snapdragon X Elite | ONNX | 5,913 | 11 - 11 |
| Dragonwing IQ-8275 | QNN_DLC | 5,712 | 0 - 3 |
| Dragonwing IQ-9075 | QNN_DLC | 6,346 | 2 - 5 |
| SA8295P | QNN_DLC | 8,406 | 0 - 185 |
| Snapdragon 8 Gen 1 | QNN_DLC | 8,938 | 0 - 210 |

No se han publicado resultados de benchmarks de calidad de segmentación (mIoU, Dice) en la información disponible; solo se reportan métricas de latencia y memoria.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo está pensado para NPU. El decoder ocupa entre 0 y ~243 MB de memoria pico según chipset y runtime; el encoder es de 26,6 MB en float.
- GPU recomendadas: no se documentan requisitos de GPU de escritorio; el objetivo son NPU integradas en SoC Qualcomm.
- Cabe en hardware de consumo: sí, en teléfonos con Snapdragon 8 Gen 1 en adelante, Snapdragon X Elite/X2 Elite (portátiles) y plataformas Dragonwing.
- Opciones de despliegue: ONNX Runtime 1.28.0, QAIRT 2.51 (QNN_DLC) y TFLite; exportación personalizada con la librería AI Hub Models.
- Latencia: entre ~2 ms y ~9 ms por inferencia del decoder en NPU, según chipset; no se proporcionan datos de throughput del encoder ni de pipelines completos.
- Memoria pico: desde 0 MB hasta ~243 MB en los casos reportados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| MobileSam (Qualcomm) | 13,11M | Imagen 720p + prompts | Apache 2.0 | Hugging Face, artefactos ONNX/QNN/TFLITE |
| MobileSAM (original, Meta) | ~10M (ViT-T) | Imagen + prompts | Apache 2.0 | GitHub facebookresearch/segment-anything |
| Segment Anything (SAM ViT-B) | 91M (solo encoder) | Imagen + prompts | Apache 2.0 | Repositorio oficial de Meta |
| SAM 2 | No disponible en la información | Imagen/vídeo + prompts | Apache 2.0 (versión base) | Repositorio oficial de Meta |

La comparativa se limita a datos de arquitectura y licencia; no se dispone de métricas de calidad comparadas en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo exclusivamente de segmentación de imágenes: no genera texto, no razona y no soporta tool calling ni agentes.
- No se documentan sesgos concretos, pero al derivar de SAM hereda las limitaciones de dominio del dataset de entrenamiento original (posible peor rendimiento en imágenes médicas, aéreas o de baja calidad).
- Riesgo de segmentaciones imprecisas en objetos ambiguos, ocluidos o de bajo contraste; la calidad depende en gran medida de la calidad del prompt.
- Los artefactos publicados están en float; no se ofrecen versiones cuantizadas listas para usar, lo que puede limitar el despliegue en hardware con restricciones de memoria.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los artefactos pre-exportados y del SDK de Qualcomm (QAIRT) que se requieren para ejecutarlos.
- El rendimiento reportado es específico de hardware Qualcomm; en otras plataformas el comportamiento puede diferir y no está documentado.
- No hay información sobre idiomas ni sobre el encoder completo en la tabla de rendimiento (solo se reportan latencias del decoder).
- La fecha de actualización del repositorio (2026-12-02) es posterior a la de creación; verificar la versión de los artefactos antes de integrarlos en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualcomm/MobileSam
- Página del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/mobilesam
- Repositorio AI Hub Models (Qualcomm): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/mobilesam
- Implementación original de Segment Anything (Meta): https://github.com/facebookresearch/segment-anything
- Paper de MobileSAM: https://arxiv.org/abs/2306.14289
- Workbench de Qualcomm AI Hub: https://workbench.aihub.qualcomm.com
- Web de Qualcomm: https://www.qualcomm.com/
