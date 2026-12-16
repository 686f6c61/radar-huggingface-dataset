# Xylolabs/regnet-y-032-QC

## Resumen

regnet-y-032-QC es una redistribución cuantizada del modelo de clasificación de imágenes facebook/regnet-y-032 (ImageNet-1K, entrada 1x3x224x224), empaquetada por Xylolabs como context binaries de QNN para la NPU Hexagon de Qualcomm. El modelo original es una red convolucional RegNetY de la familia RegNet, diseñada por Facebook AI Research mediante búsqueda de arquitectura (design space exploration) y entrenada para clasificación de imágenes en 1.000 clases.

La aportación de esta variante no es arquitectónica sino de despliegue: ofrece builds W8A8 y W8A16 compilados para Hexagon HTP v68, ejecutables con onnxruntime-qnn en hardware Qualcomm (probado en QCS6490 DragonWing). Con 23,18 MB en W8A8 alcanza 335,21 FPS y 2,983 ms de latencia mediana en ese SoC, lo que la hace relevante para visión en el borde (edge vision) con requisitos estrictos de latencia y consumo.

El repositorio ocupa 0,1 GB, no tiene descargas ni likes registrados y se publicó en diciembre de 2026. La licencia es Apache-2.0, heredada del modelo base de Facebook.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetY (red convolucional, familia RegNet de Facebook AI Research) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes; entrada 1x3x224x224) |
| Tipos de cuantizacion | W8A8 y W8A16 (context binaries QNN para Hexagon HTP v68) |
| Idiomas soportados | no disponible (tarea de vision, sin componente textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / QNN context binaries (.onnx) para onnxruntime-qnn |

## Arquitectura y entrenamiento

El modelo base facebook/regnet-y-032 pertenece a la familia RegNet, redes convolucionales cuyo espacio de diseño se exploró sistemáticamente para encontrar configuraciones con buen compromiso entre precisión y coste computacional. El sufijo "y" indica que la arquitectura incorpora bloques con conexiones residuales y squeeze-and-excitation (SE), y "032" identifica una configuración concreta dentro de la familia. La entrada es una imagen RGB de 224x224 y la salida es una distribución sobre las 1.000 clases de ImageNet-1K.

No se dispone de datos sobre el número de tokens o imágenes de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste fino posteriores, más allá de la referencia a ImageNet-1K en la model card. La innovación destacable de esta variante es el proceso de cuantización y compilación a context binaries QNN: se generan dos builds (W8A8 y W8A16) optimizados para el Hexagon Tensor Processor v68 en modo burst, con métricas de fidelidad frente al modelo FP32 (cosine similarity de 0,989366 en W8A8 y 0,999035 en W8A16).

## Capacidades

- Clasificación de imágenes en 1.000 clases (ImageNet-1K) con entrada fija de 1x3x224x224.
- Inferencia acelerada en NPU Hexagon de Qualcomm mediante onnxruntime-qnn.
- Dos niveles de precisión cuantizada: W8A8 (mayor throughput) y W8A16 (mayor fidelidad numérica).
- Ejecución en dispositivos de borde con SoC Qualcomm (probado en QCS6490 DragonWing).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de visión puro.
- No dispone de modo de razonamiento ni de capacidades de audio o vídeo.

## Casos de uso

- Inspección visual en línea de producción: el modelo clasifica piezas o productos en cinta transportadora a 335 FPS en W8A8 sobre QCS6490, suficiente para cámaras industriales de alta cadencia con latencia inferior a 3 ms.
- Clasificación de imágenes en cámaras IP o domótica: al ejecutarse en la NPU Hexagon de un SoC Qualcomm, permite procesar fotogramas localmente sin enviar vídeo a la nube, reduciendo consumo y preservando privacidad.
- Filtrado y etiquetado automático de imágenes en dispositivos móviles o wearables: el tamaño de 23 MB y la licencia Apache-2.0 facilitan integrarlo en aplicaciones Android con aceleración QNN.
- Detección previa en pipelines de robótica de bajo consumo: como etapa de clasificación rápida antes de modelos más pesados, aprovechando el throughput de 335 FPS para descartar frames irrelevantes.
- Prototipado de visión en el borde con onnxruntime: el script run_edge_vision_qc.py incluido permite evaluar latencia y fidelidad (cosine vs FP32) con un dataset NPZ, útil para validar despliegues antes de producción.
- Benchmarking de cuantización en NPU: comparar W8A8 frente a W8A16 en el mismo hardware (335,21 FPS vs 207,10 FPS, cosine 0,989366 vs 0,999035) para elegir el compromiso adecuado en una aplicación concreta.
- Clasificación de imágenes en gateways IoT con Qualcomm: escenarios de agricultura, logística o retail donde el dispositivo debe operar sin conexión y con presupuesto energético limitado.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo burst, entrada 1x3x224x224):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Cosine vs FP32 |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A8 | 23,18 MB | 335,21 FPS | 2,983 ms | 0,989366 |
| QCS6490 DragonWing | W8A16 | 23,23 MB | 207,10 FPS | 4,829 ms | 0,999035 |

No se han publicado en la información disponible resultados de precisión top-1/top-5 en ImageNet-1K para esta variante cuantizada ni comparativas con el modelo FP32 original.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explícita; el binario W8A8 ocupa 23,18 MB y el W8A16 23,23 MB, por lo que la huella en memoria es reducida.
- Hardware objetivo: NPU Hexagon HTP v68 de Qualcomm; probado en QCS6490 DragonWing.
- GPU consumer: no aplica; los context binaries QNN están compilados para Hexagon y no para CUDA/ROCm.
- Opciones de despliegue: onnxruntime con el proveedor onnxruntime-qnn (pip install onnxruntime onnxruntime-qnn numpy huggingface-hub); descarga con hf download y ejecución con run_edge_vision_qc.py.
- Latencia y throughput: 2,983 ms y 335,21 FPS en W8A8; 4,829 ms y 207,10 FPS en W8A16 sobre QCS6490 en modo burst.
- No se indican requisitos para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| regnet-y-032-QC (esta ficha) | no disponible | 1x3x224x224 | 335,21 FPS W8A8 / 207,10 FPS W8A16 en QCS6490 | Apache-2.0 | ONNX QNN context binaries en Hugging Face |
| facebook/regnet-y-032 | no disponible | 1x3x224x224 | no disponible en la informacion | Apache-2.0 | Pesos originales en Hugging Face |
| Otras variantes RegNetY cuantizadas | no disponible | 1x3x224x224 | no disponible | variable | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas (por ejemplo, MobileNet o EfficientNet cuantizados para Hexagon) en parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- Modelo específico de clasificación de imágenes: no sirve para generación de texto, razonamiento, código ni tareas multimodales.
- Los context binaries están compilados para Hexagon HTP v68; no son portables a otras NPU, GPU o CPU sin recompilación.
- La cuantización W8A8 reduce la fidelidad numérica (cosine 0,989366 frente a FP32); en aplicaciones sensibles a la precisión puede ser preferible W8A16 (cosine 0,999035) a costa de menor throughput.
- No se han publicado métricas de precisión top-1/top-5 en ImageNet-1K para las versiones cuantizadas en la información disponible, por lo que el impacto real en exactitud debe validarse con el dataset de evaluación.
- Sesgos conocidos: no disponibles en la información proporcionada; al estar entrenado sobre ImageNet-1K, hereda los sesgos de ese dataset.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existen errores de clasificación propios de un modelo de visión.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia y el archivo NOTICE del repositorio.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia comunitaria de validación en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/regnet-y-032-QC
- Modelo base: https://huggingface.co/facebook/regnet-y-032/tree/5f298694c4b0
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: referenciado en la model card dentro del repositorio de Hugging Face (ruta relativa no enlazada explícitamente)
- Script de evaluación: run_edge_vision_qc.py, incluido en el repositorio de Hugging Face
