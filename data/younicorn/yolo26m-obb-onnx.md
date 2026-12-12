# Younicorn/yolo26m-obb-ONNX

## Resumen

yolo26m-obb-ONNX es una conversión a formato ONNX del modelo YOLO26m-OBB, un detector de objetos orientados (oriented bounding boxes) de la familia Ultralytics YOLO. El repositorio, publicado por el usuario Younicorn, no entrena un modelo nuevo: exporta los grafos ONNX en dos precisiones (fp16 y una cuantización dinámica propietaria denominada yd-q8mf16) a partir del checkpoint oficial `yolo26m-obb.pt` distribuido en las releases de Ultralytics.

La relevancia del artefacto es práctica: permite ejecutar un detector OBB de tamaño medio en cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js), sin depender del ecosistema PyTorch ni de la librería `ultralytics` en inferencia. El modelo está pensado para tareas de visión aérea con cajas orientadas, donde los objetos aparecen rotados respecto a los ejes de la imagen (vehículos, barcos, aviones en ortofotos).

El repositorio ocupa 0,1 GB e incluye pesos externos (`*.onnx_data`) junto a cada grafo. No se documentan parámetros totales, longitud de contexto ni idiomas, ya que se trata de un modelo de visión y no de un modelo de lenguaje. La licencia es AGPL-3.0, heredada del checkpoint original de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos YOLO (familia Ultralytics), cabeza OBB (oriented bounding boxes); topología interna no detallada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | fp16 (float16 en pesos y cómputo); yd-q8mf16 (Youni Dynamic, 8,4 bits de media, cómputo en float16) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo más allá de identificarlo como el checkpoint `yolo26m-obb.pt` de Ultralytics, un detector de la familia YOLO con cabeza de cajas orientadas. No se aportan datos sobre el número de tokens de entrenamiento, composición del dataset, ni si hubo etapas de ajuste fino con RLHF/DPO (no aplicable en un detector de visión). Tampoco se detalla la innovación arquitectónica concreta de la variante "26m" frente a generaciones anteriores.

La contribución técnica del repositorio es la exportación y cuantización: se publican dos grafos ONNX (fp16 y yd-q8mf16) construidos a partir de un grafo float32 de referencia que no se publica. La cuantización yd-q8mf16 es una "Youni Dynamic" de 8,4 bits de media con cómputo en float16, orientada a reducir tamaño y VRAM manteniendo la fidelidad respecto a float32. La model card indica que las variantes que perdían calidad fueron eliminadas y no se listan.

## Capacidades

- Detección de objetos con cajas orientadas (OBB) en imágenes, orientada a escenas aéreas (visión aérea, según la métrica reportada).
- Inferencia en GPU, CPU y wasm mediante ONNX Runtime; en WebGPU para fp16.
- Ejecución multiplataforma desde Python, C++, C#, transformers.js y cualquier programa que cargue grafos ONNX.
- Dos niveles de precisión con compromiso calidad/velocidad/VRAM documentado.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multilingüismo ni modos de pensamiento, por tratarse de un modelo de visión.

## Casos de uso

- Detección de vehículos en ortofotos y imágenes de satélite: el modelo devuelve cajas orientadas, adecuadas para objetos alineados de forma arbitraria respecto a los ejes de la imagen, típico en teledetección.
- Inventario de infraestructuras en imágenes aéreas (barcos en puerto, aviones en pista, camiones en aparcamiento): la cabeza OBB evita el ajuste deficiente de cajas axis-aligned en objetos rotados.
- Procesamiento en el navegador con transformers.js/WebGPU: el grafo fp16 (43 MB) permite ejecutar detección OBB en cliente sin backend, útil para demos o herramientas de inspección visual.
- Despliegue en CPU o entornos wasm: la variante yd-q8mf16 (23 MB) está pensada para ejecutarse en CPU y wasm, lo que facilita integración en servicios sin GPU.
- Integración en pipelines ONNX Runtime en C++/C#: al no requerir PyTorch ni `ultralytics` en inferencia, encaja en aplicaciones de escritorio o servicios .NET.
- Prototipado rápido de tareas OBB: al publicarse todas las precisiones en un mismo repositorio con pesos externos, se puede comparar fp16 frente a cuantizado sin reexportar el modelo.
- Análisis por lotes en GPU de gama media: con 445 MB de VRAM en fp16 y 43,6 items/s medidos en una RTX 4070 Ti, es viable para procesamiento por lotes en hardware consumer.

## Benchmarks y rendimiento

Los únicos datos publicados son mediciones de fidelidad, velocidad y VRAM sobre una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA. La "calidad" reportada es la similitud coseno de las salidas frente al grafo float32 en entradas reales (fidelidad), no una métrica de precisión de detección (mAP).

| Precision | Tamano | Ejecuta en | Calidad (fidelidad a float32) | Velocidad | VRAM |
|---|---|---|---|---|---|
| fp16 | 43 MB | GPU, WebGPU | 99,89 % | 43,6 items/s | 445 MB |
| yd-q8mf16 | 23 MB | GPU, CPU, wasm | 98,87 % | 40,9 items/s | 427 MB |

No se han publicado resultados de benchmarks estándar de detección (mAP, precisión/recall por clase) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 445 MB en fp16 y 427 MB en yd-q8mf16, medidos en una RTX 4070 Ti.
- GPU recomendadas: cualquier GPU con soporte CUDA para ONNX Runtime; la medición de referencia se hizo en RTX 4070 Ti. Para fp16 también se indica WebGPU.
- Cabe en GPU consumer: sí, con un consumo de VRAM inferior a 0,5 GB en ambas precisiones.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, wasm), transformers.js (WebGPU para fp16); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de visión.
- Latencia y throughput: 43,6 items/s en fp16 y 40,9 items/s en yd-q8mf16 sobre RTX 4070 Ti (medias sobre los datasets de medición).

## Comparativa con modelos similares

No se dispone de datos de otros modelos OBB comparables en la información proporcionada (ni parámetros, ni contexto, ni métricas de detección). La comparación con el checkpoint original `yolo26m-obb.pt` en PyTorch tampoco puede cuantificarse porque no se publican sus cifras de velocidad o VRAM en este repositorio.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26m-obb-ONNX (fp16) | no disponible | no aplica | 43,6 items/s, 445 MB VRAM (RTX 4070 Ti) | AGPL-3.0 | Hugging Face |
| yolo26m-obb-ONNX (yd-q8mf16) | no disponible | no aplica | 40,9 items/s, 427 MB VRAM (RTX 4070 Ti) | AGPL-3.0 | Hugging Face |
| Alternativas OBB de la familia YOLO | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia AGPL-3.0 es copyleft fuerte: el uso en servicios en red puede obligar a liberar el código fuente del servicio que lo integra; revisar antes de uso comercial.
- No se publican métricas de precisión de detección (mAP u otras) sobre datasets estándar; la "calidad" reportada es solo fidelidad numérica al grafo float32, no exactitud del detector.
- El grafo float32 de referencia no se publica, por lo que no es posible reproducir las mediciones de fidelidad.
- La cuantización yd-q8mf16 es propietaria ("Youni Dynamic") y no se documenta su algoritmo; la model card advierte que en WebGPU solo es válida cuando ningún MatMul está a 8 bits.
- El modelo está orientado a visión aérea/OBB; su rendimiento en otros dominios (imágenes naturales, objetos no rotados) no está documentado.
- No se detallan sesgos, clases del dataset de entrenamiento ni cobertura geográfica; el checkpoint original de Ultralytics puede tener limitaciones de generalización no recogidas aquí.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de falsos positivos/negativos propios de cualquier detector.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/yolo26m-obb-ONNX
- Checkpoint original (releases de Ultralytics): https://github.com/ultralytics/assets/releases/latest/download/yolo26m-obb.pt
- Repositorio de Ultralytics: https://github.com/ultralytics
- ONNX Runtime: https://onnxruntime.ai/
- transformers.js: https://github.com/huggingface/transformers.js
