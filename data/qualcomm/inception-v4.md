# qualcomm/Inception-v4

## Resumen

Inception-v4 es un modelo de clasificacion de imagenes de tipo CNN (red convolucional) publicado por Qualcomm dentro de su catalogo Qualcomm AI Hub Models. No es un modelo entrenado desde cero por Qualcomm: se trata de un paquete de artefactos pre-exportados del checkpoint Inception-v4 de `timm` (`timm/inception_v4.tf_in1k`), entrenado sobre ImageNet, y optimizados para ejecutarse en dispositivos con NPU de Qualcomm (Snapdragon, Dragonwing y QCS).

La relevancia de esta publicacion no esta en la arquitectura, publicada en 2016 (arXiv:1602.07261), sino en el despliegue: incluye binarios ONNX, QNN_DLC y TFLITE en precision float y cuantizados w8a8, con tiempos de inferencia medidos por Qualcomm AI Hub Workbench sobre chipsets concretos. El modelo tiene 42,6 millones de parametros, acepta entradas de 299x299 y ocupa 163 MB en float y 41,6 MB en w8a8.

Esta orientado a desarrolladores que necesitan clasificacion de imagenes en el borde (movil, automotive, IoT industrial) sin pasar por el proceso de compilacion con QAIRT, o que quieren usar el modelo como backbone congelado o reentrenado para tareas de vision especificas. La licencia Apache 2.0 permite uso comercial sin restricciones relevantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN convolucional (Inception-v4, variante con stem reducido de la familia Inception) |
| Parametros totales | 42,6 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 299x299) |
| Tipos de cuantizacion | float y w8a8 (pesos y activaciones 8 bits) |
| Idiomas soportados | no aplica (clasificacion de imagenes; etiquetas en ingles segun ImageNet) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (checkpoint original), ONNX, QNN_DLC, TFLITE |

## Arquitectura y entrenamiento

Inception-v4 es una red convolucional profunda organizada en bloques Inception con factorizacion de convoluciones (3x3 separadas en 1xN y Nx1), mas el modulo de reduccion entre stages, segun el paper arXiv:1602.07261. La implementacion de referencia de este repositorio es la de `timm` (`inception_v4.tf_in1k`), entrenada sobre ImageNet-1k (1,28 M de imagenes, 1000 clases) con la receta estandar de timm, derivada de pesos convertidos desde TensorFlow. Qualcomm no documenta en la model card el numero de tokens o muestras, la composicion del dataset ni el uso de RLHF o DPO, ya que no aplica a un clasificador supervisado.

La innovacion de esta publicacion es de despliegue, no de arquitectura: Qualcomm AI Hub Workbench compila el grafo original (PyTorch) a ONNX, QNN_DLC y TFLITE, genera variantes cuantizadas w8a8 y perfilea la ejecucion en NPU de chipsets cualificados. El resultado son artefactos reproducibles con versiones de SDK fijadas (QAIRT 2.51, ONNX Runtime 1.30.0) y mediciones de latencia y memoria pico por dispositivo.

## Capacidades

- Clasificacion de imagenes en 1000 clases de ImageNet (entrada 299x299).
- Extraccion de caracteristicas: util como backbone para clasificacion, deteccion o segmentacion tras reemplazar la cabeza.
- Fine-tuning: la libreria `ai-hub-models` permite exportar con pesos personalizados y formas de entrada personalizadas.
- Ejecucion en NPU de Qualcomm: tiempos de inferencia medidos entre 0,657 ms y 7,903 ms segun chipset y precision.
- Modo cuantizado w8a8: reduce el tamano de 163 MB a 41,6 MB y reduce la latencia entre 2x y 3x en los chipsets medidos.
- No soporta tool calling, agentes, generacion de texto, vision multimodal ni razonamiento multi-paso: es un clasificador discriminativo.

## Casos de uso

- Clasificacion de imagenes en aplicaciones moviles Android: el paquete TFLITE u ONNX w8a8 (41,6 MB) cabe en el almacenamiento de la app y ejecuta en NPU en menos de 2 ms en Snapdragon 8 Gen 1 o superiores.
- Inspeccion visual en el borde industrial con Dragonwing QCS6490, IQ-8275 o IQ-9075: 1,4-5,8 ms por imagen en w8a8 permite encadenar pipelines de captura y clasificacion en tiempo real con consumo de memoria pico inferior a 5 MB en esos SoC.
- Backbone para modelos derivados: sustituyendo la cabeza de 1000 clases por un clasificador especifico (defectos, producto, especie) y reexportando con pesos personalizados mediante `ai-hub-models`.
- Etiquetado previo y filtrado en pipelines de datos: usar el modelo en float sobre servidor (ONNX Runtime) para clasificar lotes de imagenes antes de entrenar otro modelo.
- Prototipado rapido de productos con NPU: al incluir binarios QNN_DLC firmados con QAIRT 2.51, se puede evaluar el rendimiento real antes de comprometerse con el ciclo de compilacion propio.
- Benchmarking de hardware de Qualcomm: la tabla de latencias por chipset permitida como referencia comparativa al seleccionar plataforma entre Snapdragon 8 Elite, X2 Elite, Dragonwing IQ-X7181 o QCS8450.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (top-1, top-5) en la informacion disponible. La model card solo proporciona rendimiento medido por Qualcomm AI Hub en latencia y memoria pico:

| Chipset | Runtime | Precision | Latencia (ms) | Memoria pico (MB) |
|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 1,636 | 0 - 53 |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 1,688 | 1 - 54 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 1,918 | 0 - 60 |
| Snapdragon X2 Elite | ONNX | float | 2,081 | 1 - 1 |
| Snapdragon X Elite | ONNX | float | 3,943 | 82 - 82 |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 6,763 | 1 - 109 |
| Dragonwing IQ-8275 | ONNX | float | 7,903 | 0 - 5 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a8 | 0,693 | 0 - 100 |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | w8a8 | 0,854 | 0 - 96 |
| Snapdragon X2 Elite | ONNX | w8a8 | 0,657 | 0 - 0 |
| Snapdragon X Elite | ONNX | w8a8 | 1,331 | 40 - 40 |
| Snapdragon 8 Gen 1 Mobile | ONNX | w8a8 | 1,717 | 0 - 143 |
| Dragonwing QCS6490 | ONNX | w8a8 | 5,787 | 1 - 5 |
| Dragonwing IQ-8275 | ONNX | w8a8 | 1,478 | 1 - 5 |
| Dragonwing IQ-9075 | ONNX | w8a8 | 1,369 | 1 - 4 |
| Dragonwing IQ-X7181 | ONNX | w8a8 | 1,331 | 40 - 40 |

La informacion disponible trunca la tabla original en las filas QNN_DLC y TFLITE.

## Requisitos de hardware

- Ejecucion en NPU de Qualcomm: el modelo esta compilado para Snapdragon 8 Elite, X Elite, 8 Gen 1, Dragonwing IQ-8275, IQ-9075, IQ-X7181, QCS6490, QCS8450, QCS8550 y Q-8750 (entre otros listados).
- Memoria pico medida: entre 0 y 143 MB segun chipset y precision; la variante w8a8 suele reducirla.
- En GPU de escritorio: los binarios ONNX pueden ejecutarse en CPU o GPU con ONNX Runtime 1.30.0; no hay mediciones de VRAM publicadas en la informacion disponible. Como orientacion, la variante float ocupa 163 MB en disco y la w8a8 41,6 MB, por lo que la huella de memoria es baja para cualquier GPU consumer actual.
- GPU recomendadas: no hay datos especificos; el modelo esta disenado primariamente para NPU de Qualcomm.
- Caben en GPU consumer: si, dado el tamano de 42,6 M de parametros (cualquier GPU con 2 GB o mas de VRAM puede alojarlo con holgura).
- Opciones de despliegue: ONNX Runtime (1.30.0), QAIRT 2.51 (QNN_DLC), LiteRT/TFLite, y exportacion custom mediante la libreria `ai-hub-models` (v0.70.0).
- Latencia y throughput: 0,657 ms por imagen en Snapdragon X2 Elite en w8a8 (maximo medido); 7,903 ms en Dragonwing IQ-8275 en float (minimo de rendimiento entre los listados).

## Comparativa con modelos similares

No se han publicado datos de precision comparativa en la informacion disponible. A modo de comparacion por disponibilidad y licencia:

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| qualcomm/Inception-v4 | 42,6 M | 299x299 | Apache 2.0 | Paquete HF con ONNX, QNN_DLC y TFLITE |
| timm/inception_v4.tf_in1k | 42,6 M | 299x299 | Apache 2.0 | Checkpoint PyTorch agnóstico de hardware |
| Inception-v3 (timm) | 23,8 M | 299x299 | Apache 2.0 | Checkpoint PyTorch |
| ResNet-50 (timm) | 25,6 M | 224x224 | Apache 2.0 | Checkpoint PyTorch |

Las cifras de Inception-v3 y ResNet-50 son referencia general y no provienen de la model card de Qualcomm; el rendimiento comparativo de precision no esta disponible.

## Limitaciones y advertencias

- Entrenado sobre ImageNet-1k: hereda sesgos de esa base de datos (clases occidentales, etiquetas en ingles, desequilibrio de categorias).
- Riesgo de sobreconfianza en clases fuera de la distribucion de ImageNet; no es apto para clasificacion abierta sin calibracion.
- Solo clasificacion; no genera texto ni soporta tareas de vision linguistica (VQA, captioning).
- Resolucion fija de 299x299: cualquier otro tamano de entrada requiere reexportacion con `ai-hub-models`.
- Las metricas de latencia son especificas de Qualcomm AI Hub Workbench, QAIRT 2.51 y ONNX Runtime 1.30.0; con otras versiones pueden variar.
- La licencia Apache 2.0 no impone restricciones de uso comercial, pero conviene verificar los terminos de las herramientas de compilacion de Qualcomm (QAIRT) si se usa para distribucion.
- La model card no documenta la receta exacta de entrenamiento ni la precision top-1 del checkpoint InceptionNetV4; para aplicaciones sensibles a precision conviene validar con datos propios.
- No se especifica soporte para etiquetas en castellano ni traduccion de clases.
- La model card original esta truncada en la seccion de performance summary (faltan las filas QNN_DLC y TFLITE).

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Inception-v4
- Repositorio Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/inception_v4
- Pagina de Qualcomm AI Hub: https://aihub.qualcomm.com/models/inception_v4
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Paper original Inception-v4: https://arxiv.org/abs/1602.07261
- Implementacion de referencia en timm: https://huggingface.co/timm/inception_v4.tf_in1k
- Web corporativa de Qualcomm: https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
