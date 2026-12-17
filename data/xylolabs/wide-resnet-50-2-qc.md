# Xylolabs/Wide-ResNet-50-2-QC

## Resumen

Wide-ResNet-50-2-QC es un paquete de binarios de contexto QNN cuantizados del modelo torchvision Wide ResNet-50-2, preparado por Xylolabs para su ejecución sobre la NPU Hexagon de Qualcomm. El modelo original es una red convolucional de clasificación de imágenes entrenada sobre ImageNet-1K con entradas de 1x3x224x224, y esta versión se distribuye en dos variantes de precisión (W8A8 y W8A16) empaquetadas como ficheros ONNX de contexto listos para onnxruntime-qnn.

El interés de esta ficha radica en que no es un modelo de lenguaje, sino un artefacto de despliegue para visión en el borde: permite ejecutar clasificación de imágenes a 165,23 FPS (W8A8) o 101,71 FPS (W8A16) con latencias medianas de 6,052 ms y 9,832 ms respectivamente sobre un QCS6490 DragonWing con Hexagon HTP v68. El repositorio ocupa aproximadamente 0,1 GB y se publica bajo licencia BSD-3-Clause, heredada del modelo original de torchvision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN Wide ResNet-50-2 (torchvision), compilada a contexto QNN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagen, entrada 1x3x224x224) |
| Tipos de cuantizacion | W8A8 y W8A16 |
| Idiomas soportados | no disponible (tarea de vision, sin texto) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX de contexto QNN (`.onnx`) para onnxruntime-qnn |

## Arquitectura y entrenamiento

La red base es Wide ResNet-50-2 de torchvision, una variante de ResNet-50 con el doble de canales por bloque (factor de ensanchamiento 2) y conexiones residuales. Se trata de una CNN clásica para clasificación de imágenes en ImageNet-1K con resolución de entrada 1x3x224x224. Los detalles concretos de entrenamiento (épocas, aumento de datos, receta de optimización) no están disponibles en la información proporcionada; se asume la receta estándar de torchvision.

La innovación de este paquete no está en el entrenamiento sino en el despliegue: el modelo se compila a binarios de contexto QNN para la NPU Hexagon (HTP v68) y se ofrecen dos configuraciones de cuantización, W8A8 (pesos y activaciones en 8 bits) y W8A16 (pesos en 8 bits y activaciones en 16 bits). La variante W8A16 sacrifica rendimiento (101,71 FPS frente a 165,23 FPS) a cambio de mayor fidelidad numérica frente al modelo FP32, con una similitud coseno de 0,997536 frente a 0,990540 en W8A8.

## Capacidades

- Clasificación de imágenes ImageNet-1K con entradas de 1x3x224x224.
- Inferencia acelerada en NPU Qualcomm Hexagon mediante onnxruntime-qnn.
- Dos modos de precisión seleccionables (W8A8 y W8A16) para equilibrar velocidad y fidelidad.
- Ejecución en dispositivos de borde basados en QCS6490 DragonWing (HTP v68).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de visión general más allá de la clasificación cerrada sobre las clases de ImageNet-1K.

## Casos de uso

- Clasificación de imágenes en tiempo real en dispositivos de borde: con 165,23 FPS en W8A8 sobre QCS6490, el modelo puede procesar flujos de vídeo a 30 o 60 FPS con margen sobrado para tareas de inspección o monitorización.
- Inspección visual en línea de producción: integrado en cámaras industriales con SoC Qualcomm, permite descartar piezas defectuosas con latencias medianas de 6 ms, compatible con cadenas de montaje rápidas.
- Clasificación de productos en comercio minorista o logística: etiquetado automático de artículos en cintas transportadoras usando la NPU Hexagon para no consumir la CPU del dispositivo.
- Filtrado previo en cámaras inteligentes: primera etapa de clasificación rápida que descarta fotogramas irrelevantes antes de enviar imágenes a un modelo mayor en la nube, reduciendo ancho de banda.
- Prototipado de visión en robótica móvil: clasificación de escenas o materiales en robots con SoC Qualcomm, donde el bajo consumo de la NPU Hexagon es crítico para la autonomía.
- Evaluación comparativa de cuantización en hardware Qualcomm: el par W8A8/W8A16 sirve como referencia para medir el impacto de la precisión en latencia y fidelidad (coseno 0,990540 frente a 0,997536) antes de cuantizar modelos propios.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada 1x3x224x224):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---:|---:|---:|---:|
| QCS6490 DragonWing | W8A8 | 69,36 MB | 165,23 FPS | 6,052 ms | 0,990540 |
| QCS6490 DragonWing | W8A16 | 69,42 MB | 101,71 FPS | 9,832 ms | 0,997536 |

No se han publicado en la información disponible resultados de benchmarks de precisión top-1/top-5 sobre ImageNet para estas variantes cuantizadas.

## Requisitos de hardware

- NPU Qualcomm Hexagon HTP v68 (probado en QCS6490 DragonWing); no está pensado para ejecutarse en GPU o CPU genéricas.
- Tamaño de cada binario de contexto: aproximadamente 69,36 MB (W8A8) y 69,42 MB (W8A16).
- No cabe en GPU de consumo convencional en el sentido habitual: el artefacto es un contexto QNN específico de Hexagon, no un modelo ONNX genérico ejecutable en CUDA o ROCm.
- Despliegue mediante onnxruntime-qnn (paquete `onnxruntime-qnn`) junto con `onnxruntime`, `numpy` y `huggingface-hub` para la descarga.
- Script de referencia incluido: `run_edge_vision_qc.py` con parámetros `--ctx-onnx`, `--eval-npz` e `--iters`.
- Throughput y latencia estimados: los valores de la tabla de benchmarks (165,23 FPS / 6,052 ms en W8A8 y 101,71 FPS / 9,832 ms en W8A16) en modo `burst` sobre QCS6490.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wide-ResNet-50-2-QC (este) | no disponible | 1x3x224x224 | 165,23 FPS W8A8 / 101,71 FPS W8A16 en QCS6490 | BSD-3-Clause | Hugging Face, onnxruntime-qnn |
| torchvision Wide ResNet-50-2 (FP32) | no disponible | 1x3x224x224 | no disponible en la informacion | BSD-3-Clause | PyTorch Hub / torchvision |
| Otras variantes ResNet-50 cuantizadas para Hexagon | no disponible | 1x3x224x224 | no disponible | variable | no disponible |

La comparativa con alternativas cuantizadas para Hexagon no está disponible en la información proporcionada; el único punto de referencia directo es el propio modelo FP32 de torchvision, del que este paquete deriva.

## Limitaciones y advertencias

- El artefacto está acoplado a la NPU Hexagon HTP v68: no es portable a otras NPU, GPU o CPU sin recompilación.
- Solo realiza clasificación cerrada sobre las 1.000 clases de ImageNet-1K; no admite prompts, texto ni tareas abiertas.
- La variante W8A8 reduce la fidelidad numérica frente a FP32 (coseno 0,990540), lo que puede degradar la precisión top-1 en clases difíciles; W8A16 mitiga el problema a costa de un 38 % menos de throughput.
- No se han publicado métricas de precisión top-1/top-5 en la información disponible, por lo que no se puede cuantificar la pérdida real de accuracy.
- Los sesgos del modelo original de torchvision (sesgos de clase en ImageNet, rendimiento desigual entre categorías) se heredan sin cambios.
- La licencia BSD-3-Clause permite uso comercial, pero obliga a conservar el aviso de copyright y la cláusula de no endoso; el proyecto es independiente y no está afiliado ni patrocinado por Qualcomm.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del artefacto.
- La fecha de creación y actualización del repositorio (2026-12-16) es posterior a la fecha habitual de consulta; conviene verificar la integridad de los ficheros antes de usarlos en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Wide-ResNet-50-2-QC
- Modelo original torchvision Wide ResNet-50-2: https://pytorch.org/vision/stable/models/wide_resnet.html
- Repositorio de assets de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados (BENCHMARKS.md, referenciado en la model card): no disponible como enlace directo en la información proporcionada.
