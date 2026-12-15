# Younicorn/rf-detr-seg-xxlarge-ONNX

## Resumen

`Younicorn/rf-detr-seg-xxlarge-ONNX` es un paquete de grafos ONNX derivados del modelo `Roboflow/rf-detr-seg-xxlarge`, un detector de objetos con segmentación de instancias de la familia RF-DETR (Real-Time Detection Transformer) de Roboflow. El repositorio no entrena un modelo nuevo: exporta el modelo base a formato ONNX en varias precisiones de cuantización para que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js, WebGPU, WASM) pueda cargarlo directamente.

La propuesta de valor es el despliegue: ofrece cinco precisiones (`fp16`, `fp32`, `int16`, `q4` y `q8`) en un mismo repositorio, con ficheros de pesos externos (`*.onnx_data`) y métricas de fidelidad, velocidad y memoria medidas por el autor en una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29. El tamaño total del repositorio es de 0,9 GB y la licencia es Apache 2.0, heredada del modelo base.

Es relevante para desarrolladores que necesitan ejecutar detección y segmentación en producción sobre hardware heterogéneo (GPU, CPU, NPU, navegador) sin depender de PyTorch, y que quieren elegir el compromiso entre precisión y coste computacional con datos medidos en lugar de estimaciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-Time Detection Transformer) con segmentación de instancias; exportado a grafos ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantización | `fp32`, `fp16`, `int16` (activaciones int16, pesos int8, A16W8), `q4` (pesos de 4 bits con cómputo float32), `q8` (int8 dinámico en pesos y activaciones) |
| Idiomas soportados | no disponible (modelo de visión) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Librería | `onnx` |
| Modelo base | `Roboflow/rf-detr-seg-xxlarge` |
| Tamaño del repositorio | 0,9 GB |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El modelo subyacente es RF-DETR en su variante `seg-xxlarge`, un detector de objetos basado en transformer con cabeza de segmentación de instancias. El repositorio de `Younicorn` no documenta el entrenamiento del modelo base: no se indica número de tokens, composición del dataset, ni si hubo ajuste por refuerzo o preferencias. Lo que sí documenta es el proceso de exportación: cada componente del modelo se publica como un grafo ONNX independiente con la convención de nombres `onnx/{component}_{precision}.onnx`, acompañado de sus pesos externos `*.onnx_data`.

La innovación técnica del paquete es la gestión de variantes de precisión. El autor indica que las variantes que perdían calidad o no aportaban ganancia fueron eliminadas y no se listan, y que el grafo `fp32` se publica como referencia a partir del cual se construyen las demás. La fidelidad se mide como similitud coseno de las salidas frente al grafo `fp32` sobre entradas reales (1 = idéntico). Una ejecución ("run") se define como una llamada a todos los componentes sobre entradas grabadas.

## Capacidades

- Detección de objetos en imágenes con salida de cajas delimitadoras.
- Segmentación de instancias (máscaras por objeto), según la variante `seg` del modelo base.
- Ejecución en GPU, CPU, WebGPU, WASM, NPU y WebNN según la precisión elegida.
- Carga directa desde ONNX Runtime en Python, C++, C# y transformers.js, sin dependencia de PyTorch.
- Selección de compromiso precisión/velocidad/memoria entre cinco variantes publicadas.
- No se documentan capacidades de generación de texto, tool calling, agentes ni multilingüismo, al tratarse de un modelo de visión.

## Casos de uso

- Inspección visual en línea de fabricación: el grafo `fp16` ejecuta 34,4 runs/s en una RTX 4070 Ti con 1.211 MB de memoria, suficiente para analizar fotogramas de una cinta transportadora en tiempo real y segmentar piezas defectuosas.
- Despliegue en navegador sin backend: la variante `fp16` está marcada como ejecutable en WebGPU y WASM, lo que permite detección y segmentación en cliente con transformers.js y sin enviar imágenes a un servidor.
- Procesado por lotes en CPU en entornos sin GPU: las variantes `q4` y `q8` están orientadas a CPU y WASM, con 0,58 y 0,44 runs/s respectivamente; son adecuadas para análisis diferido de archivos fotográficos donde la latencia no es crítica.
- Inferencia en dispositivos de borde con NPU: la variante `int16` (A16W8) está marcada para NPU, WebNN, CPU y WASM, con una fidelidad de 0,987 frente a float32 y 47 MB de tamaño, útil en cámaras inteligentes y equipos embebidos.
- Integración en servicios C++ o C#: al publicarse grafos ONNX con pesos externos, un backend empresarial puede cargarlos con ONNX Runtime sin introducir un stack de Python en producción.
- Análisis de imágenes médicas o satelitales con requisito de alta fidelidad: el grafo `fp32` (141 MB, fidelidad de referencia) sirve cuando la precisión de las máscaras prima sobre el coste, con 20,7 runs/s en la GPU de referencia.
- Control de calidad con presupuesto de memoria ajustado: `q8` ocupa 767 MB de memoria de proceso, el valor más bajo de la tabla, para entornos con varias instancias concurrentes en la misma máquina.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad, velocidad y memoria por precisión, medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad es la similitud coseno frente al grafo `fp32` sobre entradas reales.

| Precisión | Tamaño | Ejecuta en | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 71 MB | GPU, CPU, WebGPU, WASM | 0,981 | 34,4 runs/s (GPU) | 1.211 MB |
| `fp32` | 141 MB | GPU, CPU, WebGPU, WASM | referencia | 20,7 runs/s (GPU) | 2.223 MB |
| `int16` | 47 MB | NPU, CPU, WebNN, WASM | 0,987 | no medida | no medida |
| `q4` | 31 MB | CPU, WASM | 0,923 | 0,58 runs/s | 1.150 MB |
| `q8` | 41 MB | CPU, WASM | 0,964 | 0,44 runs/s | 767 MB |

Notas del autor: una celda vacía indica que esa precisión no se midió en sus propias condiciones; la memoria corresponde a la carga ligera del proceso y aumenta con lotes mayores o con el pool de memoria por defecto de ONNX Runtime; el tamaño es lo que carga un programa (un decodificador fusionado o su par dividido, no ambos).

No se han publicado resultados de benchmarks de precisión de detección o segmentación (mAP, IoU) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: entre 767 MB (`q8`) y 2.223 MB (`fp32`) de memoria de proceso en carga ligera, según las mediciones del autor.
- GPU recomendadas: la referencia medida es una NVIDIA RTX 4070 Ti de 12 GB; el paquete `fp16` y `fp32` está marcado como ejecutable en GPU con CUDA.
- GPU de consumo: sí cabe en GPU de consumo; la RTX 4070 Ti es el hardware de referencia y el consumo de memoria (1,2 a 2,2 GB) queda muy por debajo de sus 12 GB.
- CPU: las variantes `q4`, `q8`, `int16` y `fp16`/`fp32` están marcadas para CPU; las mediciones de velocidad en CPU son de 0,58 runs/s (`q4`) y 0,44 runs/s (`q8`) sobre un Intel i7-8700K.
- Aceleradores alternativos: `int16` para NPU y WebNN; `fp16` y `fp32` para WebGPU y WASM.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión ONNX.
- Latencia y throughput: 34,4 runs/s en `fp16` GPU, 20,7 runs/s en `fp32` GPU, 0,58 runs/s en `q4` CPU y 0,44 runs/s en `q8` CPU; `int16` sin medición publicada.

## Comparativa con modelos similares

| Modelo | Formato | Precisión / cuantización | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/rf-detr-seg-xxlarge-ONNX | ONNX + pesos externos | fp32, fp16, int16, q4, q8 | 31-141 MB por grafo | Apache 2.0 | Hugging Face |
| Roboflow/rf-detr-seg-xxlarge | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otras exportaciones ONNX de RF-DETR | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con alternativas de la misma categoría (detectores-segmentadores tipo DETR exportados a ONNX) no está disponible en la información proporcionada. El único punto de comparación documentado es el modelo base `Roboflow/rf-detr-seg-xxlarge`, del que este repositorio es una exportación cuantizada; no se detallan sus especificaciones.

## Limitaciones y advertencias

- El repositorio no documenta sesgos del modelo base; al ser un detector de visión, los sesgos dependerán de la distribución del dataset de entrenamiento de `Roboflow/rf-detr-seg-xxlarge`, no detallada.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos y máscaras imprecisas en detección y segmentación; la fidelidad publicada mide la coincidencia con el grafo `fp32`, no la calidad frente a la verdad de referencia.
- La cuantización `q4` reduce la fidelidad a 0,923 y `q8` a 0,964; para tareas sensibles a la precisión de las máscaras conviene validar con datos propios antes de adoptarlas.
- Las métricas de velocidad y memoria se midieron en un único hardware (RTX 4070 Ti e i7-8700K) y con ONNX Runtime 1.29; no son extrapolables sin validación a otras GPU, CPU o versiones del runtime.
- Las celdas vacías de la tabla de precisiones indican ausencia de medición, no un valor nulo ni un rendimiento garantizado.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base; conviene revisar los términos de `Roboflow/rf-detr-seg-xxlarge` por si añaden condiciones adicionales.
- El repositorio tiene 38 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de validación en producción.
- El pipeline no está declarado en Hugging Face, por lo que la integración con utilidades de alto nivel de `transformers` no está garantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/rf-detr-seg-xxlarge-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-seg-xxlarge
