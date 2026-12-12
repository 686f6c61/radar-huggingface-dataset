# Younicorn/rf-detr-small-ONNX

## Resumen

rf-detr-small-ONNX es una conversión a formato ONNX del modelo Roboflow/rf-detr-small, un detector de objetos basado en la arquitectura RF-DETR (Real-Time Detection Transformer) desarrollada por Roboflow. El repositorio, publicado por el usuario Younicorn, no contiene un modelo nuevo sino un conjunto de grafos ONNX del modelo original en múltiples precisiones numéricas, pensados para su despliegue en entornos de inferencia heterogéneos: GPU, CPU, NPU, WebGPU y WebAssembly.

La aportación principal es la disponibilidad de once variantes de precisión en un único repositorio, con pesos externos adjuntos (`.onnx_data`), de modo que cualquier programa que use ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlas directamente sin conversión adicional. Las variantes incluyen desde `fp16` (58 MB) hasta opciones cuantizadas de 4 bits de tan solo 19 MB, pasando por esquemas propietarios "Youni Dynamic" con precisión media entre 4,5 y 9,0 bits.

El modelo es relevante para desarrolladores que necesitan desplegar detección de objetos en tiempo real en hardware variado —desde navegadores hasta NPUs— manteniendo control explícito sobre el compromiso entre fidelidad numérica, tamaño y plataforma de ejecución. La licencia Apache 2.0 del modelo base se conserva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-Time Detection Transformer), según modelo base Roboflow/rf-detr-small |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión para detección de objetos) |
| Tipos de cuantizacion | fp16, int16 (A16W8), int8 (W8A8), q4f16, q8, q8f16, yd-q4mf16, yd-q4sf16, yd-q4xf16, yd-q8mf16, yd-q8xf16 |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es RF-DETR-small de Roboflow, un detector de objetos basado en transformer en tiempo real. La model card del repositorio no aporta detalles sobre la arquitectura interna, el número de parámetros, los datos de entrenamiento ni el proceso de ajuste (RLHF/DPO no aplica a un detector). Toda esa información debe consultarse en la model card del modelo base Roboflow/rf-detr-small.

La contribución técnica de este repositorio es la conversión y cuantización a ONNX. Se publican once grafos organizados como `onnx/{component}_{precision}.onnx`, cada uno con su fichero de pesos externo. Los esquemas "Youni Dynamic" (`yd-*`) aplican precisión mixta por grafo: por ejemplo, `yd-q4mf16` promedia 4,85 bits, `yd-q4sf16` 4,5 bits, `yd-q4xf16` 5,3 bits, `yd-q8mf16` 8,4 bits y `yd-q8xf16` 9,0 bits, todos con cómputo en float16. Los grafos float32 de referencia se usaron para medir la fidelidad pero no se publican. Las variantes que perdieron calidad fueron descartadas y no aparecen listadas.

## Capacidades

- Detección de objetos en imágenes (tarea propia del modelo base RF-DETR).
- Inferencia en múltiples backends: GPU CUDA, CPU, NPU, WebGPU y WebAssembly, según la precisión elegida.
- Ejecución en navegador mediante WebGPU o wasm (variantes `fp16`, `q4f16`, `q8f16`, `yd-*`).
- Ejecución en NPU con las variantes `int16` e `int8`.
- Ejecución en CPU con `int8`, `q8` y las variantes `yd-*`.
- Compatibilidad con TensorRT mediante la variante `int8`.
- Carga directa desde Python, C++, C# y transformers.js a través de ONNX Runtime.
- No se documentan capacidades de tool calling, agentes, multilingüismo ni generación de texto, por tratarse de un modelo de visión.

## Casos de uso

- Detección de objetos en el navegador: usar la variante `q4f16` (20 MB) o `fp16` (58 MB) con WebGPU para ejecutar detección en tiempo real sin backend, adecuado para aplicaciones web de análisis de imágenes o vídeo en cliente.
- Despliegue en dispositivos de borde con NPU: la variante `int8` (37 MB, W8A8) está pensada para NPUs y TensorRT, lo que permite integrar detección en cámaras inteligentes o sistemas embebidos con acelerador dedicado.
- Procesamiento por lotes en CPU: `q8` (31 MB, int8 dinámico) o `yd-q8mf16` (33 MB) ofrecen fidelidad alta (0,987 y 1,000 respecto a float32) para pipelines de servidor sin GPU.
- Aplicaciones web ligeras con wasm: `q8f16` (33 MB) y `yd-q8xf16` (35 MB) mantienen fidelidad 1,000 a float32 y funcionan en wasm, útiles cuando WebGPU no está disponible.
- Integración en servicios .NET o C++: al ser ONNX estándar con pesos externos, se puede cargar desde C# o C++ con ONNX Runtime en aplicaciones de escritorio o servicios industriales de inspección visual.
- Prototipado rápido multiplataforma: disponer de todas las precisiones en un solo repositorio permite comparar latencia y calidad en el hardware objetivo sin reconvertir el modelo, por ejemplo para seleccionar la variante óptima antes de fijar un despliegue en producción.
- Análisis de imágenes en entornos con memoria limitada: la variante `yd-q4sf16` (19 MB) reduce el peso del modelo al mínimo documentado, adecuada para dispositivos con restricciones severas de almacenamiento o ancho de banda.

## Benchmarks y rendimiento

La model card solo publica la fidelidad de cada precisión respecto al grafo float32 (similitud coseno sobre entradas reales), no métricas de detección (mAP, etc.) ni cifras de velocidad o VRAM (las columnas correspondientes están vacías). Se reproducen los datos disponibles:

| Precision | Tamano | Plataformas | Fidelidad a float32 |
|---|---|---|---|
| fp16 | 58 MB | GPU, WebGPU | 1.000 |
| int16 | 37 MB | NPU | 0.994 |
| int8 | 37 MB | NPU, TensorRT, CPU | 0.951 |
| q4f16 | 20 MB | GPU, WebGPU | 0.908 |
| q8 | 31 MB | CPU | 0.987 |
| q8f16 | 33 MB | GPU, wasm | 1.000 |
| yd-q4mf16 | 21 MB | GPU, CPU, wasm | 0.962 |
| yd-q4sf16 | 19 MB | GPU, CPU, wasm | 0.962 |
| yd-q4xf16 | 22 MB | GPU, CPU, wasm | 0.967 |
| yd-q8mf16 | 33 MB | GPU, CPU, wasm | 1.000 |
| yd-q8xf16 | 35 MB | GPU, CPU, wasm | 1.000 |

No se han publicado resultados de benchmarks de detección (mAP, latencia, throughput) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño de los grafos oscila entre 19 MB y 58 MB, por lo que el peso en memoria es reducido. Las mediciones de VRAM de la model card están vacías.
- GPU de referencia usada para las mediciones: NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA.
- Cabe en GPU de consumo: sí, dado el tamaño de los grafos (19-58 MB); cualquier GPU con soporte CUDA o WebGPU debería poder cargarlos.
- Aceleradores: NPU (variantes `int16` e `int8`), TensorRT (`int8`), WebGPU (`fp16`, `q4f16`, `q8f16`, `yd-*` cuando ningún MatMul está a 8 bits).
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js; TensorRT para `int8`.
- Latencia y throughput: no disponibles (las columnas de velocidad de la model card están vacías).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El propio repositorio se define como una conversión del modelo Roboflow/rf-detr-small, por lo que la comparación natural sería contra el modelo base en float32, pero no se publican métricas de detección ni de velocidad que permitan una comparación cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| rf-detr-small-ONNX | no disponible | no aplica | Apache 2.0 | Hugging Face (ONNX) |
| Roboflow/rf-detr-small | no disponible | no aplica | Apache 2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo nuevo: es una conversión a ONNX del modelo base; cualquier limitación de RF-DETR-small se hereda.
- La model card no documenta sesgos, tasas de error de detección ni dominios de aplicación validados.
- La fidelidad se mide como similitud coseno frente a float32, no como precisión de detección: una fidelidad de 0,908 (`q4f16`) no equivale directamente a una caída de mAP del 9,2 %.
- Las variantes `int8` (0,951 de fidelidad) y `q4f16` (0,908) son las que más se alejan de float32; conviene validarlas en el conjunto de datos objetivo antes de usarlas en producción.
- Los grafos float32 de referencia no se publican, lo que dificulta reproducir las mediciones de fidelidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (2026-12-12): no hay evidencia de uso o validación por terceros.
- No se documentan idiomas ni capacidades de texto porque el modelo es exclusivamente de visión.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse la atribución correspondiente y verificarse las condiciones del modelo base.
- Las variantes `yd-*` con WebGPU solo funcionan cuando ningún MatMul está a 8 bits, según la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/rf-detr-small-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-small
