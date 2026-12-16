# qualcomm/SwinV2-Base

## Resumen

SwinV2-Base es la implementación de Qualcomm del backbone de visión Swin Transformer V2 (paper arXiv:2111.09883), empaquetada para su despliegue optimizado en dispositivos con aceleración NPU de Qualcomm. El modelo clasifica imágenes del dataset ImageNet y, además, puede emplearse como backbone para construir modelos más complejos en tareas específicas de visión por computador. La versión publicada en este repositorio es un export precompilado con la herramienta Qualcomm AI Hub Workbench, orientado a chipsets Snapdragon, Dragonwing y plataformas QCS/SA.

El modelo cuenta con 88,8 millones de parámetros, una resolución de entrada de 256x256 y un checkpoint entrenado sobre ImageNet. Se distribuye en tres formatos de runtime: QNN_DLC en precisión float, QNN_DLC en cuantización w8a16 (pesos de 8 bits y activaciones de 16 bits) y TFLITE en float. El tamaño del modelo es de 339 MB en float y 90,2 MB en w8a16, lo que facilita su inclusión en aplicaciones móviles, automoción o IoT con recursos limitados.

Su relevancia actual radica en que permite ejecutar un backbone de visión de última generación directamente en la NPU de dispositivos Qualcomm con latencias de entre 9,5 y 39 ms por inferencia, según el chipset. Esto habilita casos de uso en el borde (edge) como clasificación de imágenes en tiempo real, preprocesado para modelos mayores o extracción de características sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer V2 (jerárquica con ventanas desplazadas) |
| Parametros totales | 88,8 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 256x256) |
| Tipos de cuantizacion | float, w8a16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | BSD-3-Clause |
| Formato de pesos | QNN_DLC (float y w8a16), TFLITE (float); checkpoint PyTorch en el repo |

## Arquitectura y entrenamiento

SwinV2-Base es un transformer jerárquico de visión que construye representaciones por etapas mediante ventanas de atención desplazadas (shifted window attention). La implementación de referencia procede de `torchvision.models.swin_transformer` y sigue el diseño de Swin Transformer V2 descrito en el paper arXiv:2111.09883. La versión publicada por Qualcomm no modifica la arquitectura del modelo original: lo que añade es el pipeline de exportación, compilación y perfilado mediante Qualcomm AI Hub Workbench para ejecutarlo en NPUs de Qualcomm.

El checkpoint incluido está entrenado sobre ImageNet para clasificación de imágenes. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste fino como RLHF o DPO (no aplicables en un modelo de visión). Tampoco se documentan innovaciones de entrenamiento propias de Qualcomm: el valor añadido está en la optimización para inferencia en dispositivo, con variantes cuantizadas w8a16 que reducen el tamaño del modelo de 339 MB a 90,2 MB.

## Capacidades

- Clasificación de imágenes del dataset ImageNet (entrada 256x256).
- Uso como backbone para modelos de visión más complejos (detección, segmentación, clasificación fine-tuned).
- Extracción de características visuales para tareas downstream.
- Ejecución en NPU de dispositivos Qualcomm con latencias de milisegundos.
- Soporte de cuantización w8a16 para reducir huella de memoria y tamaño de artefacto.
- Exportación con configuraciones personalizadas (pesos fine-tuned, formas de entrada, dispositivo objetivo) mediante la librería Qualcomm AI Hub Models.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo.

## Casos de uso

- Clasificación de imágenes en tiempo real en móviles: el modelo se ejecuta en la NPU de un Snapdragon 8 Elite Gen 5 en 10,86 ms en float (10,165 ms en w8a16), lo que permite clasificar fotogramas de cámara a más de 60 FPS sin salir del dispositivo.
- Automoción y sistemas ADAS: con latencias de 38,9 ms en plataformas SA8295P o QCS8450, el modelo puede integrarse en pipelines de percepción embebidos para clasificar escenas o preprocesar imágenes antes de modelos mayores.
- IoT industrial y domótica: el tamaño de 90,2 MB en w8a16 permite desplegar el modelo en dispositivos con memoria limitada, como plataformas Dragonwing IQ-8275 (24,2 ms en w8a16) o QCS8550.
- Backbone para fine-tuning en tareas específicas: al ser un backbone estándar de torchvision, los equipos pueden reentrenarlo sobre datasets propios y volver a exportarlo con Qualcomm AI Hub Models para su dispositivo objetivo.
- Preprocesado y filtrado en pipelines de visión: el modelo puede actuar como extractor de características para un clasificador ligero posterior, reduciendo el coste computacional frente a ejecutar un modelo completo en la nube.
- Prototipado rápido en Qualcomm AI Hub Workbench: los desarrolladores pueden compilar, perfilar y evaluar el modelo en dispositivos Qualcomm alojados antes de comprometerse con un despliegue en producción.
- Aplicaciones de accesibilidad en wearables y dispositivos portátiles: la combinación de bajo consumo (ejecución en NPU) y tamaño reducido permite clasificación de imágenes en dispositivos con batería limitada.

## Benchmarks y rendimiento

La model card no publica métricas de precisión (top-1, top-5) sobre ImageNet ni resultados de benchmarks estándar como MMLU o HumanEval (no aplicables). Sí se publican tiempos de inferencia por chipset:

| Chipset | Runtime | Precision | Tiempo (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | QNN_DLC | float | 9,528 | 0 - 434 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | QNN_DLC | float | 10,86 | 0 - 453 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | QNN_DLC | w8a16 | 10,165 | 0 - 481 | NPU |
| Snapdragon X2 Elite | QNN_DLC | float | 11,33 | 1 - 1 | NPU |
| Snapdragon 8 Gen 3 Mobile | QNN_DLC | float | 19,947 | 0 - 569 | NPU |
| Snapdragon 8 Gen 1 Mobile | QNN_DLC | float | 38,933 | 0 - 583 | NPU |
| Snapdragon X Elite | QNN_DLC | float | 29,571 | 1 - 1 | NPU |
| Dragonwing IQ-8275 | QNN_DLC | w8a16 | 24,198 | 1 - 4 | NPU |
| Dragonwing IQ-9075 | QNN_DLC | w8a16 | 27,98 | 1 - 3 | NPU |
| SA8295P | QNN_DLC | float | 38,907 | 0 - 412 | NPU |
| SA8650P | QNN_DLC | w8a16 | 30,025 | 0 - 869 | NPU |

Los tiempos de inferencia varían entre 8,7 ms y 38,9 ms según el chipset y la precisión. La model card no incluye métricas de exactitud para estas ejecuciones.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 339 MB en float y 90,2 MB en w8a16 para los pesos; la memoria pico reportada en dispositivo oscila entre 0 y 869 MB según el chipset y la precisión.
- GPU recomendadas: no aplica en el sentido tradicional; el modelo está optimizado para NPUs de Qualcomm (Snapdragon 8 Elite, 8 Gen 3, 8 Gen 1, X Elite, X2 Elite, Dragonwing IQ-8275/IQ-9075/IQ-X7181, QCS8550, QCS8450, SA8295P, SA8650P, SA8255P).
- Cabe en consumer GPU: sí, en cualquier GPU moderna con al menos 1 GB de VRAM si se ejecuta la versión PyTorch original; no obstante, la versión optimizada está pensada para NPUs Qualcomm.
- Opciones de despliegue: QNN_DLC (float y w8a16) mediante QAIRT 2.51, TFLITE (float), y exportación personalizada con la librería Qualcomm AI Hub Models. No se mencionan vLLM, llama.cpp ni Ollama (no aplicables a un modelo de visión).
- Latencia y throughput estimados: 8,7-38,9 ms por inferencia en NPU según chipset; throughput no publicado explícitamente, pero a 10 ms por inferencia equivale a unas 100 imágenes por segundo en el chipset más rápido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SwinV2-Base (Qualcomm) | 88,8 M | Imagen 256x256 | BSD-3-Clause | Hugging Face + Qualcomm AI Hub | Optimizado para NPU Qualcomm, variantes float y w8a16 |
| SwinV2-Base (torchvision) | 88,8 M | Imagen 256x256 | BSD-3-Clause | PyTorch/torchvision | Implementación de referencia sin optimización para dispositivo |
| ViT-Base | ~86 M | Imagen 224x224 o 384x384 | Apache-2.0 (según checkpoint) | Hugging Face, torchvision | Transformer plano, sin jerarquía de ventanas; mayor coste computacional en resoluciones altas |
| ConvNeXt-Base | ~89 M | Imagen 224x224 | MIT/BSD según implementación | Hugging Face, torchvision | CNN moderna con rendimiento comparable en ImageNet; sin optimización específica para NPU Qualcomm |

Los datos de precisión de estos modelos no se incluyen en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgos en la model card; al estar entrenado sobre ImageNet, hereda los sesgos de dicho dataset.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; el riesgo se limita a errores de clasificación en imágenes fuera de la distribución de ImageNet.
- Limitaciones de contexto o idioma: no aplica (modelo de visión sin capacidades lingüísticas); la entrada está fijada a 256x256 en la configuración por defecto, aunque puede personalizarse mediante exportación.
- Restricciones de licencia: BSD-3-Clause permite uso comercial con atribución y sin endoso; revisar los términos del checkpoint de ImageNet subyacente.
- Caveats para producción: los artefactos están compilados para QAIRT 2.51 y chipsets Qualcomm concretos; el rendimiento puede variar en otros dispositivos. La cuantización w8a16 puede degradar ligeramente la precisión respecto a float, aunque la model card no publica métricas comparativas. El repositorio tiene solo 6 descargas y 1 like, lo que sugiere una adopción muy limitada y poca validación comunitaria. El tamaño del repo (1,8 GB) incluye los artefactos exportados y el checkpoint PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/SwinV2-Base
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/swinv2_base
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Repositorio Qualcomm AI Hub Models (SwinV2-Base): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/swinv2_base
- Implementación de referencia en torchvision: https://github.com/pytorch/vision/blob/main/torchvision/models/swin_transformer.py
- Paper Swin Transformer V2: https://arxiv.org/abs/2111.09883
- Web de Qualcomm: https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
