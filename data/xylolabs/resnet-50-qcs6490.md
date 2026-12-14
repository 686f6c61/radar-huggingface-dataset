# Xylolabs/ResNet-50-QCS6490

## Resumen

ResNet-50-QCS6490 es un paquete de binarios de contexto QNN precompilados para el acelerador Hexagon HTP v68 de Qualcomm, orientados a ejecutar inferencia de clasificacion de imagenes con ResNet-50 (variante torchvision entrenada sobre ImageNet-1K) directamente en la NPU del SoC QCS6490. Lo publica Xylolabs y se distribuye bajo licencia BSD-3-Clause, con pesos cuantizados a QInt8 simetricos por canal en dos variantes: W8A8 y W8A16.

El modelo resuelve un problema muy concreto de despliegue en el borde: llevar una red convolucional clasica a la NPU Hexagon sin necesidad de compilar el grafo en el dispositivo. Los binarios se ejecutan al 100 % sobre HTP v68 mediante ONNX Runtime QNN (`onnxruntime==1.27.0`, `onnxruntime-qnn==2.9.0`), con el fallback a CPU deshabilitado. El repositorio ocupa aproximadamente 0,1 GB y cada binario pesa unos 25,9 MB.

Su relevancia actual es practica: permite validar latencias y precision de cuantizacion en hardware QCS6490 real (medido sobre una Radxa Dragon Q6A con 12 GB de RAM) sin pasar por el proceso de compilacion QNN, lo que facilita prototipado y benchmarking reproducible en plataformas de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN con bloques residuales, variante torchvision ImageNet-1K) |
| Parametros totales | no disponible (red ResNet-50 estandar de torchvision) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes; entrada fija [1, 3, 224, 224]) |
| Tipos de cuantizacion | QInt8 simetrico por canal; variantes W8A8 y W8A16 |
| Idiomas soportados | no disponible (tarea de vision, sin componente de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | binarios de contexto QNN para Hexagon HTP v68 (consumidos via ONNX Runtime QNN) |
| Entrada | tensor [1, 3, 224, 224] |
| Plataforma objetivo | Qualcomm QCS6490, Hexagon HTP v68 |
| Tamano por binario | W8A8: 25,93 MB; W8A16: 25,96 MB |
| Repositorio | ~0,1 GB |

## Arquitectura y entrenamiento

La red es ResNet-50 en su implementacion de torchvision, entrenada sobre ImageNet-1K para clasificacion de imagenes en 1000 clases. La arquitectura es una CNN con bloques residuales, sin mecanismos de atencion ni componentes generativos. No se ha realizado entrenamiento adicional: el trabajo del autor consiste en calibracion, cuantizacion, compilacion a binarios QNN y empaquetado del runner.

La cuantizacion emplea pesos QInt8 simetricos por canal en dos configuraciones: W8A8 (pesos y activaciones en 8 bits) y W8A16 (pesos en 8 bits, activaciones en 16 bits). Ambas variantes se compilan para ejecutarse integramente en el Hexagon HTP v68 con `session.disable_cpu_ep_fallback=1`, lo que garantiza que no hay particiones del grafo ejecutandose en CPU. La calibracion, cuantizacion, compilacion y empaquetado fueron realizados por Jiyong Youn (Xylolabs Inc.).

## Capacidades

- Clasificacion de imagenes en 1000 clases de ImageNet-1K.
- Inferencia 100 % en NPU Hexagon HTP v68 mediante ONNX Runtime QNN.
- Ejecucion sin fallback a CPU (`session.disable_cpu_ep_fallback=1`).
- Dos perfiles de precision intercambiables: W8A8 (mayor rendimiento) y W8A16 (mayor fidelidad numerica).
- Entrada fija de [1, 3, 224, 224] con normalizacion estandar de ImageNet.
- No soporta generacion de texto, tool calling, agentes, vision generativa, audio ni capacidades multilingues.

## Casos de uso

- Clasificacion de imagenes en tiempo real en dispositivos de borde: el modelo procesa fotogramas a 346,72 FPS en W8A8 con latencia mediana de 2,884 ms sobre QCS6490, adecuado para inspeccion visual en camaras industriales o domoticas.
- Clasificacion de bajo consumo en dispositivos alimentados por bateria: al ejecutarse integramente en la NPU Hexagon, libera la CPU y reduce el consumo frente a inferencia en CPU; el pico de temperatura medido es de 59,0 °C en W8A8 y 61,4 °C en W8A16.
- Validacion de pipelines de cuantizacion: los binarios W8A8 y W8A16 permiten comparar fidelidad numerica (coseno 0,987328 frente a FP32 en W8A8 y 0,995487 en W8A16) y paridad top-1 (15/16 y 16/16 respectivamente) antes de compilar modelos propios.
- Prototipado rapido en plataformas QCS6490: al no requerir compilacion QNN en el dispositivo, se puede integrar en scripts de evaluacion con `run_edge_vision_qcs6490.py` y medir throughput con `--iters 200`.
- Benchmarking reproducible entre NPUs: el repositorio enlaza datos cruzados de NPUs (`npu-benchmarks`), util para comparar QCS6490 con otros aceleradores en tareas de vision.
- Clasificacion en pasarelas IoT o gateways industriales: con 75,5 MB de RSS en el host y binarios de ~26 MB, cabe en dispositivos con recursos limitados de memoria.
- Filtrado previo en pipelines de vision: usar la clasificacion ResNet-50 como etapa de descarte rapido antes de modelos mas costosos, aprovechando la latencia sub-5 ms.

## Benchmarks y rendimiento

Medidos en Radxa Dragon Q6A (Qualcomm QCS6490, Hexagon HTP v68, 12 GB RAM, Radxa OS R2, kernel `6.18.2-3-qcom`, QNN en modo `burst`, 2026-12-14, entrada [1, 3, 224, 224]):

| Precision | Binario | FPS (single) | Latencia mediana | Coseno vs FP32 | Paridad top-1 | RSS host | Temp. pico |
|---|---:|---:|---:|---:|---|---:|---:|
| W8A8 | 25,93 MB | 346,72 | 2,884 ms | 0,987328 | 15/16 vs FP32 | 75,5 MB | 59,0 °C |
| W8A16 | 25,96 MB | 216,66 | 4,615 ms | 0,995487 | 16/16 vs FP32 | 75,5 MB | 61,4 °C |

No se han publicado resultados de benchmarks adicionales (por ejemplo, accuracy top-1/top-5 absoluta sobre ImageNet-1K) en la informacion disponible.

## Requisitos de hardware

- Plataforma objetivo: Qualcomm QCS6490 con Hexagon HTP v68; no esta pensado para GPU de escritorio ni servidor.
- Memoria: los binarios ocupan ~26 MB cada uno; el proceso medido usa 75,5 MB de RSS en el host.
- No cabe en GPU consumer (RTX 4090, etc.) en su forma actual: los binarios son especificos de QNN/HTP v68.
- Despliegue: ONNX Runtime QNN (`onnxruntime==1.27.0`, `onnxruntime-qnn==2.9.0`), Python 3 con `numpy` y `huggingface-hub`; el runner incluido es `run_edge_vision_qcs6490.py`.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput medidos: 2,884 ms / 346,72 FPS en W8A8 y 4,615 ms / 216,66 FPS en W8A16 en el hardware de referencia.
- Modo QNN recomendado en las mediciones: `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ResNet-50-QCS6490 (W8A8) | ResNet-50 estandar | [1, 3, 224, 224] | 346,72 FPS, 2,884 ms en QCS6490 | BSD-3-Clause | Hugging Face (Xylolabs) |
| ResNet-50-QCS6490 (W8A16) | ResNet-50 estandar | [1, 3, 224, 224] | 216,66 FPS, 4,615 ms en QCS6490 | BSD-3-Clause | Hugging Face (Xylolabs) |
| ResNet-50 torchvision (FP32) | ResNet-50 estandar | [1, 3, 224, 224] | no disponible en esta ficha | BSD-3-Clause | PyTorch Hub / torchvision |
| Otras variantes cuantizadas de ResNet-50 para NPU | no disponible | [1, 3, 224, 224] | no disponible | variable | no disponible |

La comparativa con alternativas de la misma categoria en NPU Hexagon no esta disponible en la informacion proporcionada; el autor enlaza un repositorio de datos cruzados de NPUs (`npu-benchmarks`) para comparaciones mas amplias.

## Limitaciones y advertencias

- Especifico de hardware: los binarios solo se ejecutan en Hexagon HTP v68 (QCS6490); no son portables a otras NPUs ni a GPU/CPU sin recompilacion.
- Entrada fija [1, 3, 224, 224]: no admite resoluciones ni lotes distintos sin recompilar el grafo.
- Solo clasificacion de imagenes en ImageNet-1K: no hay generacion de texto, deteccion de objetos, segmentacion ni otras tareas.
- Riesgo de degradacion por cuantizacion: W8A8 pierde 1 de 16 aciertos top-1 frente a FP32 en la medicion del autor; W8A16 mantiene 16/16 pero con menor throughput.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; al heredar el entrenamiento de ImageNet-1K, arrastra los sesgos de ese dataset.
- Licencia BSD-3-Clause: permite uso comercial con atribucion y conservacion del aviso de copyright; revisar `LICENSE` y `NOTICE`.
- Dependencias de version fijas: `onnxruntime==1.27.0` y `onnxruntime-qnn==2.9.0`; otras versiones pueden no ser compatibles con los binarios.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria publica.
- No se proporcionan metricas absolutas de accuracy top-1/top-5 sobre ImageNet-1K en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/ResNet-50-QCS6490
- Benchmarks del autor: BENCHMARKS.md (referenciado en la model card del repositorio)
- Manifest: MANIFEST (referenciado en la model card del repositorio)
- Datos cruzados de NPUs: https://github.com/XylolabsInc/npu-benchmarks
- ResNet-50 torchvision: https://pytorch.org/vision/stable/models/resnet.html
- Repositorio Tensix BFP GPTQ (assets del autor): https://github.com/XylolabsInc/tensix-bfp-gptq
