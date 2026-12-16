# Xylolabs/resnet-101-QC

## Resumen

resnet-101-QC es una recopilación de binarios de contexto QNN cuantizados del modelo ResNet-101 original de Microsoft (clasificación de imágenes sobre ImageNet-1K con entrada de 1x3x224x224), preparados por Xylolabs para ejecutarse sobre la NPU Hexagon de Qualcomm. Incluye dos variantes cuantizadas: W8A8 (pesos y activaciones a 8 bits) y W8A16 (pesos a 8 bits, activaciones a 16 bits), empaquetadas como ficheros ONNX de contexto QNN para el runtime onnxruntime-qnn.

La relevancia de esta ficha radica en que permite desplegar un clasificador de imágenes clásico y bien conocido directamente en hardware de borde con NPU Qualcomm, con latencias del orden de milisegundos. En la plataforma QCS6490 DragonWing (Hexagon HTP v68), la variante W8A8 alcanza 247,75 FPS con una latencia mediana de 4,036 ms, mientras que W8A16 rinde 156,47 FPS con 6,391 ms, manteniendo una fidelidad numérica muy alta frente al modelo FP32 (similitud coseno de 0,998190 y 0,999186 respectivamente).

El repositorio ocupa aproximadamente 0,1 GB y se publica bajo licencia Apache-2.0, heredada del modelo original de Microsoft. No se trata de un modelo de lenguaje sino de un backbone convolucional de visión, por lo que sus capacidades se limitan a clasificación de imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-101 (red neuronal convolucional con conexiones residuales) |
| Parametros totales | no disponible (heredados de microsoft/resnet-101; el repo contiene binarios cuantizados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 1x3x224x224) |
| Tipos de cuantizacion | W8A8 y W8A16 (binarios QNN para Hexagon HTP v68) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX de contexto QNN (`.onnx`) para onnxruntime-qnn; incluye `resnet-101_eval.npz` para evaluación |

## Arquitectura y entrenamiento

El modelo subyacente es ResNet-101, una red convolucional profunda de 101 capas con conexiones residuales, ampliamente utilizada como backbone de clasificación de imágenes. La información proporcionada no detalla el proceso de entrenamiento original (número de tokens, composición del dataset, uso de aumentación o destilación), aunque el pipeline declarado es `image-classification` sobre ImageNet-1K con entrada fija de 1x3x224x224.

La aportación de Xylolabs es la cuantización y el empaquetado en binarios de contexto QNN optimizados para la NPU Hexagon de Qualcomm, con dos configuraciones de precisión. Los binarios se ejecutan bajo el runtime onnxruntime-qnn en modo `burst` sobre HTP v68. El repositorio incluye un script de ejemplo (`run_edge_vision_qc.py`) que permite lanzar inferencia y evaluar contra un fichero `.npz` de referencia.

## Capacidades

- Clasificación de imágenes sobre ImageNet-1K (1.000 clases) con entrada 1x3x224x224.
- Inferencia acelerada en NPU Qualcomm Hexagon mediante binarios de contexto QNN.
- Dos modos de precisión: W8A8 (mayor rendimiento) y W8A16 (mayor fidelidad numérica).
- Ejecución en modo `burst` sobre Hexagon HTP v68.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde con NPU Qualcomm: el modelo puede ejecutarse en plataformas como QCS6490 DragonWing a más de 240 FPS en W8A8, adecuado para cámaras industriales o IoT que requieren clasificación en tiempo real sin depender de la nube.
- Inspección visual en línea de producción: con latencias medianas de ~4 ms en W8A8, es viable procesar fotogramas de cámaras industriales para detectar defectos o categorizar piezas en cadenas de montaje.
- Preprocesado de pipelines de visión en robótica: usar ResNet-101 cuantizado como extractor de características o clasificador previo en un robot con SoC Qualcomm, aprovechando la NPU para liberar la CPU.
- Clasificación de imágenes en dispositivos móviles o wearables: el tamaño reducido de los binarios (~45 MB por variante) y el consumo eficiente de la NPU Hexagon lo hacen apto para aplicaciones de reconocimiento de escenas o productos en dispositivos con batería limitada.
- Evaluación y benchmarking de NPUs Qualcomm: el repositorio incluye un script de evaluación (`run_edge_vision_qc.py`) y un `.npz` de referencia, útil para validar el rendimiento de HTP v68 o comparar configuraciones W8A8 frente a W8A16.
- Clasificación de imágenes en cámaras inteligentes o sistemas de videovigilancia: la variante W8A16 ofrece mayor fidelidad numérica (coseno 0,999186) cuando la precisión de la etiqueta es crítica, a costa de reducir el throughput a ~156 FPS.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada 1x3x224x224):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
| --- | --- | ---: | ---: | ---: | ---: |
| QCS6490 DragonWing | W8A8 | 45,13 MB | 247,75 FPS | 4,036 ms | 0,998190 |
| QCS6490 DragonWing | W8A16 | 45,17 MB | 156,47 FPS | 6,391 ms | 0,999186 |

No se han publicado en la información disponible resultados de benchmarks estándar de clasificación (top-1/top-5 accuracy sobre ImageNet) para estas variantes cuantizadas; solo se reporta la similitud coseno frente al modelo FP32.

## Requisitos de hardware

- NPU Qualcomm Hexagon HTP v68 (probado en QCS6490 DragonWing); otros SoC con Hexagon podrían requerir recompilación del contexto QNN.
- Tamaño de cada binario: ~45,13 MB (W8A8) y ~45,17 MB (W8A16); el repositorio completo ocupa ~0,1 GB.
- No está pensado para GPU de consumo (RTX 4090, etc.) ni para ejecución en CPU convencional: los binarios son específicos de QNN/Hexagon.
- Despliegue mediante `onnxruntime` + `onnxruntime-qnn` (paquetes de Python); no se mencionan soporte en vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de visión).
- Throughput y latencia medidos: 247,75 FPS / 4,036 ms (W8A8) y 156,47 FPS / 6,391 ms (W8A16) en QCS6490 DragonWing.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/resnet-101-QC (W8A8) | no disponible (ResNet-101 base) | no aplica (visión, 224x224) | 247,75 FPS, 4,036 ms, coseno 0,998190 en QCS6490 | Apache-2.0 | Hugging Face (onnxruntime-qnn) |
| Xylolabs/resnet-101-QC (W8A16) | no disponible (ResNet-101 base) | no aplica (visión, 224x224) | 156,47 FPS, 6,391 ms, coseno 0,999186 en QCS6490 | Apache-2.0 | Hugging Face (onnxruntime-qnn) |
| microsoft/resnet-101 (FP32 original) | no disponible en la información | no aplica (visión, 224x224) | no disponible | Apache-2.0 | Hugging Face |

No se dispone en la información proporcionada de comparativas con otras variantes cuantizadas para Hexagon (por ejemplo, de otros autores) ni con backbones alternativos (EfficientNet, MobileNet) en el mismo hardware.

## Limitaciones y advertencias

- Modelo específico de clasificación de imágenes: no sirve para tareas de lenguaje, generación, razonamiento ni agentes.
- Los binarios están compilados para Hexagon HTP v68 (QCS6490 DragonWing); su portabilidad a otras versiones de HTP o SoC no está garantizada y puede requerir recompilación.
- La cuantización W8A8 introduce una pequeña pérdida de fidelidad numérica frente a FP32 (coseno 0,998190); W8A16 es más fiel (0,999186) pero más lento.
- No se reportan métricas de precisión top-1/top-5 sobre ImageNet para las variantes cuantizadas en la información disponible, por lo que la degradación real de exactitud no está cuantificada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un proyecto comunitario sin afiliación con Qualcomm (según el aviso de marcas del propio autor).
- Aunque la licencia es Apache-2.0, conviene revisar el fichero NOTICE del repositorio para obligaciones de atribución.
- No se especifican sesgos del modelo; al ser un clasificador ImageNet-1K hereda los sesgos del dataset original de Microsoft.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/resnet-101-QC
- Modelo base: https://huggingface.co/microsoft/resnet-101
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero de benchmarks: BENCHMARKS.md (referenciado dentro del repositorio de Hugging Face)
- Fichero de licencia/atribución: NOTICE (referenciado dentro del repositorio de Hugging Face)
