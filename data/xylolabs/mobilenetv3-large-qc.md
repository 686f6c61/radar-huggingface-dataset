# Xylolabs/MobileNetV3-Large-QC

## Resumen

MobileNetV3-Large-QC es una coleccion de binarios de contexto QNN cuantizados de MobileNetV3-Large, el clasificador de imagenes de torchvision entrenado sobre ImageNet-1K con entradas de 1x3x224x224. Lo publica Xylolabs como proyecto comunitario independiente, sin afiliacion con Qualcomm, y su proposito es ejecutar inferencia de vision por computador directamente sobre la NPU Hexagon de los SoC Qualcomm mediante el backend onnxruntime-qnn.

El modelo no es una arquitectura nueva: es un empaquetado de despliegue del MobileNetV3-Large original, con dos variantes de precision (W8A8 y W8A16) compiladas para Hexagon HTP v68. Su relevancia radica en que ofrece metricas medidas sobre hardware real (QCS6490 DragonWing), alcanzando 825,76 FPS en W8A8 con una latencia mediana de 1,211 ms, lo que lo hace util como referencia para despliegues de clasificacion de imagenes en dispositivos edge con aceleracion NPU.

La licencia es BSD-3-Clause, heredada de torchvision, y el repositorio tiene un tamano practicamente nulo en Hugging Face (los binarios se distribuyen como ficheros de contexto QNN de aproximadamente 8,9 MB cada uno).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3-Large (CNN con bloques invertidos residuales y SE, torchvision) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 1x3x224x224) |
| Tipos de cuantizacion | W8A8 y W8A16 (QNN context binaries para Hexagon HTP v68) |
| Idiomas soportados | no disponible (clasificacion de imagenes ImageNet-1K) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX context binary (QNN), con script de ejecucion en Python |

## Arquitectura y entrenamiento

MobileNetV3-Large es una red neuronal convolucional disenada para eficiencia en dispositivos moviles. Combina bloques residuales invertidos con convoluciones separables en profundidad, modulos de atencion Squeeze-and-Excitation y funciones de activacion h-swish. El modelo original se entreno sobre ImageNet-1K (1000 clases) para clasificacion de imagenes a resolucion 224x224.

Esta publicacion no incluye el proceso de entrenamiento ni los hiperparametros, sino los artefactos de despliegue: binarios de contexto QNN generados para la NPU Hexagon (HTP v68) a partir del modelo de torchvision. Se ofrecen dos variantes de cuantizacion: W8A8 (pesos y activaciones en 8 bits) y W8A16 (pesos en 8 bits, activaciones en 16 bits). La variante W8A16 preserva mejor la fidelidad numerica respecto al modelo FP32 (coseno de 0,996556 frente a 0,975604 en W8A8), a costa de reducir el rendimiento a la mitad.

## Capacidades

- Clasificacion de imagenes en 1000 clases de ImageNet-1K con entradas RGB de 224x224.
- Inferencia acelerada en NPU Qualcomm Hexagon mediante onnxruntime-qnn (backend QNN).
- Ejecucion en modo `burst` sobre HTP v68, con metricas de throughput y latencia medidas.
- Dos perfiles de precision intercambiables (W8A8 rapido y W8A16 mas fiel al FP32).
- Script de evaluacion incluido (`run_edge_vision_qc.py`) que permite medir latencia y precision con un fichero NPZ de evaluacion.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues: es un modelo puramente de vision.

## Casos de uso

- Clasificacion de imagenes en tiempo real en camaras edge: con 825,76 FPS en W8A8 sobre QCS6490, el modelo puede procesar flujos de video a alta cadencia en dispositivos con NPU Hexagon sin saturar la CPU.
- Deteccion previa en pipelines de vision industrial: usar la clasificacion ImageNet como etapa de filtrado rapido para descartar o priorizar imagenes antes de modelos mas costosos.
- Prototipado de aplicaciones de reconocimiento visual en placas DragonWing: el paquete incluye binarios listos para HTP v68 y un script de evaluacion, lo que reduce el tiempo de puesta en marcha.
- Monitorizacion de consumo y latencia en produccion: las metricas publicadas (1,211 ms de latencia mediana en W8A8) permiten dimensionar presupuestos de tiempo por frame en sistemas embebidos.
- Comparacion de precisiones en despliegues reales: permite evaluar el compromiso entre fidelidad (coseno 0,996556 en W8A16) y rendimiento (418,72 FPS) para decidir la variante adecuada.
- Integracion en aplicaciones moviles o IoT con Qualcomm: al usar onnxruntime-qnn, el modelo se puede invocar desde Python en el dispositivo sin recompilar el grafo.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada 1x3x224x224):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---:|---:|---:|---:|
| QCS6490 DragonWing | W8A8 | 8,87 MB | 825,76 FPS | 1,211 ms | 0,975604 |
| QCS6490 DragonWing | W8A16 | 8,91 MB | 418,72 FPS | 2,388 ms | 0,996556 |

No se han publicado resultados de benchmarks de precision top-1/top-5 en la informacion disponible.

## Requisitos de hardware

- NPU Qualcomm Hexagon HTP v68 (medido en QCS6490 DragonWing); otras versiones de HTP no estan verificadas en la informacion disponible.
- VRAM/RAM: no disponible; los binarios ocupan aproximadamente 8,9 MB cada uno.
- No requiere GPU de escritorio (A100, H100, RTX 4090): esta orientado a SoC con NPU Hexagon.
- Despliegue mediante `onnxruntime` y `onnxruntime-qnn`, con dependencias `numpy` y `huggingface-hub`.
- Throughput y latencia medidos: 825,76 FPS / 1,211 ms (W8A8) y 418,72 FPS / 2,388 ms (W8A16) en QCS6490.
- No se mencionan opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI) porque no aplican a un modelo de vision en NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MobileNetV3-Large-QC (esta ficha) | no disponible | 1x3x224x224 | no aplica | BSD-3-Clause | Hugging Face, binarios QNN para HTP v68 |
| MobileNetV3-Large (torchvision, FP32) | no disponible | 1x3x224x224 | no aplica | BSD-3-Clause | torchvision / PyTorch |
| MobileNetV3-Small (torchvision) | no disponible | 1x3x224x224 | no aplica | BSD-3-Clause | torchvision / PyTorch |

No se dispone de datos comparativos de rendimiento frente a otras implementaciones cuantizadas para Hexagon en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especifico para NPU Qualcomm Hexagon HTP v68: no es portable a otras NPU o GPU sin recompilar el grafo QNN.
- Solo clasifica las 1000 clases de ImageNet-1K; no sirve para deteccion, segmentacion ni tareas generativas.
- La variante W8A8 pierde fidelidad numerica respecto a FP32 (coseno 0,975604); para aplicaciones sensibles a la precision conviene W8A16.
- No se han publicado metricas de exactitud top-1/top-5 sobre ImageNet en la informacion disponible.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- El repositorio en Hugging Face muestra 0 descargas y 0 likes, y un tamano de 0,0 GB en la ficha, por lo que la disponibilidad y el mantenimiento a largo plazo no estan garantizados.
- Licencia BSD-3-Clause: permite uso comercial con atribucion y sin endoso; revisar el fichero NOTICE incluido.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MobileNetV3-Large-QC
- MobileNetV3-Large en torchvision: https://pytorch.org/vision/stable/models/mobilenetv3.html
- Repositorio del autor (assets y proyecto tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md (referenciado en la model card del repositorio)
- Aviso legal: NOTICE (referenciado en la model card del repositorio)
