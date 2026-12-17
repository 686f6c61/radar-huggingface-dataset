# Xylolabs/DenseNet-161-QC

## Resumen

DenseNet-161-QC es una conversión cuantizada del modelo torchvision DenseNet-161 para clasificación de imágenes en ImageNet-1K, empaquetada como context binaries de QNN (Qualcomm Neural Network) para ejecutarse sobre la NPU Hexagon de Qualcomm. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Qualcomm, y se distribuye a través de Hugging Face bajo la librería onnxruntime con el runtime onnxruntime-qnn.

El objetivo es llevar una CNN densamente conectada de 161 capas a hardware de borde con aceleración NPU, ofreciendo dos variantes de precisión: W8A8 (pesos y activaciones en 8 bits) y W8A16 (pesos en 8 bits, activaciones en 16 bits). El modelo procesa entradas de 1x3x224x224 y está pensado para escenarios de visión por computador en dispositivos con SoC Qualcomm, como el QCS6490 DragonWing.

Su relevancia radica en que demuestra la viabilidad de desplegar clasificadores de imagen de referencia con cuantización de 8 bits sobre Hexagon HTP v68, alcanzando 133,43 FPS en la variante W8A8 con una latencia mediana de 7,494 ms, manteniendo una similitud coseno de 0,973884 frente al modelo FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-161 (CNN con conexiones densas, torchvision) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 1x3x224x224) |
| Tipos de cuantizacion | W8A8 y W8A16 |
| Idiomas soportados | no disponible (clasificación de imágenes, sin procesamiento de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX (QNN context binaries, .onnx) |
| Entrada | 1x3x224x224 (RGB, ImageNet-1K) |
| Libreria | onnxruntime / onnxruntime-qnn |
| Tamano del repo | 0,1 GB |
| Binarios | 32,28 MB (W8A8), 32,51 MB (W8A16) |

## Arquitectura y entrenamiento

DenseNet-161 es una red convolucional de la familia DenseNet, caracterizada por bloques densamente conectados donde cada capa recibe las salidas de todas las capas anteriores dentro del bloque, lo que favorece la reutilización de características y reduce el número de parámetros frente a arquitecturas equivalentes en profundidad. La versión base procede de torchvision, preentrenada en ImageNet-1K con 1.000 clases y entrada estándar de 224x224 píxeles.

Sobre esa base, Xylolabs genera dos builds cuantizados (W8A8 y W8A16) compilados como context binaries de QNN para la NPU Hexagon HTP v68. No se dispone de información sobre el proceso de calibración, el dataset empleado para cuantización ni los detalles del pipeline de conversión más allá de lo indicado en la model card. La cuantización W8A16 conserva una fidelidad numérica muy alta (coseno 0,999226 frente a FP32) a costa de menor throughput, mientras que W8A8 prioriza velocidad (133,43 FPS) con una caída moderada de precisión numérica (coseno 0,973884).

## Capacidades

- Clasificación de imágenes en ImageNet-1K (1.000 clases) sobre entradas 1x3x224x224.
- Inferencia acelerada en NPU Qualcomm Hexagon (HTP v68) mediante onnxruntime-qnn.
- Dos modos de precisión seleccionables: W8A8 para máximo rendimiento y W8A16 para mayor fidelidad numérica.
- Ejecución en modo `burst` sobre el SoC QCS6490 DragonWing.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es exclusivamente un clasificador de imagen.
- No dispone de modo de razonamiento (thinking) ni capacidades de visión generativa; la "visión" se limita a clasificación.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde con SoC Qualcomm: el modelo se ejecuta sobre Hexagon HTP v68 con latencias de 7,494 ms (W8A8) o 17,464 ms (W8A16), adecuado para cámaras inteligentes y sistemas embebidos que requieren inferencia local sin nube.
- Inspección visual en línea de producción: con 133,43 FPS en W8A8, permite clasificar piezas o productos en cintas transportadoras a velocidad industrial, detectando categorías o defectos dentro de las 1.000 clases de ImageNet o tras fine-tuning.
- Preprocesado y filtrado en pipelines de visión: usar el clasificador como etapa previa para etiquetar grandes volúmenes de imágenes antes de un modelo mayor, aprovechando su bajo coste computacional en NPU.
- Sistemas de vigilancia y análisis de escenas en el borde: clasificación de fotogramas en tiempo real en dispositivos con QCS6490, con la variante W8A16 cuando se prioriza fidelidad numérica sobre throughput.
- Prototipado de aplicaciones de visión con ONNX Runtime: al distribuirse como ONNX context binaries y scripts de ejemplo (`run_edge_vision_qc.py`), sirve como referencia para validar el flujo onnxruntime-qnn antes de portar modelos propios.
- Evaluación comparativa de cuantización en hardware real: los binarios W8A8 y W8A16 permiten medir el compromiso precisión/velocidad (coseno 0,973884 vs 0,999226; 133,43 vs 57,26 FPS) en el mismo dispositivo y decidir la configuración para producción.
- Clasificación offline en dispositivos sin conectividad: al caber en 32 MB por binario y ejecutarse en NPU local, es viable en equipos con almacenamiento y consumo energético restringidos.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada 1x3x224x224):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---:|---:|---:|---:|
| QCS6490 DragonWing | W8A8 | 32,28 MB | 133,43 FPS | 7,494 ms | 0,973884 |
| QCS6490 DragonWing | W8A16 | 32,51 MB | 57,26 FPS | 17,464 ms | 0,999226 |

No se han publicado en la información disponible resultados de benchmarks de precisión top-1/top-5 sobre ImageNet-1K para estas variantes cuantizadas; la model card remite a BENCHMARKS.md para el desglose completo de precisión.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (probado en QCS6490 DragonWing). No se indica compatibilidad con otras versiones de HTP ni con GPU/CPU genéricas.
- VRAM/RAM: no disponible como cifra explícita; los binarios ocupan 32,28 MB (W8A8) y 32,51 MB (W8A16), por lo que la huella de memoria es reducida.
- GPU recomendadas: no aplica; el modelo está compilado para NPU Hexagon, no para GPU NVIDIA/AMD.
- Cabe en hardware de borde (SoC QCS6490), no en el sentido de GPU de consumo; no hay datos de ejecución en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: onnxruntime con el proveedor onnxruntime-qnn; el repositorio incluye `run_edge_vision_qc.py` y un archivo de evaluación `densenet161_eval.npz`.
- Latencia y throughput: 7,494 ms / 133,43 FPS en W8A8 y 17,464 ms / 57,26 FPS en W8A16, medidos en modo `burst` sobre QCS6490.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenseNet-161-QC (W8A8/W8A16) | no disponible | 1x3x224x224 | 133,43 FPS (W8A8) / 57,26 FPS (W8A16) en QCS6490 | BSD-3-Clause | Hugging Face, ONNX QNN |
| torchvision DenseNet-161 (FP32) | no disponible en la información | 1x3x224x224 | no disponible | BSD-3-Clause | PyTorch/torchvision |
| Otras CNN de ImageNet-1K (ResNet, MobileNet) | no disponible en la información | 1x3x224x224 | no disponible | variable | variable |

No se dispone de datos comparativos de otros modelos cuantizados para Hexagon en la información proporcionada; la comparativa se limita a señalar que DenseNet-161-QC es una conversión específica de torchvision DenseNet-161 para QNN, y que no se han publicado cifras de alternativas en este material.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes: no procesa texto, audio ni lenguaje natural; no debe evaluarse como modelo de lenguaje.
- La cuantización introduce pérdida de fidelidad numérica: coseno 0,973884 en W8A8 frente a 0,999226 en W8A16; en tareas sensibles a precisión conviene validar la variante W8A16 o comparar con FP32.
- Dependencia de hardware Qualcomm Hexagon HTP v68: los binarios QNN no son portables a GPU/CPU genéricas sin reconversión; la ejecución fuera de SoC Qualcomm compatibles no está garantizada.
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin endoso; deben respetarse las condiciones de la licencia y el archivo NOTICE.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Sin datos de sesgos, robustez frente a dominios fuera de ImageNet-1K ni comportamiento ante imágenes adversarias; no se han publicado evaluaciones de este tipo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No se especifican los detalles de calibración de la cuantización ni el conjunto de datos empleado, lo que dificulta reproducir el proceso.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/DenseNet-161-QC
- DenseNet-161 en torchvision: https://pytorch.org/vision/stable/models/densenet.html
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/DenseNet-161-QC/blob/main/BENCHMARKS.md
- NOTICE (referenciado en la model card): https://huggingface.co/Xylolabs/DenseNet-161-QC/blob/main/NOTICE
- Repositorio de assets de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
