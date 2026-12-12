# Younicorn/yolo26x-pose-ONNX

## Resumen

yolo26x-pose-ONNX es una conversión a formato ONNX del modelo de estimación de pose yolo26x-pose, publicado por el usuario Younicorn. El repositorio empaqueta el grafo en dos precisiones (fp16 e yd-q8mf16) junto con los pesos externos en ficheros `*.onnx_data`, de forma que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlo directamente sin necesidad de exportar el modelo original en PyTorch.

El modelo subyacente es un detector de puntos clave (keypoints) de la familia YOLO, en su variante "x" de mayor tamaño, orientado a tareas de pose estimation sobre imágenes. La conversión mantiene la fidelidad respecto al grafo float32 de referencia, según las mediciones del autor en una RTX 4070 Ti con ONNX Runtime 1.29.

La relevancia de esta ficha es acotada: se trata de un artefacto de despliegue (conversión ONNX cuantizada) y no de un modelo de lenguaje ni de un modelo fundacional con benchmarks publicados. No hay información sobre arquitectura interna, datos de entrenamiento ni resultados en tareas de NLP, por lo que muchos campos de esta ficha quedan marcados como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de vision para estimacion de pose, familia YOLO; grafo ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | fp16 (float16 pesos y computo) y yd-q8mf16 (Youni Dynamic, 8,4 bits de media, computo float16) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo original yolo26x-pose más allá de su pertenencia a la familia YOLO para estimación de pose. El repositorio no documenta el número de capas, el backbone, el mecanismo de detección de keypoints ni el esquema de entrenamiento (número de tokens o imágenes, composición del dataset, si hubo RLHF o DPO, etc.). Toda esa información se marca como no disponible.

La innovación técnica documentada se limita al proceso de conversión y cuantización: el autor genera dos grafos ONNX a partir de un grafo float32 de referencia (no publicado) y elimina las variantes que perdían calidad. La variante `yd-q8mf16` aplica una cuantización dinámica propietaria ("Youni Dynamic") que promedia 8,4 bits y mantiene el cómputo en float16, lo que permite ejecución en GPU, CPU y wasm (WebGPU cuando no hay MatMul a 8 bits).

## Capacidades

- Estimación de pose sobre imágenes: detección de puntos clave (keypoints) de personas, según la métrica coco-pose citada en la model card.
- Ejecución en múltiples backends mediante ONNX Runtime: Python, C++, C#, transformers.js.
- Ejecución en GPU (CUDA) y en WebGPU para las precisiones indicadas.
- Ejecución en CPU y wasm para la variante `yd-q8mf16`.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, multilingüismo ni modos de pensamiento.

## Casos de uso

- Análisis de pose en aplicaciones de fitness: el grafo ONNX puede integrarse en un pipeline de visión por computador para estimar keypoints de personas en tiempo real (33,8–34,9 items/s en RTX 4070 Ti), adecuado para contar repeticiones o corregir postura.
- Control de calidad en vídeo industrial: detección de posturas de operarios para verificar ergonomía o seguridad, desplegando el modelo con ONNX Runtime en el servidor.
- Aplicaciones web interactivas: la variante `yd-q8mf16` puede ejecutarse en wasm/WebGPU en el navegador, lo que permite estimación de pose en el cliente sin backend dedicado.
- Sistemas de captura de movimiento de bajo coste: uso del grafo fp16 en GPU consumer para extraer esqueletos a partir de vídeo y alimentar animación o análisis biomecánico.
- Prototipado rápido en C++ o C#: al ser un grafo ONNX estándar con pesos externos, se puede cargar desde aplicaciones nativas sin dependencia de PyTorch.
- Investigación en visión por computador: servir como baseline cuantizado para comparar fidelidad y velocidad frente al modelo original en float32.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son mediciones de fidelidad y velocidad del propio autor, no benchmarks estándar de pose estimation:

| Precision | Tamano | Ejecuta en | Calidad (fidelidad a float32) | Velocidad | VRAM |
|---|---|---|---|---|---|
| fp16 | 117 MB | GPU, WebGPU | 100,00 % (coco-pose) | 33,8 items/s | 633 MB |
| yd-q8mf16 | 61 MB | GPU, CPU, wasm | 99,94 % (coco-pose) | 34,9 items/s | 461 MB |

No se han publicado resultados de benchmarks estándar (mAP en coco-pose, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 633 MB para `fp16` y 461 MB para `yd-q8mf16`, medidos en una RTX 4070 Ti (12 GB) con ONNX Runtime 1.29.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; el autor midió en RTX 4070 Ti. Para `fp16` también se indica WebGPU.
- Cabe en GPU consumer: sí, con un consumo de VRAM inferior a 1 GB en ambas precisiones.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js; CPU y wasm para `yd-q8mf16`.
- Latencia y throughput: 33,8 items/s (`fp16`) y 34,9 items/s (`yd-q8mf16`) en RTX 4070 Ti; no se documentan latencias por item ni mediciones en otras GPU.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos comparables ni datos de rendimiento del modelo original yolo26x-pose en float32 (no publicado) que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La licencia AGPL-3.0 es copyleft fuerte: el uso comercial o la distribución de software que incorpore el modelo puede obligar a liberar el código fuente bajo la misma licencia. Revisar antes de integrar en producción.
- El repositorio no documenta la arquitectura, el entrenamiento ni los datos del modelo original; no se puede auditar su procedencia a partir de esta ficha.
- Solo se publican dos precisiones; las variantes que perdían calidad fueron eliminadas y el grafo float32 de referencia no está disponible, lo que limita la reproducibilidad.
- No hay benchmarks estándar de pose estimation (mAP, etc.) publicados; las cifras de "fidelidad" miden similitud con float32, no precisión de la tarea.
- El modelo es de visión (keypoints) y no cubre tareas de texto, razonamiento, código ni agentes; no debe evaluarse con métricas de LLM.
- Riesgo de sesgos y alucinaciones en el sentido de detección de keypoints: no hay información sobre el dataset de entrenamiento ni sobre sesgos demográficos o de dominio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26x-pose-ONNX
- Modelo original (referencia en la model card): https://github.com/ultralytics/assets/releases/latest/download/yolo26x-pose.pt
- Repositorio de assets de Ultralytics: https://github.com/ultralytics/assets/releases
