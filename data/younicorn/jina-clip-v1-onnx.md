# Younicorn/jina-clip-v1-ONNX

## Resumen

jina-clip-v1-ONNX es una conversión a formato ONNX del modelo multimodal jinaai/jina-clip-v1, publicada por el usuario Younicorn. El modelo original, desarrollado por Jina AI, es un modelo CLIP de tipo dual-encoder que proyecta imágenes y texto a un espacio vectorial compartido, lo que permite tareas de similitud entre modalidades (texto-imagen) y búsqueda cross-modal.

El interés de esta publicación radica en que reúne en un único repositorio todas las precisiones cuantizadas del modelo en formato ONNX, con pesos externos (`*.onnx_data`). Esto permite cargar los grafos directamente desde cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) sin necesidad de convertir el modelo.

La publicación destaca por ofrecer variantes para distintos entornos de ejecución —GPU, CPU, WebGPU, WASM, TensorRT y NPU— con datos medidos de fidelidad, rendimiento y memoria, lo que facilita la selección de la precisión adecuada según las restricciones del despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP dual-encoder (texto e imagen) sobre transformer, exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q8f16 (8-bit pesos, fp16 compute), fp8 (E4M3 W8A8), int16 (A16W8), yd-q4sf16 (4,5 bits promedio, Youni Dynamic, fp16 compute) |
| Idiomas soportados | ingles (segun la model card del modelo base) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`), organizados como `onnx/{componente}_{precision}.onnx` |

## Arquitectura y entrenamiento

El modelo base jinaai/jina-clip-v1 es un modelo CLIP de doble codificador: dos ramas (una de texto y otra de imagen) que producen embeddings en un espacio vectorial compartido para calcular similitud cross-modal mediante producto escalar o similitud coseno. Esta publicación no entrena el modelo, sino que exporta grafos ONNX en múltiples precisiones a partir de los pesos del modelo base.

Los datos de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. Esta publicación incluye únicamente grafos ONNX: no se publica el grafo en float32 de referencia, solo las variantes cuantizadas. Las precisiones que perdían calidad o no aportaban mejora fueron eliminadas.

## Capacidades

- Generación de embeddings de texto e imagen en un espacio compartido para similitud cross-modal.
- Búsqueda texto-imagen e imagen-texto (retrieval multimodal).
- Clasificación zero-shot de imágenes (se reportan resultados en CIFAR-10 y STL-10).
- Extracción de características (`feature-extraction`) para pipelines de similitud de frases (sentence-similarity) y evaluación MTEB.
- Compatibilidad con ONNX Runtime en Python, C++, C#, transformers.js.
- Ejecución en navegador mediante ONNX Runtime Web con WebGPU (requiere onnxruntime-web 1.30 o posterior) y WASM.
- No dispone de generación de texto, tool calling, agentes ni capacidades de razonamiento multi-paso.

## Casos de uso

- Búsqueda visual en catálogos: indexar embeddings de imágenes de producto y consultar mediante texto en lenguaje natural, utilizando las variantes fp16 o q8f16 para máxima fidelidad (1.000 respecto a float32) en entornos con GPU.
- Moderación y clasificación zero-shot de contenido: clasificar imágenes en categorías definidas por texto sin reentrenamiento, usando la variante int16 en CPU o NPU (top1 92,40 % en CIFAR-10, fidelidad 1.000).
- Despliegue en navegador: ejecutar la extracción de embeddings directamente en el cliente con WebGPU y onnxruntime-web 1.30 o posterior, usando q8f16 (260 MB) o yd-q4sf16 (140 MB) para reducir la descarga.
- Búsqueda semántica de textos con comparación con imágenes: usar la rama de texto para similitud de frases en pipelines MTEB, aunque limitado a inglés.
- Sistemas embebidos o edge con NPU: emplear int16 (activaciones int16, pesos int8) para inferencia en hardware con aceleración de enteros.
- Servicios de alta concurrencia en GPU con TensorRT: usar fp8 (E4M3 W8A8) con 218,3 imágenes/s y 539 MB de memoria según la medición del autor.
- Prototipado con ONNX Runtime en C# o C++: integrar la extracción de características en aplicaciones de escritorio sin dependencias de Python.

## Benchmarks y rendimiento

Datos de calidad y rendimiento medidos por el autor de la publicación en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Calidad (zero-shot CIFAR-10 / STL-10 top1) | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 446 MB | 92,80 % / 97,40 % | 1,000 | 170,1 img/s (GPU) | 809 MB |
| q8f16 | 260 MB | 92,60 % / 97,40 % | 1,000 | 199,7 img/s (GPU) | 587 MB |
| fp8 | 225 MB | 92,20 % / 97,00 % | 0,997 | 218,3 img/s (TensorRT, sobre fp16) | 539 MB |
| int16 | 298 MB | 92,40 % / 97,40 % | 1,000 | no medido | no medido |
| yd-q4sf16 | 140 MB | 91,00 % / 97,00 % | 0,982 | 206,4 img/s (GPU) | 437 MB |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de generación en la información disponible, ya que el modelo no es de generación de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 437 MB (yd-q4sf16 en GPU) y 809 MB (fp16 en GPU) según las mediciones del autor con carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU probadas: NVIDIA RTX 4070 Ti (12 GB) con la variante CUDA. No se reportan pruebas en A100, H100 ni RTX 4090.
- Cabe en cualquier GPU de consumo con al menos 1 GB de VRAM libre, incluidas GPU integradas para las variantes q8f16 o yd-q4sf16.
- Ejecución en CPU verificada por el autor (precisamente para fp16, q8f16, int16 y yd-q4sf16); fp8 requiere TensorRT o CUDA y no corre en CPU.
- Despliegue: ONNX Runtime en Python, C++, C# y transformers.js; ONNX Runtime Web con WebGPU (onnxruntime-web 1.30+ o import `onnxruntime-web/webgpu`) o WASM; TensorRT para fp8; NPU y WebNN para int16.
- Latencia y throughput: 170,1 img/s (fp16), 199,7 img/s (q8f16), 206,4 img/s (yd-q4sf16) y 218,3 img/s (fp8 en TensorRT) en la RTX 4070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Younicorn/jina-clip-v1-ONNX | no disponible | no disponible | apache-2.0 | Hugging Face (ONNX cuantizado) |
| jinaai/jina-clip-v1 | no disponible | no disponible | apache-2.0 | Hugging Face (modelo base) |
| Other CLIP models | no disponible | no disponible | no disponible | no disponible |

El único comparable directo disponible en la información es el modelo base jinaai/jina-clip-v1, del que esta publicación es una conversión a ONNX. No se proporcionan datos de otros modelos CLIP para comparar parámetros ni rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos en la información proporcionada; los modelos CLIP arrastran sesgos heredados de los datos de entrenamiento del modelo base.
- Riesgo de alucinación: no aplica generación de texto; el riesgo se limita a clasificaciones o recuperaciones incorrectas por similitud.
- Idiomas: la model card declara únicamente inglés, lo que restringe el uso multimodal a textos en inglés.
- Licencia: apache-2.0, permisiva y apta para uso comercial.
- Producción: en el navegador, el import estándar de onnxruntime-web mantiene un proveedor WebGPU antiguo que no carga las capas de 8 bits (`q8f16`, `yd-q4sf16`) y puede producir salidas incorrectas en algunos grafos `fp16`; es obligatorio usar `onnxruntime-web/webgpu` 1.30 o posterior.
- `fp8` depende de TensorRT o CUDA y no funciona en CPU; `int16` está pensado para NPU, CPU, WebNN y WASM.
- No se publica el grafo float32 de referencia, solo las variantes cuantizadas.
- Las mediciones de memoria corresponden a carga ligera; el pool de memoria por defecto de ONNX Runtime consume más.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/jina-clip-v1-ONNX
- Modelo base: https://huggingface.co/jinaai/jina-clip-v1
