# Younicorn/jina-clip-v1-ONNX

## Resumen

`Younicorn/jina-clip-v1-ONNX` es una reedición en formato ONNX del modelo multimodal `jinaai/jina-clip-v1`, un codificador CLIP de Jina AI que proyecta imágenes y texto a un espacio vectorial compartido para tareas de similitud y recuperación. El repositorio reúne en un único paquete cinco precisiones distintas (`fp16`, `q8f16`, `fp8`, `int16` y `yd-q4sf16`), cada una con sus pesos externos `*.onnx_data`, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js o el navegador) puede cargarlas directamente.

El interés de esta versión es práctico: permite desplegar un modelo CLIP cuantizado en entornos muy restringidos, desde una GPU de consumo hasta WebGPU o WASM en el navegador, con tamaños que van de 140 MB (`yd-q4sf16`) a 446 MB (`fp16`). El autor publica métricas de fidelidad frente al grafo float32 de referencia y de rendimiento sobre una RTX 4070 Ti y un Intel i7-8700K.

La licencia es Apache 2.0, heredada del modelo base, y el pipeline declarado es `feature-extraction`. El repositorio ocupa 1,6 GB en total y acumula 113 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP multimodal (codificador de imagen y codificador de texto con proyección conjunta); grafo exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q8f16 (pesos 8 bits, cómputo fp16), fp8 E4M3 W8A8, int16 A16W8, yd-q4sf16 (Youni Dynamic, 4,5 bits de media) |
| Idiomas soportados | inglés (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base `jinaai/jina-clip-v1` es un CLIP de doble torre: un codificador visual y un codificador textual que generan embeddings alineados en un mismo espacio, útiles para similitud texto-imagen, búsqueda multimodal y clasificación zero-shot. Esta reedición no modifica la arquitectura, sino que exporta el modelo a ONNX y genera variantes cuantizadas a partir de un grafo float32 de referencia que el autor no publica.

Las precisiones disponibles y su definición técnica son: `fp16` con pesos y cómputo en float16; `q8f16` con pesos de 8 bits y cómputo float16; `fp8` con pesos y activaciones FP8 E4M3 (W8A8), orientado a TensorRT y CUDA; `int16` con activaciones int16 y pesos int8 (A16W8), pensado para NPU, CPU, WebNN y WASM; y `yd-q4sf16`, una cuantización dinámica propia del autor ("Youni Dynamic") de 4,5 bits de media con cómputo float16. El autor indica que las variantes que perdían calidad o no aportaban ganancia fueron eliminadas. No se documentan en la información disponible los datos de entrenamiento, el número de tokens ni si hubo fases de ajuste con RLHF o DPO.

## Capacidades

- Extracción de embeddings de imagen y de texto en un espacio vectorial compartido.
- Similitud texto-imagen y recuperación multimodal (image-text retrieval).
- Clasificación zero-shot de imágenes, evaluada en CIFAR-10 y STL-10.
- Generación de features para pipelines de búsqueda semántica y sentence-similarity.
- Ejecución multiplataforma vía ONNX Runtime: Python, C++, C#, transformers.js.
- Ejecución en navegador con WebGPU y WASM (requiere onnxruntime-web 1.30 o superior para WebGPU).
- Soporte de aceleración en GPU (CUDA, TensorRT), CPU, NPU y WebNN según la precisión elegida.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades de audio.

## Casos de uso

- Búsqueda visual en catálogos de producto: indexar embeddings de imágenes con `fp16` o `q8f16` en un servidor con GPU y consultar con texto en lenguaje natural; el modelo alinea ambos dominios en un mismo espacio vectorial.
- Clasificación zero-shot de imágenes en producción: etiquetar contenido sin entrenamiento específico, usando las precisiones `q8f16` o `yd-q4sf16` para reducir memoria en servidores modestos.
- Filtrado de contenido en el navegador: desplegar la variante `q8f16` o `yd-q4sf16` con onnxruntime-web y WebGPU para moderar imágenes en cliente sin enviar datos al servidor.
- Recuperación multimodal en dispositivos edge: usar `int16` sobre NPU o CPU para indexar y buscar imágenes localmente en dispositivos con recursos limitados.
- Deduplicación y clustering de imágenes: generar embeddings con `fp16` y agrupar por similitud coseno para detectar duplicados en grandes colecciones.
- Sistemas de recomendación visual: combinar embeddings de imagen y texto para sugerir productos o contenidos similares a partir de una consulta mixta.
- Búsqueda en aplicaciones de escritorio: integrar el grafo ONNX en una app C# o C++ con `int16` o `q8f16` para búsqueda semántica local sin dependencia de la nube.

## Benchmarks y rendimiento

El autor publica métricas de calidad (clasificación zero-shot) y de rendimiento medidas sobre una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad se mide como similitud coseno frente al grafo float32 de referencia.

| Precisión | Tamaño | Ejecuta en | Calidad (CIFAR-10 / STL-10 top-1) | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 446 MB | GPU, CPU, WebGPU, WASM | 92,80 % / 97,40 % | 170,1 imágenes/s (GPU) | 809 MB |
| `q8f16` | 260 MB | GPU, CPU, WebGPU, WASM | 92,60 % / 97,40 % | 199,7 imágenes/s (GPU) | 587 MB |
| `fp8` | 225 MB | TensorRT, CUDA | 92,20 % / 97,00 % | 218,3 imágenes/s | 539 MB |
| `int16` | 298 MB | NPU, CPU, WebNN, WASM | 92,40 % / 97,40 % | no disponible | no disponible |
| `yd-q4sf16` | 140 MB | GPU, CPU, WebGPU, WASM | 91,00 % / 97,00 % | 206,4 imágenes/s (GPU) | 437 MB |

Notas del autor: la velocidad y memoria de `fp8` corresponden a su ganancia sobre `fp16` en TensorRT; las celdas vacías indican que no se midió en las condiciones propias de esa precisión. La memoria refleja el consumo del proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el uso.

## Requisitos de hardware

- VRAM estimada: entre 437 MB (`yd-q4sf16`) y 809 MB (`fp16`) en carga ligera según las mediciones del autor; lotes grandes aumentan el consumo.
- GPU recomendadas: cualquier GPU con CUDA para `fp16`, `q8f16` y `yd-q4sf16`; `fp8` requiere TensorRT o CUDA compatible con FP8. El autor midió sobre una RTX 4070 Ti de 12 GB.
- Cabe en GPU de consumo: sí, todas las precisiones caben holgadamente en tarjetas de 4 GB o más; en el navegador funciona con WebGPU y WASM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, onnxruntime-web 1.30 o superior para WebGPU; TensorRT para `fp8`; WebNN y NPU para `int16`.
- Latencia y throughput: 170,1 imágenes/s (`fp16`), 199,7 imágenes/s (`q8f16`), 218,3 imágenes/s (`fp8`) y 206,4 imágenes/s (`yd-q4sf16`) en GPU según el autor; no hay datos de latencia por consulta ni de CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Younicorn/jina-clip-v1-ONNX` | no disponible | no disponible | CIFAR-10 top-1 91,00–92,80 % según precisión | Apache 2.0 | ONNX, 5 precisiones |
| `jinaai/jina-clip-v1` | no disponible | no disponible | referencia float32 del modelo cuantizado | Apache 2.0 | pesos originales en Hugging Face |
| Otros CLIP ONNX (p. ej. exportaciones de OpenAI CLIP) | no disponible | no disponible | no disponible | MIT/Apache según variante | repositorios ONNX comunitarios |

No se dispone de datos comparativos de benchmarks frente a alternativas en la información proporcionada; la comparación relevante es con el modelo base `jinaai/jina-clip-v1`, del que esta versión es una exportación cuantizada.

## Limitaciones y advertencias

- El modelo está orientado a inglés; no se declara soporte multilingüe.
- Al ser una cuantización, la fidelidad frente al float32 de referencia no es exacta: `yd-q4sf16` pierde hasta 1,8 puntos de top-1 en CIFAR-10 respecto a `fp16`.
- `fp8` solo es funcional en TensorRT o CUDA con soporte FP8; no es portable a CPU, WASM ni WebGPU.
- En el navegador, la importación simple de `onnxruntime-web` mantiene el proveedor WebGPU antiguo, donde las capas de 8 bits (`q8f16`, `yd-q4sf16`) no cargan y algunos grafos `fp16` producen salidas incorrectas; es necesario importar `onnxruntime-web/webgpu` 1.30 o superior.
- El grafo float32 de referencia no se publica, por lo que no es posible reproducir las mediciones de fidelidad desde el repositorio.
- No se documentan sesgos, tasas de alucinación ni límites de longitud de contexto en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `jinaai/jina-clip-v1` antes de desplegar en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/jina-clip-v1-ONNX
- Modelo base: https://huggingface.co/jinaai/jina-clip-v1
- ONNX Runtime Web (WebGPU): https://www.npmjs.com/package/onnxruntime-web
- Repositorio ONNX Runtime: https://github.com/microsoft/onnxruntime
