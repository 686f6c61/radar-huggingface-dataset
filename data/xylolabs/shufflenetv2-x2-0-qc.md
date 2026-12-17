# Xylolabs/ShuffleNetV2-x2.0-QC

## Resumen

ShuffleNetV2-x2.0-QC es un paquete de binarios de contexto QNN cuantizados de ShuffleNetV2 x2.0 de torchvision, preparados para ejecutarse sobre la NPU Hexagon de Qualcomm mediante ONNX Runtime con el proveedor QNN. El modelo original es una red convolucional ligera de clasificación de imágenes entrenada sobre ImageNet-1K con entradas de 1x3x224x224, y esta versión la empaqueta en formatos W8A8 y W8A16 listos para despliegue en hardware Qualcomm.

Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Qualcomm, bajo licencia BSD-3-Clause heredada de torchvision. Su relevancia radica en que ofrece artefactos ya compilados y verificados para Hexagon HTP v68, con métricas de rendimiento medidas sobre un QCS6490 DragonWing: hasta 457,97 FPS en W8A8 y 248,55 FPS en W8A16, con fidelidad numérica frente a FP32 de 0,975538 y 0,994256 de similitud coseno respectivamente.

El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta, lo que indica un artefacto muy reciente y de nicho orientado a visión embebida en dispositivos con NPU Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ShuffleNetV2 x2.0 (CNN ligera con channel split y channel shuffle) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes, entrada 1x3x224x224) |
| Tipos de cuantizacion | W8A8 y W8A16 (binarios de contexto QNN) |
| Idiomas soportados | no disponible (modelo de visión, sin componente textual) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX de contexto QNN (`.onnx` para onnxruntime-qnn) |

## Arquitectura y entrenamiento

La red base es ShuffleNetV2 x2.0 de torchvision, una CNN diseñada para eficiencia computacional que emplea channel split, channel shuffle y convoluciones 1x1 para reducir el coste de acceso a memoria. La variante x2.0 escala el ancho de los canales respecto a la versión x1.0. El modelo está entrenado para clasificación de imágenes sobre ImageNet-1K con entradas de 224x224 píxeles y tres canales.

Sobre esa red, Xylolabs genera binarios de contexto QNN cuantizados en dos configuraciones: W8A8 (pesos y activaciones en 8 bits) y W8A16 (pesos en 8 bits, activaciones en 16 bits). Los binarios están compilados para Hexagon HTP v68 en modo `burst`, lo que implica que la compilación está especializada para esa generación de NPU. No se detallan en la información disponible los datos de entrenamiento originales, el número de tokens (no aplica) ni si hubo ajuste posterior; se asume que se parte de los pesos preentrenados de torchvision sin reentrenamiento.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1K con entradas de 1x3x224x224.
- Inferencia acelerada en NPU Hexagon mediante ONNX Runtime con el proveedor QNN (`onnxruntime-qnn`).
- Dos modos de precisión: W8A8 para máxima velocidad y W8A16 para mayor fidelidad numérica frente a FP32.
- Ejecución en modo `burst` sobre HTP v68, orientada a throughput alto en dispositivos embebidos.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo puramente de visión.
- No incluye modo thinking, visión generativa, audio ni otras modalidades.

## Casos de uso

- Clasificación de imágenes en tiempo real en dispositivos con NPU Qualcomm: el modelo procesa fotogramas de 224x224 a más de 450 FPS en W8A8 sobre QCS6490, lo que permite pipelines de vídeo a alta cadencia sin saturar la CPU.
- Visión embebida en cámaras inteligentes: al ejecutarse en la NPU Hexagon, libera la CPU para otras tareas del sistema y reduce el consumo energético en dispositivos alimentados por batería.
- Preprocesado y filtrado en edge: clasificar rápidamente imágenes capturadas en el dispositivo para decidir si se envían a la nube o se descartan, reduciendo el ancho de banda.
- Automatización industrial con inspección visual: usar la salida de 1.000 clases como base para detectar categorías de producto o defectos en cadenas de montaje con latencias de milisegundos (2,184 ms en W8A8).
- Prototipado de aplicaciones de visión en robótica: integrar el binario en un pipeline ONNX Runtime para tareas de reconocimiento de objetos en robots con SoC Qualcomm.
- Evaluación de cuantización en producción: comparar W8A8 y W8A16 en el dispositivo real usando las métricas de similitud coseno frente a FP32 (0,975538 y 0,994256) para elegir el equilibrio entre velocidad y precisión.
- Benchmarking de NPU: emplear el modelo como referencia reproducible para medir el rendimiento de HTP v68 en modo burst con el script `run_edge_vision_qc.py`.

## Benchmarks y rendimiento

Medidos sobre QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada 1x3x224x224):

| Hardware | Precision | Binary | Throughput | Median latency | Cosine vs FP32 |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A8 | 9.16 MB | 457.97 FPS | 2.184 ms | 0.975538 |
| QCS6490 DragonWing | W8A16 | 9.27 MB | 248.55 FPS | 4.023 ms | 0.994256 |

No se han publicado resultados de benchmarks de precisión top-1/top-5 sobre ImageNet en la información disponible; solo se reportan throughput, latencia y similitud coseno frente a FP32.

## Requisitos de hardware

- VRAM/almacenamiento: los binarios ocupan 9,16 MB (W8A8) y 9,27 MB (W8A16), por lo que caben en cualquier dispositivo embebido con NPU Qualcomm.
- GPU/NPU recomendada: Qualcomm Hexagon HTP v68 (probado en QCS6490 DragonWing). No se garantiza compatibilidad con otras generaciones de HTP sin recompilación.
- No está pensado para GPU de consumo (RTX 4090, etc.) ni para aceleradores NVIDIA/AMD; el formato es específico de QNN.
- Opciones de despliegue: ONNX Runtime con el proveedor QNN (`onnxruntime-qnn`), usando el script `run_edge_vision_qc.py` incluido en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 2,184 ms de latencia mediana y 457,97 FPS en W8A8; 4,023 ms y 248,55 FPS en W8A16, sobre el hardware citado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShuffleNetV2-x2.0-QC (este) | no disponible | 1x3x224x224 | 457,97 FPS W8A8 / 248,55 FPS W8A16 en QCS6490 | BSD-3-Clause | Hugging Face, binarios QNN |
| ShuffleNetV2 x2.0 (torchvision, FP32) | no disponible | 1x3x224x224 | no disponible en esta ficha | BSD-3-Clause | torchvision |
| Otras CNN ligeras (MobileNetV2, EfficientNet-Lite) | no disponible | 224x224 típico | no disponible | variable | variable |

No se dispone de datos comparativos de rendimiento frente a otras CNN ligeras en el mismo hardware en la información proporcionada. La comparativa relevante es frente al modelo torchvision original en FP32, del que este paquete es una versión cuantizada y compilada para NPU.

## Limitaciones y advertencias

- Específico de hardware: los binarios están compilados para Hexagon HTP v68 en modo `burst`; no funcionarán en otras NPU o GPU sin recompilación.
- Solo clasificación de imágenes en ImageNet-1K; no sirve para detección, segmentación, generación ni tareas de lenguaje.
- La cuantización W8A8 reduce la fidelidad numérica (coseno 0,975538 frente a FP32), lo que puede degradar la precisión top-1 en clases difíciles; W8A16 mitiga esto a costa de menor throughput.
- No se reportan métricas de precisión top-1/top-5 en la información disponible, por lo que no se puede cuantificar la pérdida real de exactitud.
- Licencia BSD-3-Clause: permite uso comercial con atribución y conservación del aviso de copyright; revisar `NOTICE` para obligaciones concretas.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Sin descargas ni likes registrados en el momento de la consulta; madurez y soporte comunitario limitados.
- No se especifican sesgos del modelo base de torchvision en la información disponible; al ser un clasificador ImageNet, hereda los sesgos de dicho dataset.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/ShuffleNetV2-x2.0-QC
- Modelo base torchvision ShuffleNetV2: https://pytorch.org/vision/stable/models/shufflenetv2.html
- Repositorio de assets referenciado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: `BENCHMARKS.md` en el repositorio de Hugging Face
- Aviso de licencia: `NOTICE` en el repositorio de Hugging Face
- Script de ejecución: `run_edge_vision_qc.py` en el repositorio de Hugging Face
