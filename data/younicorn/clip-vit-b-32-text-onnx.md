# Younicorn/clip-ViT-B-32-text-ONNX

## Resumen

`Younicorn/clip-ViT-B-32-text-ONNX` es un repositorio de grafos ONNX del modelo de texto del codificador CLIP ViT-B/32 de OpenAI, tomado como base de `Qdrant/clip-ViT-B-32-text` y convertido a múltiples precisiones numéricas por el usuario Younicorn. Resuelve un problema de despliegue: permite ejecutar el codificador de texto CLIP, usado para generar embeddings de texto alineados con los de imagen, en cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js o navegador) sin depender de PyTorch.

El repositorio agrupa las precisiones en un único paquete de 1,4 GB (`onnx/{component}_{precision}.onnx` con pesos externos `*.onnx_data`), desde `fp32` de referencia (254 MB) hasta variantes cuantizadas de 40-73 MB como `yd-q4sf16`, `q4f16` o `mxfp4`. La relevancia práctica está en la tabla de fidelidad que acompaña al modelo: las versiones cuantizadas mantienen una similitud coseno frente al grafo `fp32` entre 0,971 y 1,000, lo que permite desplegar búsqueda semántica multimodal en GPU de consumo, CPU, WebGPU/WASM o NPU con pérdida de calidad mínima y rendimiento de 140-153 ejecuciones por segundo en una RTX 4070 Ti.

La arquitectura subyacente es el codificador de texto de CLIP ViT-B/32 (transformer de 12 capas y dimensión de embedding 512), con licencia MIT y pipeline de `sentence-similarity`. No se aportan datos propios de entrenamiento ni benchmarks del modelo base en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de texto CLIP ViT-B/32 (transformer) exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (fijada por la tokenizacion y el grafo del modelo base) |
| Tipos de cuantizacion | fp32, fp16, fp8 (E4M3, W8A8), int16 (A16W8), yd-q4sf16 (4,5 bits), q4f16 (4 bits + float16), mxfp4 (4-bit float, bloques de 32) |
| Idiomas soportados | no disponible |
| Licencia | MIT (la de `Qdrant/clip-ViT-B-32-text`) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tamano del repositorio | 1,4 GB (incluye todas las precisiones) |
| Tamano por grafo | fp32: 254 MB; fp16: 127 MB; fp8: 64 MB; int16: 141 MB; yd-q4sf16: 40 MB; q4f16: 73 MB; mxfp4: 72 MB |
| Pipeline | sentence-similarity |
| Libreria | onnx |

## Arquitectura y entrenamiento

El modelo es el codificador de texto de CLIP ViT-B/32, un transformer estándar de 12 capas y 512 dimensiones de embedding que proyecta texto a un espacio conjunto con las representaciones de imagen del codificador visual CLIP. Este repositorio no entrena nada: convierte el grafo de PyTorch de `Qdrant/clip-ViT-B-32-text` a ONNX y produce variantes en siete precisiones, cada una con sus propias condiciones de ejecución (CUDA+TensorRT, CPU, WebGPU, WASM, WebNN y NPU).

Las innovaciones técnicas del paquete no están en la arquitectura, sino en la ingeniería de cuantización y exportación. La variante `yd-q4sf16` («Youni Dynamic») usa 4,5 bits de media con cómputo en float16; `int16` usa activaciones int16 con pesos int8 (A16W8); `fp8` usa FP8 E4M3 con pesos y activaciones (W8A8); `mxfp4` usa bloques de 32 elementos con una escala compartida (OCP Microscaling). Las variantes que perdían calidad o no aportaban ganancia se eliminaron y no se listan. El grafo `fp32` se publica también como referencia. No consta información sobre el dataset de entrenamiento, el número de tokens, ni fases de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de embeddings de texto en el espacio CLIP ViT-B/32, aptos para similitud semántica texto-texto y texto-imagen.
- Recuperación de imágenes por consulta textual y viceversa cuando se combina con el codificador visual de CLIP.
- Búsqueda semántica y similitud tipo `sentence-similarity` sobre vectores de 512 dimensiones.
- Ejecución en navegador mediante onnxruntime-web 1.30 o superior (WebGPU y WASM).
- Ejecución en CPU, GPU CUDA/TensorRT, WebNN y NPU según la precisión elegida.
- Integración directa en programas ONNX Runtime en Python, C++ y C#.
- No tiene capacidades de generación autoregresiva, tool calling, razonamiento multi-paso ni agentes: es un codificador de texto, no un modelo de chat.
- Capacidades multilingües: no disponibles según los metadatos; CLIP ViT-B/32 es conocido por su soporte principalmente en inglés, pero no se detalla en la información proporcionada.

## Casos de uso

- Búsqueda semántica multimodal en producción: el modelo genera el embedding de la consulta en texto y el codificador visual genera el de las imágenes; los vectores quedan alineados en el espacio CLIP y se buscan por producto escalar o coseno en un índice vectorial (Qdrant, Milvus, FAISS).
- Despliegue en navegador sin backend: con `onnxruntime-web` 1.30 y el proveedor WebGPU (o WASM) se ejecuta la búsqueda o el ranking de resultados en cliente, eliminando la latencia de red y el coste de servidor para catálogos medianos.
- Clasificación zero-shot de texto o de imágenes precalculadas como embeddings: se comparan las representaciones de las consultas contra un conjunto de vectores de clase para clasificar sin entrenamiento adicional.
- Deduplicación y moderación de contenido basada en embeddings: la fidelidad `0,990` de `yd-q4sf16` o `0,998` de `fp8` mantiene la ordenación de vecinos muy cercana a `fp32` con un coste de memoria de 243-289 MB, adecuado para servicios que procesan millones de documentos.
- Sistemas embebidos e inferencia en NPU/WebNN: la variante `int16` (141 MB, A16W8) está pensada para NPU, WebNN y WASM, lo que permite integrar ranking semántico en dispositivos con recursos limitados.
- Recomendación y recuperación de productos: la ventana de contexto fija del codificador CLIP ViT-B/32 es suficiente para descripciones cortas y títulos, por lo que encaja en pipelines que indexan fichas de producto y recuperan por texto natural.
- Evaluación de modelos y benchmarking de cuantización en un entorno Windows con Minecraft o PC de escritorio: el repositorio permite comparar `fp32`, `fp16`, `fp8`, `q4f16` y `yd-q4sf16` con una única API de ONNX Runtime.

## Benchmarks y rendimiento

La model card proporciona una tabla de fidelidad (similitud coseno frente al grafo `fp32` en entradas reales, donde 1 es idéntico) y de rendimiento medido en una RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 254 MB | GPU, CPU, WebGPU, WASM | referencia | 142,7 ejec/s (GPU) | 439 MB |
| fp16 | 127 MB | GPU, CPU, WebGPU, WASM | 1,000 | 149,2 ejec/s (GPU) | 323 MB |
| fp8 | 64 MB | TensorRT, CUDA | 0,998 | 153,1 ejec/s | 289 MB |
| int16 | 141 MB | NPU, CPU, WebNN, WASM | 1,000 | no disponible | no disponible |
| yd-q4sf16 | 40 MB | GPU, CPU, WebGPU, WASM | 0,990 | 140,4 ejec/s (GPU) | 243 MB |
| q4f16 | 73 MB | GPU, CPU, WebGPU, WASM | 0,987 | 142,3 ejec/s (GPU) | 273 MB |
| mxfp4 | 72 MB | TensorRT, CPU | 0,971 | no disponible | no disponible |

Notas de la medición: una ejecución corresponde a una llamada de todos los componentes sobre entradas grabadas; la velocidad y memoria de `fp8` son su ganancia sobre `fp16` en TensorRT aplicada a la fila de `fp16`; `mxfp4` se midió decodificando sus pesos a float16 porque ONNX Runtime 1.29 no tiene kernel de FP4 en la máquina de prueba, por lo que su calidad es la del archivo pero no se reporta velocidad ni memoria. No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K o retrieval) en la información disponible.

## Requisitos de hardware

- VRAM estimada: desde ~40-73 MB de peso en `yd-q4sf16` y `q4f16` hasta 254 MB en `fp32`; la memoria del proceso a carga ligera medida es de 243 MB (`yd-q4sf16`), 273 MB (`q4f16`), 289 MB (`fp8`), 323 MB (`fp16`) y 439 MB (`fp32`).
- GPU recomendadas: cualquier GPU con CUDA para `fp32`, `fp16`, `yd-q4sf16` y `q4f16`; TensorRT y CUDA para `fp8` y `mxfp4`; GPU que computen FP4 para `mxfp4` la although no hay kernel en ONNX Runtime 1.29 en la máquina de prueba.
- Caben en GPU de consumo: sí, con holgura; las mediciones se hicieron en una RTX 4070 Ti (12 GB) y el conjunto de pesos por grafo no supera 254 MB.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), `onnxruntime-web` 1.30 o superior para WebGPU y WASM (`onnxruntime-web/webgpu` y `executionProviders: ["webgpu"]`), WebNN y NPU para `int16`, TensorRT para `fp8` y `mxfp4`.
- Latencia y throughput: 142,7 ejecuciones/s en `fp32`, 149,2 en `fp16`, 140,4 en `yd-q4sf16`, 142,3 en `q4f16` y 153,1 en `fp8`, medidos en RTX 4070 Ti con lote pequeño.
- Caveat de navegador: la importación plana `onnxruntime-web` conserva el proveedor WebGPU antiguo, en el que las capas de 8 bits (`yd-q4sf16`) no cargan y algunos grafos `fp16` dan salidas incorrectas; hay que usar `onnxruntime-web/webgpu` 1.30 o superior para WebGPU. WASM funciona desde cualquiera de las dos importaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/clip-ViT-B-32-text-ONNX | no disponible | no disponible | ONNX multi-precision | MIT | Hugging Face, 111 descargas |
| Qdrant/clip-ViT-B-32-text (base) | no disponible | no disponible | PyTorch / safetensors no especificado | MIT | Hugging Face |
| Otros export ONNX de CLIP ViT-B/32 | no disponible | no disponible | ONNX | varía | Hugging Face |

La comparación con alternativas concretas no está disponible en la información proporcionada; solo se conoce el modelo base `Qdrant/clip-ViT-B-32-text`, del que este repositorio hereda arquitectura y licencia. No hay datos en la información para comparar rendimiento con otros codificadores de imagen-texto como otros tamaños de CLIP o modelos tipo SigLIP.

## Limitaciones y advertencias

- Es un modelo solo de texto: no incluye el codificador visual de CLIP, por lo que para búsqueda texto-imagen hay que emparejarlo con un codificador de imagen del mismo espacio (por ejemplo, el de `Qdrant/clip-ViT-B-32`).
- La cuantización introduce deriva: `mxfp4` (0,971), `q4f16` (0,987) y `yd-q4sf16` (0,990) no son idénticos a `fp32`; en rankings muy ajustados pueden alterar el orden de vecinos.
- `fp8` y `mxfp4` requieren TensorRT/CUDA (o GPU con cómputo FP4); `mxfp4` no se pudo medir en velocidad/memoria con ONNX Runtime 1.29.
- En navegador, la importación `onnxruntime-web` sin el sufijo `/webgpu` carga el proveedor WebGPU antiguo, con fallo de carga de `yd-q4sf16` y salidas erróneas en algunos grafos `fp16`; hay que fijar la versión 1.30 o superior.
- Un lote más grande o el pool de memoria por defecto de ONNX Runtime consumen más memoria que la reportada en la tabla.
- Idiomas soportados no disponibles en los metadatos: no se recomienda asumir buen rendimiento en idiomas distintos del inglés sin evaluación previa.
- No se detallan longitudes de contexto ni tokenizador; las entradas de longitud superior a las que acepte el grafo serán rechazadas o truncadas, y CLIP ViT-B/32 trunca en su límite fijo.
- Licencia MIT heredada del modelo base: permite uso comercial, pero conviene verificar las condiciones de atribución en el modelo base `Qdrant/clip-ViT-B-32-text` y del codificador visual con el que se combine.
- No hay benchmarks de tarea (recuperación, clasificación zero-shot) en el repositorio, por lo que su calidad funcional debe validarse con datos propios.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/clip-ViT-B-32-text-ONNX
- Modelo base: https://huggingface.co/Qdrant/clip-ViT-B-32-text
- ONNX Runtime (repositorio): https://github.com/microsoft/onnxruntime
- onnxruntime-web (WebGPU/WASM): https://www.npmjs.com/package/onnxruntime-web
- Documentación OCP Microscaling (MXFP4): no enlazada en la información disponible
