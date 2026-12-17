# Xylolabs/ShuffleNetV2-x1.0-QC

## Resumen

ShuffleNetV2-x1.0-QC es un paquete de binarios de contexto QNN cuantizados del modelo de clasificación de imágenes ShuffleNetV2 x1.0 de torchvision, compilados específicamente para la NPU Hexagon de Qualcomm. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Qualcomm, y está pensado para ejecutar inferencia de clasificación de imágenes (ImageNet-1K, entrada `1x3x224x224`) sobre aceleradores Hexagon mediante el proveedor QNN de ONNX Runtime.

El modelo no es un transformer de lenguaje, sino una red convolucional ligera de la familia ShuffleNetV2, diseñada originalmente para eficiencia computacional en dispositivos móviles. Esta versión se distribuye en dos variantes de precisión, W8A8 y W8A16, con un tamaño de binario de 3,25 MB, y está orientada a despliegue en el borde (edge) sobre hardware Qualcomm.

Su relevancia radica en que permite ejecutar clasificación de imágenes a alta velocidad (776,95 FPS en W8A8 sobre un QCS6490 DragonWing) con una huella mínima, lo que lo hace útil para pipelines de visión en tiempo real en dispositivos embebidos con NPU Hexagon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ShuffleNetV2 x1.0 (red convolucional ligera, torchvision) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | W8A8 y W8A16 (binarios QNN) |
| Idiomas soportados | no disponible |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX (context binaries QNN para Hexagon HTP v68) |

## Arquitectura y entrenamiento

El modelo base es ShuffleNetV2 x1.0 de torchvision, una red convolucional eficiente que emplea canales de mezcla (channel shuffle) y unidades de convolución diseñadas para minimizar el coste de acceso a memoria, orientada a clasificación de imágenes en ImageNet-1K con entrada de `1x3x224x224`. La versión publicada aquí no es un modelo entrenado desde cero por Xylolabs, sino una compilación y cuantización del modelo original de torchvision para la NPU Hexagon de Qualcomm.

La cuantización se realiza a partir de los pesos del modelo original y se empaqueta como binarios de contexto QNN (formato `.onnx` de contexto) ejecutables con el proveedor `onnxruntime-qnn` sobre Hexagon HTP v68. Se ofrecen dos builds: W8A8 (pesos y activaciones en 8 bits) y W8A16 (pesos en 8 bits, activaciones en 16 bits). No se dispone de información sobre datos de entrenamiento adicionales, número de tokens (no aplica) ni procesos de ajuste fino o RLHF.

## Capacidades

- Clasificación de imágenes sobre ImageNet-1K con entrada `1x3x224x224`.
- Inferencia acelerada en NPU Qualcomm Hexagon (HTP v68) mediante ONNX Runtime con proveedor QNN.
- Dos variantes de precisión: W8A8 (mayor rendimiento) y W8A16 (mayor fidelidad numérica).
- Ejecución de bajo consumo y baja latencia en dispositivos de borde.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de visión).
- No dispone de modo de razonamiento ni capacidades de audio.

## Casos de uso

- Clasificación de imágenes en tiempo real en dispositivos embebidos: con 776,95 FPS en W8A8 sobre QCS6490, el modelo puede procesar flujos de vídeo a alta cadencia para etiquetado de escenas o detección de objetos por clasificación de recortes.
- Automatización industrial con visión: inspección de piezas o control de calidad en líneas de producción donde se requiere inferencia local de baja latencia sin depender de la nube.
- Cámaras inteligentes y vigilancia: clasificación de eventos o categorías visuales en el propio dispositivo, reduciendo el ancho de banda al enviar solo metadatos.
- Robótica y drones: reconocimiento de objetos y escenas a bordo con presupuesto energético limitado, aprovechando la NPU Hexagon.
- Sistemas de retail inteligente: conteo y clasificación de productos en estanterías mediante cámaras conectadas a SoCs Qualcomm.
- Prototipado de pipelines de visión en edge: validación de modelos de clasificación antes de integrarlos en productos finales, usando los binarios QNN ya compilados.
- Aplicaciones de accesibilidad: reconocimiento de escenas o objetos en dispositivos móviles con NPU para asistir a usuarios con discapacidad visual.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada `1x3x224x224`):

| Hardware | Precision | Binary | Throughput | Median latency | Cosine vs FP32 |
| --- | --- | ---: | ---: | ---: | ---: |
| QCS6490 DragonWing | W8A8 | 3.25 MB | 776.95 FPS | 1.287 ms | 0.989931 |
| QCS6490 DragonWing | W8A16 | 3.25 MB | 511.34 FPS | 1.956 ms | 0.995382 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, accuracy top-1/top-5 en ImageNet) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica como VRAM de GPU; el modelo está pensado para NPU Hexagon. El binario ocupa 3,25 MB.
- GPU recomendadas: no aplica; requiere hardware Qualcomm con Hexagon HTP v68 (por ejemplo, QCS6490 DragonWing) para ejecutar los binarios QNN.
- Compatibilidad con GPU consumer: no disponible; los binarios QNN están compilados para Hexagon, no para CUDA/ROCm.
- Opciones de despliegue: ONNX Runtime con proveedor QNN (`onnxruntime-qnn`), ejecutando los binarios de contexto `.onnx` sobre Hexagon.
- Latencia y throughput estimados: 1,287 ms de latencia mediana y 776,95 FPS en W8A8; 1,956 ms y 511,34 FPS en W8A16, sobre QCS6490 DragonWing.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShuffleNetV2-x1.0-QC (este) | no disponible | no aplica | 776,95 FPS (W8A8) en QCS6490 | BSD-3-Clause | Hugging Face, binarios QNN |
| ShuffleNetV2 x1.0 (torchvision original) | no disponible | no aplica | no disponible en esta ficha | BSD-3-Clause | torchvision |
| Otras CNN ligeras para edge (p. ej. MobileNetV2/V3) | no disponible | no aplica | no disponible en esta ficha | variable | múltiples |

No se dispone de datos comparativos detallados con alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo está compilado específicamente para Hexagon HTP v68; no es portable a otras NPU o GPU sin recompilación.
- La cuantización W8A8 introduce una pérdida de fidelidad numérica (cosine 0,989931 frente a FP32) que puede afectar a la precisión de clasificación en casos límite.
- No se han publicado métricas de accuracy top-1/top-5 en la información disponible, por lo que no se puede evaluar el impacto real de la cuantización en la precisión.
- Es un modelo de clasificación de imágenes; no soporta texto, agentes ni razonamiento.
- La licencia BSD-3-Clause permite uso comercial, pero se debe respetar el aviso de copyright y la cláusula de no endoso; el proyecto no está afiliado ni respaldado por Qualcomm.
- Las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un proyecto reciente y sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/ShuffleNetV2-x1.0-QC
- ShuffleNetV2 x1.0 en torchvision: https://pytorch.org/vision/stable/models/shufflenetv2.html
- Repositorio de assets de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card, sin URL directa disponible)
- NOTICE (referenciado en la model card, sin URL directa disponible)
