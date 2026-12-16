# Xylolabs/vit-base-patch16-224-QC

## Resumen

`Xylolabs/vit-base-patch16-224-QC` es una versión cuantizada y compilada del modelo de clasificación de imágenes `google/vit-base-patch16-224` (Vision Transformer, 86 M de parámetros, entrada 1x3x224x224, ImageNet-1K) preparada específicamente para ejecutarse sobre la NPU Hexagon de Qualcomm mediante el backend QNN de ONNX Runtime. El paquete lo publica Xylolabs como proyecto comunitario independiente, sin afiliación con Qualcomm.

El artefacto principal es un contexto binario QNN estático con cuantización W8A16 (pesos en entero de 8 bits, activaciones en 16 bits) para el HTP v68 de Hexagon, lo que permite desplegar clasificación de imágenes en plataformas edge con NPU (por ejemplo, QCS6490 DragonWing) sin necesidad de recompilar el grafo. Según la model card, el binario ocupa 129,25 MB y alcanza 16,91 FPS con 59,152 ms de latencia mediana en ese hardware, con una similitud coseno de 0,948987 frente a la inferencia en FP32.

Su relevancia radica en que ofrece un pipeline reproducible de extremo a extremo (descarga del contexto QNN, script de evaluación con NPZ y métricas publicadas) para llevar un ViT estándar a aceleración NPU en dispositivos Qualcomm, algo poco habitual en el ecosistema open source.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base, patch 16, resolución 224) |
| Parámetros totales | 86 M (modelo base `google/vit-base-patch16-224`); el binario QNN W8A16 ocupa 129,25 MB |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes, entrada fija 1x3x224x224) |
| Tipos de cuantización | W8A16 estático (pesos INT8, activaciones 16 bits) |
| Idiomas soportados | no disponible (tarea de visión, sin componente de texto) |
| Licencia | Apache-2.0 (heredada de `google/vit-base-patch16-224`) |
| Formato de pesos | Contexto binario QNN (`*_w8a16_htpv68_ctx.onnx`), ejecutable con `onnxruntime-qnn`; repo de 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es un Vision Transformer base con parches de 16x16 y 224x224 píxeles de entrada, el backbone estándar de `google/vit-base-patch16-224` entrenado sobre ImageNet-1K para clasificación en 1.000 clases. Este repositorio no reentrena el modelo: toma los pesos originales y los compila a un contexto QNN estático para el Hexagon Tensor Processor v68 en modo `burst`, con cuantización W8A16.

No se dispone de información sobre el proceso de calibración de la cuantización (dataset de calibración, número de muestras, algoritmo de quantización) más allá del resultado publicado: similitud coseno de 0,948987 frente a FP32 sobre la evaluación incluida (`vit-base-patch16-224_eval.npz`). Tampoco se detallan innovaciones técnicas adicionales más allá del propio empaquetado QNN y del script de evaluación `run_edge_vision_qc.py`.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1K con entrada fija 1x3x224x224.
- Inferencia acelerada en NPU Qualcomm Hexagon mediante el backend QNN de ONNX Runtime (`onnxruntime-qnn`).
- Ejecución de un contexto binario estático precompilado para HTP v68, sin compilación en el dispositivo.
- Evaluación reproducible mediante el script incluido y un archivo NPZ de referencia.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión y clasificación.

## Casos de uso

- Clasificación de imágenes en dispositivos edge con NPU Qualcomm: el contexto QNN W8A16 se ejecuta directamente sobre el HTP v68 de plataformas como QCS6490 DragonWing, con 16,91 FPS y 59 ms de latencia mediana, adecuado para cámaras industriales o IoT.
- Inspección visual en línea de producción: con ~17 FPS sostenidos en NPU, el modelo puede clasificar piezas o defectos en cinta transportadora sin depender de la CPU del dispositivo.
- Clasificación de imágenes en robótica y drones: el bajo consumo de la NPU Hexagon permite ejecutar el clasificador en paralelo a otros procesos de control en el mismo SoC.
- Etiquetado automático de grandes lotes de imágenes en servidores con aceleradores Qualcomm: el binario estático simplifica el despliegue y evita recompilar el grafo por cada máquina.
- Validación de pipelines de cuantización: el par binario QNN + NPZ de evaluación sirve como referencia para medir la pérdida de precisión (coseno 0,948987 frente a FP32) de nuevas configuraciones W8A16.
- Prototipado de aplicaciones de visión en entornos Qualcomm: el script `run_edge_vision_qc.py` y las instrucciones de descarga permiten integrar el modelo en pocos pasos con `onnxruntime-qnn`.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada 1x3x224x224):

| Hardware | Precisión | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 | 129,25 MB | 16,91 FPS | 59,152 ms | 0,948987 |

No se han publicado en la información disponible resultados de benchmarks estándar de ImageNet (top-1/top-5) para esta versión cuantizada; la única métrica de fidelidad es la similitud coseno frente a FP32.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (por ejemplo, QCS6490 DragonWing); el contexto está compilado específicamente para esa versión de HTP.
- VRAM/RAM: no disponible como cifra explícita; el binario QNN ocupa 129,25 MB y debe residir en memoria del dispositivo junto con el runtime QNN.
- GPU recomendadas: no aplica; el modelo está pensado para NPU Hexagon, no para GPU NVIDIA/AMD.
- Cabe en hardware consumer Qualcomm (SoCs con Hexagon HTP v68); no está pensado para GPUs de escritorio.
- Despliegue: `onnxruntime` + `onnxruntime-qnn`, con descarga vía `huggingface-hub` y ejecución del script `run_edge_vision_qc.py`.
- Latencia y throughput: 59,152 ms de latencia mediana y 16,91 FPS en QCS6490 DragonWing en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/vit-base-patch16-224-QC | 86 M (ViT-Base), binario W8A16 de 129,25 MB | 1x3x224x224 | no aplica | Apache-2.0 | Hugging Face, formato QNN |
| google/vit-base-patch16-224 | 86 M (ViT-Base) | 1x3x224x224 | no aplica | Apache-2.0 | Hugging Face, pesos originales |
| Otras builds QNN de ViT-Base para Hexagon | no disponible | 1x3x224x224 | no aplica | no disponible | no disponible |

La comparación directa con el modelo original es la más relevante: misma arquitectura y licencia, pero el paquete de Xylolabs añade el contexto QNN W8A16 y métricas de despliegue en NPU. No se han encontrado en la información disponible otras builds QNN comparables para establecer una comparativa más amplia.

## Limitaciones y advertencias

- El contexto QNN está compilado para HTP v68 en modo `burst`; no es portable a otras versiones de Hexagon sin recompilación.
- La cuantización W8A16 introduce una pérdida de fidelidad frente a FP32 (coseno 0,948987); no se publican métricas top-1/top-5 para cuantificar el impacto en precisión de clasificación.
- Entrada fija 1x3x224x224: no admite resoluciones variables ni otras modalidades.
- Modelo puramente de visión y clasificación: sin generación de texto, sin tool calling, sin capacidades multilingües.
- Licencia Apache-2.0 heredada del modelo base; se debe conservar el aviso NOTICE y las atribuciones correspondientes.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- No se documenta el dataset de calibración ni el procedimiento de cuantización, lo que dificulta evaluar sesgos introducidos por la cuantización.
- Riesgo de sesgos heredados del entrenamiento en ImageNet-1K del modelo base (sesgos de representación de clases y dominios visuales).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/vit-base-patch16-224-QC
- Modelo base: https://huggingface.co/google/vit-base-patch16-224
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/vit-base-patch16-224-QC/blob/main/BENCHMARKS.md
- NOTICE: https://huggingface.co/Xylolabs/vit-base-patch16-224-QC/blob/main/NOTICE
- Repositorio de assets de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
