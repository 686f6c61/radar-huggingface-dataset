# Xylolabs/convnext-large-224-QC

## Resumen

convnext-large-224-QC es una compilación cuantizada del modelo de clasificación de imágenes facebook/convnext-large-224, empaquetada como binarios de contexto QNN (Qualcomm Neural Network) para ejecutarse sobre la NPU Hexagon de Qualcomm. Lo publica Xylolabs como proyecto comunitario independiente, sin afiliación con Qualcomm, y está pensado para despliegue en dispositivos edge con aceleración Hexagon HTP.

El artefacto es un build estático W8A16 (pesos en 8 bits, activaciones en 16 bits) con entrada fija de 1x3x224x224 píxeles, orientado a la pipeline de clasificación de imágenes de ImageNet-1K. Su interés radica en que permite ejecutar un ConvNeXt-Large en hardware móvil/edge de Qualcomm con una latencia mediana de 60,2 ms y 16,6 FPS en un QCS6490 DragonWing, manteniendo una similitud coseno de 0,998896 frente al modelo FP32 de referencia.

El repositorio ocupa aproximadamente 0,3 GB e incluye el binario de contexto QNN, un fichero de evaluación NPZ y un script de ejecución (`run_edge_vision_qc.py`). La licencia es Apache-2.0, heredada del modelo original de Facebook.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Large (red convolucional modernizada con bloques tipo transformer), variante 224 |
| Parametros totales | no disponible en la informacion proporcionada (el modelo base facebook/convnext-large-224 tiene del orden de 197,9 M, dato no incluido en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, entrada fija 1x3x224x224) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits), build estatico para QNN |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX QNN context binary (`*_w8a16_htpv68_ctx.onnx`), libreria onnxruntime / onnxruntime-qnn |

## Arquitectura y entrenamiento

El modelo subyacente es ConvNeXt-Large-224 de Facebook, una red convolucional pura que adopta decisiones de diseño propias de los transformers (convoluciones 7x7 con kernel grande, normalización LayerNorm, activación GELU, menos capas de normalización y más profundidad). El checkpoint original está entrenado sobre ImageNet-1K para clasificación de 1000 clases con resolución de entrada 224x224.

Esta ficha no incluye información sobre el proceso de cuantización más allá de que se trata de un build estático W8A16 compilado para Hexagon HTP v68 (QCS6490 DragonWing, modo `burst`). No se detallan el dataset de calibración, el método de cuantización (PTQ o QAT) ni hiperparámetros del pipeline. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal, que no aplican a un clasificador de imágenes.

## Capacidades

- Clasificación de imágenes en ImageNet-1K (1000 clases) con entrada fija 1x3x224x224.
- Inferencia acelerada en NPU Qualcomm Hexagon HTP v68 mediante onnxruntime-qnn.
- Ejecución en modo `burst` sobre QCS6490 DragonWing con 16,60 FPS y 60,228 ms de latencia mediana.
- Similitud coseno de 0,998896 frente al modelo FP32 de referencia, indicando degradación numérica mínima.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un clasificador de visión puro).
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la clasificación.

## Casos de uso

- Clasificación de imágenes en dispositivos edge con NPU Qualcomm: el binario QNN se ejecuta directamente sobre Hexagon HTP v68 en un QCS6490, permitiendo clasificar frames a 16,6 FPS sin GPU dedicada ni conexión a la nube, adecuado para cámaras inteligentes y sensores industriales.
- Inspección visual en línea de producción: con 60 ms de latencia mediana por imagen, el modelo puede integrarse en cadenas de control de calidad para detectar defectos en piezas a velocidad de línea, siempre que las clases de interés estén cubiertas por ImageNet-1K o se reentrene el clasificador.
- Clasificación previa en pipelines de visión: usar ConvNeXt-Large como extractor/clasificador rápido antes de modelos más pesados (detección, segmentación) para filtrar frames relevantes y reducir cómputo aguas abajo.
- Prototipado de aplicaciones de visión en robótica móvil: el bajo consumo de la NPU Hexagon y la latencia de 60 ms encajan en drones o robots con QCS6490 que necesitan clasificación continua sin agotar batería.
- Benchmarking y validación de cuantización W8A16: el repositorio incluye un fichero `convnext-large-224_eval.npz` y un script de evaluación que permiten reproducir la comparación coseno frente a FP32, útil para equipos que validan pipelines de cuantización QNN.
- Evaluación de despliegue QNN en modo `burst`: sirve como referencia para medir throughput y latencia reales en QCS6490 DragonWing antes de portar otros modelos de visión al mismo runtime.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada 1x3x224x224):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 | 243,34 MB | 16,60 FPS | 60,228 ms | 0,998896 |

No se han publicado en la información disponible resultados de benchmarks estándar (top-1/top-5 en ImageNet-1K, MMLU, HumanEval u otros) para este artefacto cuantizado.

## Requisitos de hardware

- VRAM/almacenamiento: el binario QNN ocupa 243,34 MB; el repositorio completo ronda 0,3 GB.
- Hardware objetivo: NPU Qualcomm Hexagon HTP v68, probado en QCS6490 DragonWing en modo `burst`.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el artefacto está compilado específicamente para Hexagon y no se distribuye un build para GPU NVIDIA.
- Consumer GPU: no hay build CUDA/ROCm disponible en este repositorio; para ejecutar el modelo base en GPU habría que usar `facebook/convnext-large-224` en PyTorch/ONNX genérico.
- Opciones de despliegue: onnxruntime con el proveedor `onnxruntime-qnn` (paquetes `onnxruntime`, `onnxruntime-qnn`, `numpy`, `huggingface-hub`); el script `run_edge_vision_qc.py` permite lanzar la inferencia con `--ctx-onnx`, `--eval-npz` e `--iters`.
- Latencia y throughput estimados: 60,228 ms y 16,60 FPS en QCS6490 DragonWing con W8A16 y modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| convnext-large-224-QC (este) | no disponible (base ~197,9 M) | 1x3x224x224 | 16,60 FPS / 60,228 ms en QCS6490; coseno 0,998896 vs FP32 | Apache-2.0 | Hugging Face, binario QNN para Hexagon HTP v68 |
| facebook/convnext-large-224 | ~197,9 M | 1x3x224x224 | no disponible en esta ficha (referencia FP32) | Apache-2.0 | Hugging Face, PyTorch/safetensors |
| Otras variantes cuantizadas de ConvNeXt | no disponible | 1x3x224x224 | no disponible | variable | no disponible en la informacion proporcionada |

No se dispone en la información proporcionada de comparativas con alternativas cuantizadas para NPU Hexagon (por ejemplo, versiones INT8 de EfficientNet o MobileNet compiladas para QNN), por lo que la comparación se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del dataset ImageNet-1K y del checkpoint original de Facebook; no se documentan análisis de sesgo en esta ficha.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en clases ambiguas o fuera de la distribución de ImageNet-1K.
- Limitaciones de contexto o idioma: entrada fija 1x3x224x224; no admite resoluciones variables sin recompilar. No hay componente lingüístico, por lo que "idiomas soportados" no aplica.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe conservar el fichero NOTICE y las atribuciones al modelo original de Facebook.
- Caveats para producción: el binario está compilado para Hexagon HTP v68 (QCS6490 DragonWing) en modo `burst`; no es portable a otras versiones de HTP sin recompilación. El proyecto es comunitario e independiente, sin soporte ni respaldo de Qualcomm. No se documentan métricas de precisión top-1/top-5 tras la cuantización, solo similitud coseno frente a FP32. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/convnext-large-224-QC
- Modelo base: https://huggingface.co/facebook/convnext-large-224
- Repositorio de assets referenciado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md dentro del repositorio de Hugging Face
- Licencia y avisos: NOTICE dentro del repositorio de Hugging Face
