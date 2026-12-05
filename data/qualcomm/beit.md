# qualcomm/Beit

## Resumen

Beit es un modelo de clasificación de imágenes basado en la arquitectura BEiT (Bidirectional Encoder representation from Image Transformers), originalmente desarrollada por Microsoft Research y publicada en el paper "BEiT: BERT Pre-Training of Image Transformers" (arXiv:2106.08254). Esta versión concreta ha sido exportada y optimizada por Qualcomm para su despliegue en dispositivos con aceleración NPU de la familia Snapdragon y Dragonwing, dentro del ecosistema Qualcomm AI Hub Models.

El modelo clasifica imágenes del dataset ImageNet y también puede emplearse como backbone para tareas de visión más complejas (detección, segmentación, clasificación fine-tuned). Cuenta con 92 millones de parámetros, trabaja con entradas de 224x224 píxeles y tiene un tamaño en coma flotante de 351 MB, lo que lo hace adecuado para inferencia en el borde (edge).

Su relevancia actual radica en que Qualcomm distribuye artefactos pre-exportados en formatos ONNX, QNN_DLC y TFLite, con cuantización w8a16 opcional, lo que permite desplegarlo en móviles y plataformas embebidas con latencias de pocos milisegundos por imagen sobre NPU, sin necesidad de infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Vision Transformer con pre-entrenamiento enmascarado (BEiT) |
| Parametros totales | 92,0 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224x224 px) |
| Tipos de cuantizacion | float (FP32/FP16 segun runtime) y w8a16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX, QNN_DLC, TFLite (artefactos pre-exportados); PyTorch para exportacion personalizada |

## Arquitectura y entrenamiento

BEiT es un Vision Transformer que se pre-entrena con un objetivo de modelado enmascarado inspirado en BERT: se enmascaran parches de la imagen y el modelo predice los tokens visuales correspondientes (obtenidos de un tokenizer de imágenes tipo dVAE). Posteriormente se afina de forma supervisada para clasificación. La implementación de referencia es la de Microsoft (repositorio unilm), y esta versión de Qualcomm parte de ese checkpoint afinado en ImageNet.

Qualcomm no aporta detalles adicionales sobre el dataset de entrenamiento más allá del checkpoint ImageNet, ni sobre el número de tokens o el uso de RLHF/DPO (no aplicable a un modelo de visión). La innovación destacable de esta ficha no está en el entrenamiento sino en el despliegue: exportación compilada para el Qualcomm AI Hub Workbench, con soporte de cuantización w8a16 y ejecución sobre NPU, lo que reduce la latencia de inferencia entre 2 y 4 veces respecto a la versión en coma flotante en varios chipsets.

## Capacidades

- Clasificación de imágenes de ImageNet (1.000 clases) con entrada de 224x224 píxeles.
- Uso como backbone de características visuales para modelos de visión de mayor complejidad.
- Inferencia acelerada por NPU en dispositivos Snapdragon y Dragonwing.
- Soporte de exportación personalizada con pesos fine-tuned, formas de entrada a medida y configuraciones de dispositivo/runtime.
- Compatibilidad con runtimes ONNX Runtime, QNN (Qualcomm Neural Network) y TFLite.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Clasificación de imágenes en aplicaciones móviles: integración del artefacto TFLite u ONNX en apps Android para etiquetar fotos en el dispositivo con latencias de 2 a 15 ms por imagen sobre NPU.
- Moderación de contenido visual en el borde: filtrado rápido de imágenes antes de subirlas a un servidor, aprovechando la baja huella de memoria (por debajo de 450 MB en pico).
- Extracción de características para búsqueda visual: uso del backbone BEiT para generar embeddings y alimentar un índice vectorial en dispositivos con recursos limitados.
- Preprocesado en pipelines de cámara industrial o IoT: clasificación de frames en plataformas Dragonwing (QCS8550, IQ-8275, etc.) para disparar acciones locales sin conexión.
- Base para fine-tuning en dominios específicos: reentrenamiento del checkpoint y exportación con la librería Qualcomm AI Hub Models para adaptarlo a clasificación médica, agrícola o de defectos de fabricación.
- Prototipado rápido en Qualcomm AI Hub Workbench: perfilado y evaluación del modelo sobre dispositivos alojados antes de comprometerse con un despliegue físico.
- Aplicaciones de realidad aumentada: reconocimiento de objetos o escenas en tiempo real en gafas o móviles con Snapdragon 8 Gen 1 o superiores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (top-1/top-5 en ImageNet, MMLU, HumanEval, etc.) en la información disponible. Sí se dispone de métricas de latencia y memoria pico por dispositivo y runtime:

| Chipset | Runtime | Precision | Latencia (ms) | Memoria pico (MB) |
|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 | ONNX | float | 4,679 | 0 - 187 |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | float | 7,489 | 0 - 304 |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | w8a16 | 2,285 | 0 - 214 |
| Snapdragon X2 Elite | ONNX | float | 7,398 | 2 - 2 |
| Snapdragon X Elite | ONNX | float | 15,258 | 184 - 184 |
| Snapdragon 8 Gen 3 | ONNX | float | 10,605 | 1 - 445 |
| Snapdragon 8 Gen 1 | ONNX | float | 13,915 | 1 - 418 |
| Dragonwing IQ-8275 | ONNX | w8a16 | 6,011 | 1 - 5 |
| Dragonwing QCS8550 (Proxy) | ONNX | w8a16 | 6,535 | 0 - 98 |
| Dragonwing Q-6690 | ONNX | w8a16 | 115,71 | 1 - 413 |

En todos los casos la unidad de cómputo principal es la NPU. La cuantización w8a16 reduce la latencia entre 2 y 4 veces respecto a float en los chipsets comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido de GPU de servidor; el modelo está pensado para NPU integrada. En float ocupa 351 MB de pesos; con w8a16 aproximadamente la mitad.
- Memoria pico observada en dispositivo: entre 1 MB y 445 MB según chipset y precisión.
- GPU recomendadas: no es un modelo orientado a GPU de escritorio; los artefactos están compilados para NPU Qualcomm. Para uso en GPU convencional habría que exportar desde PyTorch y ejecutar con ONNX Runtime o similar.
- Cabe en hardware de consumo: sí, en móviles y portátiles con Snapdragon 8 Gen 1 o superior, Snapdragon X Elite/X2 Elite y plataformas Dragonwing.
- Opciones de despliegue: ONNX Runtime (1.30.0), QAIRT 2.51 (QNN_DLC), TFLite, y la librería Qualcomm AI Hub Models para exportación personalizada.
- Latencia y throughput: entre 2,285 ms y 115,71 ms por imagen según chipset y precisión (ver tabla de benchmarks). No se proporcionan cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Enfoque de despliegue |
|---|---|---|---|---|
| Qualcomm Beit (esta ficha) | 92 M | 224x224 | BSD-3-Clause | Optimizado para NPU Qualcomm (ONNX/QNN/TFLite) |
| BEiT base original (Microsoft) | ~86 M | 224x224 | Licencia del repositorio unilm (no disponible en detalle) | PyTorch, orientado a GPU/servidor |
| ViT-B/16 (referencia) | ~86 M | 224x224 | Apache 2.0 (segun checkpoint) | PyTorch, ONNX generico |
| DeiT-B (referencia) | ~86 M | 224x224 | Apache 2.0 (segun checkpoint) | PyTorch, ONNX generico |

No se dispone de datos de precisión comparada (top-1 ImageNet) en la información proporcionada para establecer una comparación cuantitativa de rendimiento frente a estas alternativas.

## Limitaciones y advertencias

- Solo clasifica imágenes de ImageNet (1.000 clases); fuera de ese dominio su precisión decae y requiere fine-tuning.
- No procesa texto ni lenguaje: no es un modelo conversacional ni soporta instrucciones.
- Riesgo de sesgo heredado del dataset ImageNet, con posibles desequilibrios por clase, contexto cultural y representación.
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza en imágenes ambiguas o fuera de distribución.
- La cuantización w8a16 puede degradar ligeramente la precisión frente a float; conviene validar en el dominio objetivo antes de producción.
- Los artefactos están compilados para NPU Qualcomm; su uso en otras plataformas requiere reexportación.
- La licencia BSD-3-Clause permite uso comercial, pero conviene revisar las condiciones del checkpoint original de Microsoft y de los artefactos de Qualcomm AI Hub.
- Las métricas de latencia corresponden a configuraciones específicas de chipset y versión de SDK; pueden variar con actualizaciones de firmware o runtime.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualcomm/Beit
- Página del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/beit
- Repositorio Qualcomm AI Hub Models (Beit): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/beit
- Workbench de Qualcomm AI Hub: https://workbench.aihub.qualcomm.com
- Implementación original de BEiT (Microsoft unilm): https://github.com/microsoft/unilm/tree/master/beit
- Paper BEiT (arXiv:2106.08254): https://arxiv.org/abs/2106.08254
- Qualcomm (sitio corporativo): https://www.qualcomm.com/
