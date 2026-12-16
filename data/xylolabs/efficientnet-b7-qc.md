# Xylolabs/efficientnet-b7-QC

## Resumen

`Xylolabs/efficientnet-b7-QC` es una compilación cuantizada de `google/efficientnet-b7` en forma de context binaries de QNN para ejecutar clasificación de imágenes ImageNet-1K sobre la NPU Hexagon de Qualcomm. El autor, Xylolabs, no entrena un modelo nuevo: toma los pesos de EfficientNet-B7 y los empaqueta como build estático `W8A16` con entrada fija `1x3x600x600`, listo para consumirse con `onnxruntime-qnn`.

El interés práctico está en el despliegue en el borde: permite correr un clasificador de 600x600 píxeles a 7,32 FPS con latencia mediana de 136,629 ms sobre un QCS6490 DragonWing (Hexagon HTP v68), con una similitud coseno de 0,999651 frente al modelo FP32. El repositorio ocupa unos 0,2 GB y el binario principal pesa 118,72 MB.

Es una pieza de infraestructura más que un modelo de propósito general: no genera texto ni razona, y su utilidad depende de disponer de hardware Qualcomm compatible con el target HTP v68.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B7 (red convolucional con compound scaling), compilada como context binary QNN |
| Parametros totales | no disponible en la informacion proporcionada (EfficientNet-B7 original: ~66 M, dato no confirmado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija `1x3x600x600`) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits), build estático |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente lingüístico) |
| Licencia | Apache-2.0 (heredada de `google/efficientnet-b7`) |
| Formato de pesos | context binary QNN (`*_ctx.onnx`) para Hexagon HTP v68; repo con `run_edge_vision_qc.py` y `efficientnet-b7_eval.npz` |

## Arquitectura y entrenamiento

El modelo subyacente es EfficientNet-B7, una CNN de la familia EfficientNet que escala profundidad, anchura y resolución de forma conjunta mediante compound scaling. La variante B7 es la de mayor tamaño de la serie original y opera con entrada de 600x600 píxeles para clasificación en ImageNet-1K (1000 clases).

Xylolabs no documenta entrenamiento propio ni fine-tuning: el trabajo consiste en exportar y compilar los pesos originales de Google a un context binary de QNN con precisión `W8A16`, fijando la forma de entrada y el target de hardware (Hexagon HTP v68 en modo `burst`). El paquete incluye un script de evaluación (`run_edge_vision_qc.py`) y un archivo NPZ de evaluación para medir precisión y latencia en dispositivo.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1K con entrada RGB de 600x600 píxeles.
- Inferencia acelerada en NPU Hexagon mediante `onnxruntime-qnn` y context binaries QNN.
- Ejecución en modo `burst` sobre HTP v68, con throughput medido de 7,32 FPS.
- Evaluación reproducible en dispositivo mediante el script y el NPZ incluidos.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Clasificación de imágenes en dispositivos Qualcomm: integración directa en aplicaciones Android o Linux embebido con QCS6490 para etiquetar fotografías o frames de cámara a ~7 FPS sin salir de la NPU.
- Inspección visual en el borde: control de calidad en línea de producción donde la latencia de 136 ms por imagen permite descartar piezas defectuosas en tiempo real.
- Clasificación de cultivos o plagas en dispositivos de campo: el binario de 118,72 MB cabe en almacenamiento embebido y evita enviar imágenes a la nube.
- Filtrado previo en cámaras inteligentes: primer nivel de clasificación para decidir qué frames merecen subirse a un servidor o procesarse con un modelo mayor.
- Prototipado de pipelines de visión con ONNX Runtime: el repositorio incluye script de evaluación y NPZ, útil para validar precisión y latencia antes de integrar en producción.
- Benchmarking de NPUs Hexagon: caso de referencia para comparar throughput y fidelidad numérica (coseno 0,999651 frente a FP32) entre builds W8A16 y otras precisiones.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada `1x3x600x600`):

| Hardware | Precision | Binary | Throughput | Median latency | Cosine vs FP32 |
| --- | --- | ---: | ---: | ---: | ---: |
| QCS6490 DragonWing | W8A16 | 118.72 MB | 7.32 FPS | 136.629 ms | 0.999651 |

No se han publicado en la información disponible resultados de precisión top-1/top-5 sobre ImageNet-1K ni comparativas con otros modelos.

## Requisitos de hardware

- NPU Qualcomm Hexagon HTP v68 (probado en QCS6490 DragonWing); el context binary está compilado para ese target concreto.
- Almacenamiento: ~0,2 GB para el repositorio completo; binario principal de 118,72 MB.
- Memoria: no disponible en la información proporcionada.
- No está pensado para GPU NVIDIA ni CPU genérica: el artefacto es un context binary QNN, no un ONNX estándar ejecutable en cualquier backend.
- Despliegue: `onnxruntime` + `onnxruntime-qnn`, con descarga vía `huggingface-hub` (`hf download`) y ejecución mediante `run_edge_vision_qc.py`.
- Latencia y throughput medidos: 136,629 ms medianos y 7,32 FPS en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/efficientnet-b7-QC | no disponible (build W8A16 de EfficientNet-B7) | 1x3x600x600 | no aplica | Apache-2.0 | Hugging Face, target Hexagon HTP v68 |
| google/efficientnet-b7 | no disponible en la informacion | 600x600 | no aplica | Apache-2.0 | Hugging Face, pesos originales |
| Otras variantes EfficientNet (B0-B6) | no disponible en la informacion | variable | no aplica | Apache-2.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a otras compilaciones QNN o a variantes de EfficientNet en la información proporcionada.

## Limitaciones y advertencias

- El context binary está compilado específicamente para Hexagon HTP v68; no es portable a otras NPUs ni a GPU/CPU sin recompilación.
- La forma de entrada está fija en `1x3x600x600`; no admite resoluciones variables sin reconstruir el build.
- No se publican métricas de precisión top-1/top-5 en la información disponible; la única fidelidad reportada es la similitud coseno frente a FP32 (0,999651), que no equivale a exactitud de clasificación.
- Es un modelo de visión exclusivamente: no sirve para tareas de texto, razonamiento ni generación.
- Licencia Apache-2.0 heredada de `google/efficientnet-b7`; revisar `NOTICE` para atribuciones.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni soporte documentado más allá de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/efficientnet-b7-QC
- Modelo base: https://huggingface.co/google/efficientnet-b7/tree/7fb0338488c4
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, dentro del repositorio)
- Script de ejecución: `efficientnet-b7-qc/run_edge_vision_qc.py` (incluido en el repositorio)
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
