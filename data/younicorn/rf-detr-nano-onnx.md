# Younicorn/rf-detr-nano-ONNX

## Resumen

`rf-detr-nano-ONNX` es la exportación a ONNX de `Roboflow/rf-detr-nano`, un detector de objetos basado en RF-DETR (Real-Time Detection Transformer) en su variante más pequeña. Lo publica el usuario Younicorn como repositorio único con todas las precisiones disponibles (`fp32`, `fp16`, `int16`, `int8` y `q8`), de modo que cualquier runtime compatible con ONNX (ONNX Runtime en Python, C++, C#, WebGPU, WASM o transformers.js) pueda cargar los grafos directamente sin depender de PyTorch.

El interés práctico está en que condensa en 29-108 MB por variante un detector en tiempo real con calidad casi idéntica a la referencia en `fp16` (fidelidad 1.000 frente a `fp32`) y muy cercana en cuantizaciones agresivas (`int8` con 0.941 y `q8` con 0.970). El autor midió velocidad y memoria en una RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29, lo que ofrece cifras reales para planificar despliegues en GPU, CPU, NPU o navegador.

No es un modelo de lenguaje: no genera texto, no tiene ventana de contexto ni soporte multilingüe. Su licencia es Apache 2.0, heredada del modelo base de Roboflow.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-Time Detection Transformer), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica, modelo de visión) |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), int8 (W8A8 estático), q8 (int8 dinámico) |
| Idiomas soportados | no disponible (no aplica, modelo de visión) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tamano del repositorio | 0,6 GB |
| Componentes | grafos separados por componente: `onnx/{component}_{precision}.onnx` |
| Modelo base | `Roboflow/rf-detr-nano` |

## Arquitectura y entrenamiento

RF-DETR es un detector de objetos transformer en tiempo real derivado de la familia DETR, desarrollado por Roboflow. La variante `nano` es el modelo más pequeño de la familia. El repositorio de Younicorn no entrena un modelo nuevo: exporta los pesos del modelo base a grafos ONNX por componente y por precisión, con pesos externos en ficheros `*.onnx_data` adjuntos.

No se dispone de información en la model card sobre el número de parámetros, el dataset de entrenamiento, el número de tokens o imágenes vistas, ni sobre si hubo ajuste fino con RLHF/DPO (no aplica en un detector). Las precisiones disponibles son: `fp16` (55 MB, pesos y cómputo en float16), `fp32` (108 MB, referencia), `int16` (35 MB, activaciones int16 y pesos int8, A16W8), `int8` (35 MB, cuantización estática W8A8) y `q8` (29 MB, cuantización dinámica int8). El autor indica que las variantes que perdían calidad o no aportaban ganancia fueron eliminadas.

## Capacidades

- Detección de objetos en imágenes (bounding boxes y clases) mediante RF-DETR nano.
- Ejecución multiplataforma a través de ONNX Runtime: Python, C++, C#, WebGPU, WASM y transformers.js.
- Soporte de aceleración en GPU (CUDA), CPU, NPU, TensorRT y WebNN según la precisión elegida.
- Variantes de cuantización para entornos con restricciones de memoria o cómputo (`int8`, `q8`, `int16`).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es exclusivamente un modelo de visión por computador.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Detección de objetos en el navegador: la variante `fp16` (55 MB) o `q8` (29 MB) se puede cargar con ONNX Runtime Web o transformers.js vía WebGPU/WASM, permitiendo inferencia local sin servidor en aplicaciones web de análisis de imágenes.
- Vigilancia y videovigilancia en el borde: con `int8` (35 MB, 106 MB de memoria en carga ligera) el modelo cabe en dispositivos con NPU o CPU modesta y procesa fotogramas a 9,6 runs/s en la configuración medida, suficiente para detección en tiempo casi real.
- Automatización industrial y control de calidad: integrado en pipelines C++ o C# mediante ONNX Runtime, detecta defectos o piezas en líneas de producción con latencia baja y sin dependencia de PyTorch.
- Procesamiento por lotes en servidor con GPU: la variante `fp32` o `fp16` alcanza 83-85 runs/s en una RTX 4070 Ti, adecuada para clasificar y localizar objetos en grandes volúmenes de imágenes.
- Aplicaciones móviles o embebidas: el tamaño reducido de `q8` (29 MB) y `int16` (35 MB) permite incluirlo en apps con presupuesto de almacenamiento y memoria ajustado, con fidelidad de 0.970 y 0.994 respectivamente frente a `fp32`.
- Prototipado rápido y evaluación: el repositorio incluye todas las precisiones en un solo lugar, lo que facilita comparar calidad, velocidad y memoria antes de fijar una variante para producción.
- Integración en flujos existentes de Roboflow: al ser exportación directa de `Roboflow/rf-detr-nano`, se puede sustituir la inferencia PyTorch por ONNX Runtime sin reentrenar.

## Benchmarks y rendimiento

Datos medidos por el autor en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad es la similitud coseno de las salidas frente al grafo `fp32` sobre entradas reales (1 = idéntico). La memoria es la del proceso en carga ligera; un lote mayor o el pool de memoria por defecto de ONNX Runtime consumen más. La velocidad corresponde a una ejecución de todos los componentes sobre entradas grabadas.

| Precisión | Tamaño | Ejecuta en | Fidelidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 55 MB | GPU, CPU, WebGPU, WASM | 1.000 | 85,8 runs/s (GPU) | 283 MB |
| `fp32` | 108 MB | GPU, CPU, WebGPU, WASM | referencia | 83,3 runs/s (GPU) | 391 MB |
| `int16` | 35 MB | NPU, CPU, WebNN, WASM | 0.994 | no disponible | no disponible |
| `int8` | 35 MB | NPU, TensorRT, CPU, WebNN, WASM | 0.941 | 9,6 runs/s | 106 MB |
| `q8` | 29 MB | CPU, WASM | 0.970 | 5,9 runs/s | 121 MB |

No se han publicado resultados de benchmarks estándar (COCO mAP, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada en carga ligera: 283 MB (`fp16`), 391 MB (`fp32`), 106 MB (`int8`), 121 MB (`q8`). Para `int16` no se proporciona dato.
- GPU recomendadas: el autor midió en una RTX 4070 Ti (12 GB) con CUDA; no se especifican otras GPU, aunque cualquier GPU con soporte CUDA y ONNX Runtime debería funcionar.
- Cabe en GPU de consumo: sí, con menos de 400 MB de memoria en carga ligera cabe en cualquier GPU consumer moderna (RTX 3060, 4060, 4070, etc.).
- CPU: las variantes `int8`, `q8` e `int16` están pensadas para CPU/WASM/WebNN; el autor midió en un Intel i7-8700K.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, WebGPU, WASM, WebNN), TensorRT (para `int8`), transformers.js.
- Latencia y throughput: 85,8 runs/s en GPU con `fp16`, 83,3 runs/s con `fp32`, 9,6 runs/s con `int8` y 5,9 runs/s con `q8` (estas dos últimas en las condiciones propias de cada precisión, no necesariamente GPU).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia estructural, el propio modelo base `Roboflow/rf-detr-nano` es la alternativa directa en formato PyTorch; las variantes ONNX de este repositorio ofrecen el mismo modelo con cuantizaciones adicionales y ejecución sin PyTorch, pero no hay cifras comparativas publicadas frente a otros detectores (YOLO, DETR, etc.) en la información disponible.

## Limitaciones y advertencias

- Es un modelo de detección de objetos, no un modelo de lenguaje: no genera texto ni responde preguntas.
- No se han publicado datos sobre sesgos, dominios de entrenamiento ni clases detectadas en la información disponible.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe el riesgo habitual de falsos positivos y falsos negativos propios de un detector de objetos.
- Las cuantizaciones `int8` (fidelidad 0.941) y `q8` (0.970) degradan la calidad frente a `fp32`; para aplicaciones sensibles conviene validar con datos propios antes de adoptarlas.
- La memoria indicada corresponde a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- La variante `int16` no tiene mediciones de velocidad ni memoria publicadas.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de los términos de la licencia; no se indican restricciones adicionales.
- El repositorio tiene 42 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/rf-detr-nano-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-nano
