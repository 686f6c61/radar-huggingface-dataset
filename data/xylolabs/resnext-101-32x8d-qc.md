# Xylolabs/ResNeXt-101-32x8d-QC

## Resumen

ResNeXt-101-32x8d-QC es una conversión cuantizada del modelo de clasificación de imágenes ResNeXt-101 32x8d de torchvision, empaquetada como context binaries de QNN para ejecutarse en la NPU Hexagon de Qualcomm. Lo publica Xylolabs y está orientado a inferencia en el borde (edge), no a servidores, con entradas fijas de 1x3x224x224 para clasificación sobre ImageNet-1K.

El paquete incluye dos variantes de precisión, W8A8 y W8A16, distribuidas en formato ONNX para el runtime onnxruntime-qnn. El modelo original es una CNN ResNeXt con 101 capas, cardinalidad 32 y anchura de 8, y aquí se ofrece ya compilada para el Hexagon Tensor Processor (HTP v68), de modo que el desarrollador no necesita compilar el grafo a QNN por su cuenta.

Su relevancia radica en que permite desplegar un clasificador de imágenes de gama alta (ResNeXt-101) en hardware Qualcomm de bajo consumo con latencias de milisegundos de un dígito, algo útil para visión en dispositivos móviles, cámaras inteligentes y sistemas embebidos con NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNeXt-101 32x8d (CNN, torchvision) |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 1x3x224x224) |
| Tipos de cuantizacion | W8A8 y W8A16 (context binaries QNN) |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX (context binaries QNN para Hexagon HTP v68) |

## Arquitectura y entrenamiento

Se trata de una red convolucional ResNeXt-101 con 32 grupos (cardinalidad 32) y anchura de 8, la variante 32x8d de torchvision entrenada sobre ImageNet-1K. No hay detalles en la información proporcionada sobre el proceso de entrenamiento original ni sobre datos adicionales; el trabajo de Xylolabs consiste en la cuantizacion y compilacion a QNN, no en el entrenamiento.

La innovación técnica relevante es el empaquetado como context binaries QNN para el Hexagon Tensor Processor v68, con dos configuraciones de precisión: W8A8 (pesos y activaciones en 8 bits, máxima velocidad) y W8A16 (pesos en 8 bits y activaciones en 16 bits, mayor fidelidad numérica). Según los datos del autor, W8A8 alcanza 115,88 FPS con latencia mediana de 8,630 ms y similitud coseno de 0,993022 frente a FP32, mientras que W8A16 baja a 70,44 FPS y 14,197 ms pero sube la coseno a 0,998082.

## Capacidades

- Clasificación de imágenes sobre ImageNet-1K con entrada fija de 1x3x224x224.
- Inferencia acelerada en NPU Hexagon (HTP v68) mediante onnxruntime-qnn.
- Dos niveles de precisión intercambiables (W8A8 para throughput, W8A16 para fidelidad).
- Ejecución en el borde con latencias de un dígito en milisegundos.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un clasificador de visión).
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en dispositivos móviles con NPU Qualcomm: el modelo se ejecuta como context binary QNN en el Hexagon HTP v68 y ofrece hasta 115,88 FPS en W8A8, adecuado para previsualización de cámara en tiempo real.
- Cámaras inteligentes y vigilancia en el borde: con 8,630 ms de latencia mediana en W8A8, permite procesar flujos de vídeo a más de 100 fotogramas por segundo sin depender de la nube.
- Sistemas embebidos con QCS6490 DragonWing: el binario está medido específicamente en esa plataforma, por lo que es una opción directa para productos basados en ese SoC.
- Filtrado y etiquetado automático de imágenes en dispositivos IoT: útil para preclasificar contenido antes de enviarlo a un servidor, reduciendo ancho de banda.
- Aplicaciones de realidad aumentada o robótica de bajo consumo: la inferencia local en NPU libera CPU y GPU para otras tareas del pipeline.
- Prototipado rápido con onnxruntime-qnn: el script run_edge_vision_qc.py incluido permite evaluar el modelo con un archivo NPZ de evaluación y medir latencias en 100 iteraciones.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo burst, entrada 1x3x224x224):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A8 | 90,91 MB | 115,88 FPS | 8,630 ms | 0,993022 |
| QCS6490 DragonWing | W8A16 | 91,00 MB | 70,44 FPS | 14,197 ms | 0,998082 |

No se han publicado resultados de benchmarks de precisión (top-1/top-5) en la información disponible; solo se ofrecen métricas de throughput, latencia y similitud coseno frente a FP32.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (medido en QCS6490 DragonWing).
- Tamaño del binario: aproximadamente 91 MB por variante (90,91 MB en W8A8, 91,00 MB en W8A16); el repositorio completo ocupa 0,2 GB.
- No está pensado para GPU de servidor (A100, H100) ni para GPU de consumo (RTX 4090); requiere el runtime onnxruntime-qnn y hardware Qualcomm compatible.
- Despliegue mediante onnxruntime-qnn; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: 8,630 ms / 115,88 FPS en W8A8 y 14,197 ms / 70,44 FPS en W8A16 sobre QCS6490 DragonWing.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| ResNeXt-101-32x8d-QC | no disponible | 1x3x224x224 | BSD-3-Clause | Hugging Face, ONNX QNN |
| ResNeXt-101 32x8d (torchvision, FP32) | no disponible | 1x3x224x224 | BSD-3-Clause | PyTorch/torchvision |
| Otras variantes cuantizadas de ResNeXt para NPU | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de precisión ni de comparativas publicadas frente a otros clasificadores cuantizados en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en clasificación de imágenes; no sirve para texto, código ni tareas generativas.
- Entrada fija de 1x3x224x224; no admite resoluciones variables sin recompilación.
- Depende de hardware Qualcomm Hexagon HTP v68 y del runtime onnxruntime-qnn; no es portable a otras NPU o GPU sin conversión.
- La cuantización W8A8 introduce una pérdida de fidelidad (coseno 0,993022 frente a FP32); para aplicaciones sensibles puede requerirse W8A16 (coseno 0,998082) a costa de menor throughput.
- No se han publicado métricas de precisión (top-1/top-5) en la información disponible, por lo que el impacto real en exactitud debe validarse en el caso de uso concreto.
- Licencia BSD-3-Clause heredada de torchvision; permite uso comercial con atribución, pero debe revisarse el archivo NOTICE.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/ResNeXt-101-32x8d-QC
- Modelo original en torchvision: https://pytorch.org/vision/stable/models/resnext.html
- Repositorio Xylolabs (assets y referencia): https://github.com/XylolabsInc/tensix-bfp-gptq
