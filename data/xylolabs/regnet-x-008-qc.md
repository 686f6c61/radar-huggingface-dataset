# Xylolabs/regnet-x-008-QC

## Resumen

regnet-x-008-QC es un paquete de binarios de contexto QNN cuantizados del modelo torchvision RegNetX-800MF, una red neuronal convolucional para clasificacion de imagenes en ImageNet-1K con entrada `1x3x224x224`. Lo publica Xylolabs como proyecto comunitario independiente, sin afiliacion con Qualcomm, y esta orientado a la ejecucion en la NPU Hexagon de plataformas Qualcomm (concretamente HTP v68).

El repositorio no contiene pesos en el sentido habitual (safetensors o GGUF), sino binarios `.onnx` de contexto QNN listos para el runtime `onnxruntime-qnn`, en dos variantes de precision: W8A8 y W8A16. El objetivo es ofrecer inferencia de muy baja latencia en dispositivos edge con NPU Qualcomm, con una licencia permisiva BSD-3-Clause heredada de torchvision.

Es relevante para desarrolladores que despliegan vision por computador en hardware Qualcomm (por ejemplo, placas basadas en QCS6490) y necesitan un clasificador ligero ya compilado para Hexagon, con metricas publicadas de rendimiento y fidelidad numerica frente a FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (familia RegNetX, torchvision RegNetX-800MF) |
| Parametros totales | no disponible (el nombre indica 800MF, unos 800 millones de FLOPs, no parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija `1x3x224x224`) |
| Tipos de cuantizacion | W8A8 y W8A16 (binarios QNN) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente de texto) |
| Licencia | BSD-3-Clause |
| Formato de pesos | binarios de contexto QNN (`.onnx`) para onnxruntime-qnn; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es RegNetX-800MF de torchvision, una red convolucional de la familia RegNet disenada mediante busqueda de arquitectura con reglas de escalado de anchura y profundidad. Opera sobre imagenes RGB de 224x224 y produce logits de clasificacion para las 1000 clases de ImageNet-1K.

El repositorio no documenta el proceso de entrenamiento ni los datos utilizados mas alla de la referencia a ImageNet-1K como tarea del modelo base de torchvision. La contribucion de este paquete es la cuantizacion y compilacion a binarios de contexto QNN para la NPU Hexagon (HTP v68), en dos configuraciones: W8A8 (pesos y activaciones en 8 bits) y W8A16 (pesos en 8 bits, activaciones en 16 bits). No se mencionan tecnicas de RLHF, DPO ni innovaciones de decodificacion, al no tratarse de un modelo generativo.

## Capacidades

- Clasificacion de imagenes de 1000 clases (ImageNet-1K) con entrada fija `1x3x224x224`.
- Inferencia acelerada en NPU Qualcomm Hexagon mediante `onnxruntime-qnn` (backend QNN).
- Dos variantes de precision: W8A8, orientada a maximo rendimiento, y W8A16, orientada a mayor fidelidad numerica.
- Ejecucion en modo `burst` en HTP v68, segun las metricas publicadas.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo de vision generativo ni de audio; es exclusivamente un clasificador discriminativo.

## Casos de uso

- Clasificacion de imagenes en tiempo real en dispositivos edge con NPU Qualcomm: con 1089,77 FPS en W8A8 sobre QCS6490, el modelo permite procesar flujos de video a resolucion 224x224 con margen sobrado para tareas de filtrado o etiquetado previo.
- Control de calidad industrial en lineas de produccion: integrado en camaras conectadas a placas QCS6490, clasifica piezas o defectos con latencia mediana inferior a 1 ms en W8A8, adecuado para inspeccion en cadena.
- Clasificacion en camaras de vigilancia o domotica: al ejecutarse en la NPU local sin depender de la nube, reduce el ancho de banda y preserva la privacidad al no enviar imagenes fuera del dispositivo.
- Prototipado rapido de pipelines de vision en hardware Qualcomm: los binarios QNN listos para usar permiten validar el rendimiento real de la NPU antes de invertir en un pipeline de cuantizacion propio.
- Clasificacion de bajo consumo en robots o drones: la variante W8A16 ofrece mayor fidelidad numerica (coseno 0,996 frente a FP32) con 559,06 FPS, util cuando la precision de las etiquetas prima sobre el throughput.
- Benchmarking y comparacion de backends: el repositorio incluye un script de evaluacion (`run_edge_vision_qc.py`) y un archivo `eval.npz`, lo que facilita medir latencia y fidelidad en distintas configuraciones de HTP.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada `1x3x224x224`):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A8 | 8,48 MB | 1089,77 FPS | 0,918 ms | 0,986145 |
| QCS6490 DragonWing | W8A16 | 8,49 MB | 559,06 FPS | 1,789 ms | 0,996077 |

No se han publicado resultados de benchmarks de precision (top-1/top-5 en ImageNet) en la informacion disponible; las metricas publicadas se limitan a rendimiento y similitud coseno frente a FP32.

## Requisitos de hardware

- VRAM/espacio de ejecucion: los binarios ocupan 8,48 MB (W8A8) y 8,49 MB (W8A16); el consumo de memoria en la NPU no esta detallado en la informacion disponible.
- Hardware objetivo: NPU Qualcomm Hexagon HTP v68, validado en QCS6490 DragonWing.
- No cabe ni esta pensado para GPU de consumo (RTX 4090, etc.); los binarios QNN son especificos de Hexagon y no se ejecutan en CUDA.
- Opciones de despliegue: `onnxruntime` con `onnxruntime-qnn` (backend QNN). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: 0,918 ms y 1089,77 FPS en W8A8; 1,789 ms y 559,06 FPS en W8A16, segun las mediciones del autor en QCS6490.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con otros modelos en la informacion proporcionada. Como referencia estructural, el modelo base es torchvision RegNetX-800MF, y el paquete se posiciona frente a otras exportaciones QNN de clasificadores ligeros (por ejemplo, MobileNet o ResNet cuantizados para Hexagon), pero no hay datos de rendimiento de esos alternativas en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| regnet-x-008-QC (W8A8/W8A16) | no disponible | no aplica | 1089,77 / 559,06 FPS en QCS6490 | BSD-3-Clause | Hugging Face (Xylolabs) |
| Alternativas QNN de clasificacion ligera | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo exclusivamente de clasificacion de imagenes: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingues.
- Entrada fija `1x3x224x224`: no admite resoluciones arbitrarias sin preprocesado adicional.
- Los binarios QNN estan ligados a la NPU Hexagon (HTP v68); no son portables a GPU, CPU generica ni otras versiones de HTP sin recompilacion.
- La variante W8A8 pierde fidelidad numerica frente a FP32 (coseno 0,986145), lo que puede afectar a la precision de clasificacion en casos limite; W8A16 mejora la fidelidad (0,996077) a costa de aproximadamente la mitad de throughput.
- No se publican metricas de precision top-1/top-5, por lo que no se puede evaluar el impacto real de la cuantizacion en la exactitud del clasificador.
- Licencia BSD-3-Clause permisiva, con NOTICE incluido; permite uso comercial con atribucion, pero el proyecto es comunitario e independiente y no cuenta con respaldo de Qualcomm.
- El repositorio figura con 0 descargas y 0 likes, y el tamano reportado es 0,0 GB, lo que sugiere un paquete muy reciente y sin validacion externa; conviene verificar la integridad de los binarios antes de usarlos en produccion.
- Riesgo de sesgos heredados del modelo base entrenado en ImageNet-1K (sesgos de representacion de clases y dominio), no documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/regnet-x-008-QC
- Modelo base torchvision RegNetX-800MF: https://pytorch.org/vision/stable/models/regnet.html
- Repositorio de referencia del autor (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de benchmarks mencionada en la model card: BENCHMARKS.md (en el propio repositorio de Hugging Face)
- Script de evaluacion incluido: `run_edge_vision_qc.py` (en el propio repositorio de Hugging Face)
- Archivo de evaluacion incluido: `regnet_x_800mf_eval.npz` (en el propio repositorio de Hugging Face)
