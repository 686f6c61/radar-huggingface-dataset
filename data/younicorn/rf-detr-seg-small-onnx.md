# Younicorn/rf-detr-seg-small-ONNX

## Resumen

`rf-detr-seg-small-ONNX` es una exportación a ONNX del modelo de segmentación de instancias `Roboflow/rf-detr-seg-small`, publicada por el usuario Younicorn. No es un modelo de lenguaje, sino un modelo de visión por computador que detecta objetos y produce máscaras de segmentación; su propósito es ofrecer los grafos ya convertidos y cuantizados para que cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js, WebGPU, WASM, TensorRT o NPUs) pueda ejecutarlos sin depender de PyTorch.

El repositorio reúne todas las precisiones en un mismo lugar: `fp32` como referencia, `fp16`, `int16` (A16W8), `int8` estático (W8A8) y `q8` dinámico. Cada variante se publica como `onnx/{componente}_{precision}.onnx` con sus pesos externos en archivos `*.onnx_data`. El tamaño total del repositorio es de 0,8 GB y la licencia es Apache 2.0, heredada del modelo base.

Su relevancia práctica es la de un artefacto listo para desplegar: elimina el paso de exportación y ofrece métricas de fidelidad frente al grafo float32, de modo que un equipo puede elegir la precisión según su presupuesto de memoria y latencia sin reentrenar ni reconvertir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR con cabeza de segmentación (segmentación de instancias); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), int8 estático (W8A8), q8 dinámico |
| Idiomas soportados | no aplica (modelo de visión; no se declaran idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es `Roboflow/rf-detr-seg-small`, un detector-segmentador de la familia RF-DETR de Roboflow. Esta publicación no contiene información sobre la arquitectura interna, el número de parámetros, el conjunto de datos de entrenamiento, el número de tokens o imágenes vistas, ni sobre si hubo etapas de ajuste fino o refuerzo. Tampoco se documenta el procedimiento de exportación a ONNX ni el método exacto de cuantización empleado en cada variante.

La única información técnica aportada por el autor es el conjunto de grafos ONNX y sus métricas comparativas. La fidelidad se mide como similitud coseno entre la salida de cada grafo y la del grafo float32 sobre entradas reales (1,0 equivale a salida idéntica). Las variantes que perdían calidad o no aportaban ventaja fueron eliminadas del repositorio en lugar de listarse.

## Capacidades

- Detección de objetos y segmentación de instancias sobre imágenes, heredadas del modelo base RF-DETR.
- Ejecución multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM, TensorRT y NPUs.
- Selección de precisión según el entorno: `fp16` y `fp32` para GPU/CPU/WebGPU/WASM; `int16` para NPU, CPU, WebNN y WASM; `int8` para NPU, TensorRT, CPU, WebNN y WASM; `q8` para CPU y WASM.
- Soporte de pesos externos (`*.onnx_data`) para grafos de mayor tamaño.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni procesamiento de audio.

## Casos de uso

- Inspección visual en línea de producción: el grafo `fp16` ejecuta 62,5 inferencias por segundo en una RTX 4070 Ti con 339 MB de memoria, suficiente para analizar una cámara industrial a 60 fps con detección y máscara por fotograma.
- Segmentación en navegador sin backend: las variantes `fp16`/`fp32` están verificadas en WebGPU y WASM, por lo que una aplicación web puede segmentar imágenes localmente sin enviar datos a un servidor.
- Despliegue en dispositivos de borde con NPU: `int16` (39 MB, fidelidad 0,970) e `int8` (39 MB, fidelidad 0,958) están pensados para NPU, WebNN y TensorRT, con un coste de memoria de 128 MB en el caso `int8`.
- Procesado por lotes en CPU sin GPU: `q8` ocupa 33 MB y 140 MB de memoria en proceso, con 2,3 ejecuciones por segundo; adecuado para tareas de análisis documental o recuento de objetos no críticas en tiempo real.
- Integración en aplicaciones de escritorio en C++ o C#: al ser grafos ONNX con pesos externos, se cargan directamente con ONNX Runtime sin dependencias de Python ni de PyTorch.
- Servicio de segmentación en TensorRT: la variante `int8` está declarada para TensorRT, lo que permite compilar el grafo a un motor optimizado para GPUs NVIDIA en servidores de inferencia.
- Prototipado rápido con `fp32`: al publicarse también el grafo de referencia (124 MB, 68,8 ejecuciones por segundo en GPU), sirve como línea base para validar que una cuantización concreta no degrada la calidad en el dominio propio.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad, velocidad y memoria medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La velocidad en GPU usa CUDA; las precisiones orientadas a CPU se midieron en CPU. La memoria corresponde al proceso con carga ligera; un lote mayor o el pool de memoria por defecto de ONNX Runtime consumen más. Una ejecución equivale a una llamada de todos los componentes sobre entradas grabadas.

| Precision | Tamano | Ejecuta en | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 62 MB | GPU, CPU, WebGPU, WASM | 1,000 | 62,5 ejec/s (GPU) | 339 MB |
| `fp32` | 124 MB | GPU, CPU, WebGPU, WASM | referencia | 68,8 ejec/s (GPU) | 495 MB |
| `int16` | 39 MB | NPU, CPU, WebNN, WASM | 0,970 | no medida | no medida |
| `int8` | 39 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,958 | 4,2 ejec/s | 128 MB |
| `q8` | 33 MB | CPU, WASM | 0,960 | 2,3 ejec/s | 140 MB |

No se han publicado métricas de calidad de detección o segmentación (mAP, IoU) en la información disponible; las cifras anteriores miden fidelidad numérica frente al grafo float32, no precisión de la tarea.

## Requisitos de hardware

- Memoria en proceso: 128 MB con `int8`, 140 MB con `q8`, 339 MB con `fp16` y 495 MB con `fp32`, en carga ligera.
- GPU recomendada: NVIDIA RTX 4070 Ti (12 GB) es el hardware de referencia donde se midieron las cifras de velocidad; cualquier GPU con soporte CUDA y ONNX Runtime sirve.
- Cabe en GPU de consumo: sí; el grafo más grande (`fp32`, 124 MB) ocupa menos de 0,5 GB en proceso, por lo que funciona en tarjetas de gama media y baja.
- Ejecución en CPU: viable con `q8` (2,3 ejec/s) e `int8` (4,2 ejec/s), con 33-39 MB de pesos.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU, WASM, WebNN, TensorRT y NPUs.
- Latencia y throughput: 68,8 ejec/s con `fp32` y 62,5 ejec/s con `fp16` en GPU; 4,2 ejec/s con `int8` y 2,3 ejec/s con `q8` en CPU. No se midieron velocidades para `int16`.

## Comparativa con modelos similares

| Modelo | Formato | Precisiones | Licencia | Fidelidad/rendimiento documentado |
|---|---|---|---|---|
| `Younicorn/rf-detr-seg-small-ONNX` | ONNX (pesos externos) | fp32, fp16, int16, int8, q8 | Apache 2.0 | Fidelidad 0,958-1,000 frente a fp32; 62,5-68,8 ejec/s en GPU |
| `Roboflow/rf-detr-seg-small` (modelo base) | no disponible | no disponible | Apache 2.0 | no disponible en esta informacion |
| Otras exportaciones ONNX de RF-DETR | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no admite tool calling ni agentes.
- Las métricas publicadas miden fidelidad numérica frente al grafo float32, no la precisión real de detección o segmentación; no hay mAP ni IoU en la información disponible.
- Las variantes cuantizadas pierden calidad: `int8` queda en 0,958 e `int16` en 0,970 de similitud coseno respecto a float32, lo que puede degradar máscaras en objetos pequeños o poco contrastados.
- La memoria indicada corresponde a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- Las velocidades de `int8` y `q8` se midieron en CPU, no en GPU, y no son comparables con las cifras de `fp16`/`fp32`.
- No se midieron velocidad ni memoria para `int16`.
- No hay información sobre sesgos, dominios de entrenamiento ni comportamiento fuera de distribución del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `Roboflow/rf-detr-seg-small` por si añade restricciones adicionales.
- El repositorio tiene 45 descargas y 0 likes, por lo que no hay validación comunitaria publicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/rf-detr-seg-small-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-seg-small
