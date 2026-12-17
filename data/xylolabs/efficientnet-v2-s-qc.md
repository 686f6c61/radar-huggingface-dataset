# Xylolabs/efficientnet-v2-s-QC

## Resumen

efficientnet-v2-s-QC es una compilación cuantizada del modelo de clasificación de imágenes torchvision EfficientNetV2-S (entrenado sobre ImageNet-1K) en formato de contexto binario QNN para la NPU Hexagon de Qualcomm. Lo publica Xylolabs como proyecto comunitario independiente, no afiliado a Qualcomm, y su objetivo es ofrecer una variante lista para ejecutar inferencia de visión por computador directamente sobre aceleradores Hexagon en dispositivos edge con SoC Qualcomm.

El modelo mantiene la arquitectura EfficientNetV2-S original y se distribuye como un build estático W8A16 (pesos en 8 bits, activaciones en 16 bits), con una entrada fija de 1x3x384x384. El artefacto principal es un binario de contexto QNN de 32,58 MB que se ejecuta mediante `onnxruntime-qnn`, lo que permite desplegar clasificación de imágenes en hardware como el QCS6490 DragonWing (Hexagon HTP v68) sin necesidad de recompilar el grafo.

Su relevancia es práctica: cubre el nicho de modelos de visión cuantizados y empaquetados específicamente para NPUs Hexagon, con métricas publicadas de latencia y throughput en hardware real y con licencia BSD-3-Clause heredada de torchvision, lo que facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNetV2-S (red convolucional con bloques Fused-MBConv y MBConv, escalado compuesto) |
| Parametros totales | no disponible (el repo ocupa 0,1 GB; el binario QNN W8A16 pesa 32,58 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija 1x3x384x384) |
| Tipos de cuantizacion | W8A16 estático (pesos INT8, activaciones 16 bits) |
| Idiomas soportados | no disponible (clasificación de imágenes ImageNet-1K, sin componente textual) |
| Licencia | BSD-3-Clause |
| Formato de pesos | binario de contexto QNN (.onnx de contexto para onnxruntime-qnn); repo con onnxruntime como librería |

## Arquitectura y entrenamiento

El modelo subyacente es EfficientNetV2-S de torchvision, una red neuronal convolucional que combina bloques Fused-MBConv en las primeras etapas y MBConv en las posteriores, con escalado compuesto de profundidad, anchura y resolución. Está entrenado para clasificación de imágenes sobre ImageNet-1K con resolución de entrada de 384x384 píxeles. No se dispone de detalles sobre el proceso de entrenamiento original (número de tokens o imágenes, composición del dataset, uso de regularización o técnicas de aumento) más allá de lo que documenta torchvision.

La innovación de esta publicación no está en la arquitectura, sino en el pipeline de cuantización y compilación: se ha convertido el modelo a un build estático W8A16 y se ha compilado como contexto binario QNN para la NPU Hexagon HTP v68 (modo `burst`). El paquete incluye un script de ejecución (`run_edge_vision_qc.py`) y un archivo de evaluación (`efficientnet_v2_s_eval.npz`) para validar la inferencia en el dispositivo. La fidelidad numérica frente al modelo FP32 se reporta con una similitud coseno de 0,998648, lo que indica una degradación mínima por la cuantización.

## Capacidades

- Clasificación de imágenes ImageNet-1K con entrada fija de 1x3x384x384 píxeles.
- Inferencia acelerada en NPU Qualcomm Hexagon (HTP v68) mediante `onnxruntime-qnn`.
- Ejecución de un único binario de contexto QNN precompilado, sin recompilación en el dispositivo.
- Cuantización W8A16 estática que reduce el tamaño del artefacto a 32,58 MB.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling ni agentes: es exclusivamente un modelo de visión.
- No dispone de capacidades multilingües ni de procesamiento de audio o vídeo.

## Casos de uso

- Clasificación de imágenes en dispositivos edge con SoC Qualcomm: el modelo se ejecuta como contexto QNN sobre la NPU Hexagon, lo que permite clasificar fotogramas en tiempo real (67,32 FPS en QCS6490) sin cargar la CPU ni la GPU.
- Inspección visual en cámaras industriales o de vigilancia: con 14,853 ms de latencia mediana por imagen a 384x384, es adecuado para pipelines de detección de defectos o clasificación de escenas en tiempo casi real sobre hardware embebido.
- Preprocesado de visión en robots y drones: al delegar la inferencia en la NPU, libera los núcleos de aplicación para tareas de control y planificación.
- Clasificación de productos en terminales de punto de venta o inventario: el tamaño reducido del binario (32,58 MB) y la licencia BSD-3-Clause facilitan su empaquetado en aplicaciones comerciales.
- Prototipado de visión en placas de desarrollo DragonWing (QCS6490): el repo incluye script de ejecución y datos de evaluación para medir rendimiento y precisión en el propio dispositivo.
- Validación de pipelines de cuantización: sirve como referencia para equipos que quieran convertir otros modelos torchvision a contexto QNN W8A16 y comparar fidelidad (coseno 0,998648 frente a FP32).

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada 1x3x384x384):

| Hardware | Precision | Binary | Throughput | Median latency | Cosine vs FP32 |
| --- | --- | ---: | ---: | ---: | ---: |
| QCS6490 DragonWing | W8A16 | 32.58 MB | 67.32 FPS | 14.853 ms | 0.998648 |

No se han publicado resultados de benchmarks de precisión (top-1/top-5 en ImageNet) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el binario de contexto QNN ocupa 32,58 MB; el repo completo ocupa 0,1 GB. No se especifica memoria adicional de ejecución en el dispositivo.
- GPU/NPU recomendadas: NPU Qualcomm Hexagon HTP v68 (verificado en QCS6490 DragonWing). No se documenta compatibilidad con otras versiones de HTP ni con GPU convencionales.
- No cabe en GPU consumer en el sentido habitual: el artefacto está compilado para la NPU Hexagon y requiere `onnxruntime-qnn`, no es un GGUF ni un safetensors ejecutable en CUDA o CPU estándar.
- Opciones de despliegue: `onnxruntime` con el proveedor `onnxruntime-qnn`; el repo incluye `run_edge_vision_qc.py` para ejecución y evaluación.
- Latencia y throughput estimados: 14,853 ms de latencia mediana y 67,32 FPS en QCS6490 DragonWing en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| efficientnet-v2-s-QC | no disponible (binario 32,58 MB W8A16) | 1x3x384x384 | 67,32 FPS, 14,853 ms en QCS6490; coseno 0,998648 vs FP32 | BSD-3-Clause | Hugging Face, onnxruntime-qnn |
| EfficientNetV2-S (torchvision, FP32) | ~21,5 M (dato de referencia de torchvision, no confirmado en la información) | 1x3x384x384 | no disponible en esta ficha | BSD-3-Clause | PyTorch/torchvision |
| Otras variantes QNN de EfficientNet | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes ImageNet-1K; no admite otras tareas ni entradas de tamaño distinto a 1x3x384x384.
- El binario está compilado para Hexagon HTP v68 (QCS6490); no se garantiza su funcionamiento en otras versiones de HTP u otros SoC Qualcomm.
- La cuantización W8A16 introduce una pequeña pérdida de fidelidad frente a FP32 (coseno 0,998648); no se publican métricas de precisión top-1/top-5 tras la cuantización.
- No se documentan sesgos específicos del modelo, pero hereda los sesgos del dataset ImageNet-1K de torchvision.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas en clases poco representadas o imágenes fuera de distribución.
- Licencia BSD-3-Clause permite uso comercial con atribución y conservación del aviso de copyright; debe revisarse el archivo NOTICE incluido.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/efficientnet-v2-s-QC
- EfficientNetV2-S en torchvision: https://pytorch.org/vision/stable/models/efficientnetv2.html
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/efficientnet-v2-s-QC/blob/main/BENCHMARKS.md
- NOTICE (referenciado en la model card): https://huggingface.co/Xylolabs/efficientnet-v2-s-QC/blob/main/NOTICE
- Repositorio de assets de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
