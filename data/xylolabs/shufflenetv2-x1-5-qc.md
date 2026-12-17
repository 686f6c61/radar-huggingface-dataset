# Xylolabs/ShuffleNetV2-x1.5-QC

## Resumen

ShuffleNetV2-x1.5-QC es un paquete de binarios de contexto QNN cuantizados del modelo de clasificación de imágenes ShuffleNetV2 x1.5 de torchvision, compilados específicamente para la NPU Hexagon de Qualcomm. Lo publica el usuario Xylolabs en Hugging Face como proyecto comunitario independiente, sin afiliación con Qualcomm. El modelo original resuelve clasificación de imágenes sobre ImageNet-1K con entradas de 224x224 píxeles, y esta versión lo adapta para ejecución en hardware edge mediante ONNX Runtime con el execution provider QNN.

La relevancia de esta ficha es acotada: se trata de un artefacto de despliegue para un chip concreto (Hexagon HTP v68, medido en un QCS6490 DragonWing) más que de un modelo novedoso. Incluye dos variantes de cuantización, W8A8 y W8A16, con métricas de rendimiento publicadas por el autor. El repositorio no contiene pesos en formato safetensors ni GGUF, sino binarios de contexto QNN en formato ONNX, y el tamaño declarado del repo es de 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ShuffleNetV2 x1.5 (CNN con channel split y channel shuffle, de torchvision) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 1x3x224x224) |
| Tipos de cuantizacion | W8A8 (pesos y activaciones de 8 bits) y W8A16 (pesos de 8 bits, activaciones de 16 bits) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente de texto) |
| Licencia | BSD-3-Clause (heredada de torchvision ShuffleNetV2 x1.5) |
| Formato de pesos | Binarios de contexto QNN en formato ONNX (`.onnx`), ejecutados con onnxruntime-qnn |

## Arquitectura y entrenamiento

La arquitectura subyacente es ShuffleNetV2 en su variante de ancho x1.5, una red convolucional ligera diseñada para eficiencia computacional en dispositivos con recursos limitados. ShuffleNetV2 introduce el bloque con channel split, concatenación y channel shuffle, y se entrena originalmente sobre ImageNet-1K para clasificación en 1000 clases. El autor no documenta en la model card ningún reentrenamiento ni ajuste fino: los binarios son conversiones cuantizadas del modelo de torchvision.

El proceso de conversión genera dos builds de contexto QNN compilados para el Hexagon Tensor Processor v68 en modo `burst`. La cuantización W8A8 reduce tanto pesos como activaciones a 8 bits, mientras que W8A16 mantiene las activaciones en 16 bits para preservar más precisión numérica a costa de rendimiento. No se documentan detalles sobre el método de calibración, el dataset de calibración ni el pipeline de conversión más allá de las referencias a los scripts incluidos en el repositorio.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1K con entrada fija de 1x3x224x224 píxeles.
- Ejecución acelerada en NPU Hexagon de Qualcomm mediante ONNX Runtime con el execution provider QNN.
- Dos modos de precisión intercambiables: W8A8 para máximo throughput y W8A16 para mayor fidelidad numérica respecto al modelo FP32.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en tiempo real en dispositivos edge con SoC Qualcomm: el modelo alcanza 703.50 FPS en W8A8 sobre un QCS6490, lo que permite procesar flujos de vídeo a alta cadencia en cámaras inteligentes o sistemas de inspección industrial sin depender de la nube.
- Inspección visual en línea de producción: con latencia mediana de 1.421 ms en W8A8, el modelo puede clasificar piezas en cintas transportadoras a velocidad industrial, integrado en un pipeline de control de calidad que descarta o etiqueta automáticamente.
- Clasificación de imágenes en robótica móvil y drones: al ejecutarse en la NPU Hexagon de bajo consumo, es adecuado para vehículos autónomos ligeros que necesitan reconocimiento de escenas o categorización de objetos con presupuesto energético restringido.
- Preprocesado y filtrado en pasarelas IoT: el modelo puede actuar como primera etapa de filtrado en dispositivos que envían a la nube solo las imágenes relevantes, reduciendo ancho de banda y coste de transmisión.
- Aplicaciones de visión en wearables y dispositivos de realidad aumentada con SoC Qualcomm: la variante W8A16, con cosine de 0.992702 frente a FP32, ofrece un compromiso de precisión adecuado para tareas donde la exactitud importa más que el throughput.
- Prototipado y evaluación de despliegues QNN: el repositorio incluye un script `run_edge_vision_qc.py` y un archivo `shufflenet_v2_x1_5_eval.npz`, útiles para validar el rendimiento de la NPU Hexagon antes de portar modelos propios a producción.

## Benchmarks y rendimiento

Medidos por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada 1x3x224x224):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Cosine vs FP32 |
|---|---|---:|---:|---:|---:|
| QCS6490 DragonWing | W8A8 | 4.73 MB | 703.50 FPS | 1.421 ms | 0.979935 |
| QCS6490 DragonWing | W8A16 | 4.75 MB | 450.44 FPS | 2.220 ms | 0.992702 |

No se han publicado en la información disponible resultados de benchmarks de precisión top-1 o top-5 sobre ImageNet-1K, ni comparativas con otros modelos.

## Requisitos de hardware

- Hardware objetivo: NPU Hexagon HTP v68 de Qualcomm, validado en el SoC QCS6490 DragonWing. No se documenta compatibilidad con otras versiones de Hexagon ni con GPUs o CPUs genéricas.
- VRAM: no aplica; el modelo se ejecuta en la NPU Hexagon, no en GPU. El tamaño de cada binario es de aproximadamente 4.73 MB (W8A8) y 4.75 MB (W8A16).
- GPU recomendadas: no disponible; el artefacto está compilado específicamente para QNN y no se ha validado en A100, H100, RTX 4090 ni otras GPU.
- Cabe en hardware edge: sí, en SoCs Qualcomm con Hexagon HTP v68 como el QCS6490; no se indica compatibilidad con GPUs de consumo.
- Opciones de despliegue: ONNX Runtime con el execution provider `onnxruntime-qnn`, según el comando de uso de la model card (`pip install onnxruntime onnxruntime-qnn numpy huggingface-hub`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 1.421 ms y 703.50 FPS en W8A8; 2.220 ms y 450.44 FPS en W8A16, medidos en QCS6490 DragonWing en modo `burst`.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con otros modelos. Como referencia estructural, el modelo original ShuffleNetV2 x1.5 de torchvision es la alternativa directa en FP32 para CPU/GPU, y existirían otras variantes cuantizadas de clasificadores ligeros para edge, pero no se dispone de datos de rendimiento de esas alternativas en la información proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShuffleNetV2-x1.5-QC (W8A8) | no disponible | no aplica | 703.50 FPS en QCS6490 | BSD-3-Clause | Hugging Face |
| ShuffleNetV2-x1.5-QC (W8A16) | no disponible | no aplica | 450.44 FPS en QCS6490 | BSD-3-Clause | Hugging Face |
| ShuffleNetV2 x1.5 (torchvision, FP32) | no disponible | no aplica | no disponible | BSD-3-Clause | PyTorch Hub / torchvision |

## Limitaciones y advertencias

- El artefacto está compilado exclusivamente para Hexagon HTP v68; no funcionará en otras versiones de Hexagon ni en hardware sin NPU Qualcomm compatible.
- No se han publicado métricas de precisión top-1 o top-5 sobre ImageNet-1K; la única referencia de fidelidad es el cosine similarity frente a FP32 (0.979935 en W8A8 y 0.992702 en W8A16), que no equivale directamente a exactitud de clasificación.
- La cuantización W8A8 introduce una pérdida de fidelidad numérica mayor que W8A16; en aplicaciones sensibles a la precisión conviene evaluar ambas variantes sobre el dataset propio.
- El modelo está limitado a clasificación de imágenes con entrada fija de 224x224; no admite otras resoluciones sin recompilación.
- Riesgo de sesgo heredado del entrenamiento original en ImageNet-1K, no documentado por el autor.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en clases poco representadas o dominios fuera de distribución.
- La licencia BSD-3-Clause permite uso comercial con atribución; debe consultarse el archivo NOTICE del repositorio para los términos completos.
- El proyecto es comunitario e independiente, sin afiliación, respaldo ni patrocinio de Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño declarado es de 0.0 GB, lo que sugiere que los binarios pueden no estar presentes o que el repo está vacío; conviene verificar antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/ShuffleNetV2-x1.5-QC
- Modelo original ShuffleNetV2 x1.5 (torchvision): https://pytorch.org/vision/stable/models/shufflenetv2.html
- Repositorio de assets referenciado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de ONNX Runtime QNN execution provider: no disponible en la información proporcionada.
