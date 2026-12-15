# Younicorn/jina-clip-v1-ONNX

## Resumen

Younicorn/jina-clip-v1-ONNX es una conversion a formato ONNX del modelo jinaai/jina-clip-v1, un modelo de vision-lenguaje de tipo CLIP desarrollado originalmente por Jina AI y empaquetado en ONNX por el usuario Younicorn. El modelo original combina un codificador de imagen y un codificador de texto en un espacio latente compartido, lo que permite tareas de recuperacion multimodal (texto a imagen, imagen a texto), clasificacion zero-shot y similitud entre imagenes y descripciones textuales.

Este repositorio destaca porque ofrece las mismas graficas ONNX en multiples precisiones (fp16, fp8, int16, q8f16 y yd-q4sf16) en un solo lugar, con pesos externos en archivos `.onnx_data` que cualquier runtime de ONNX puede cargar directamente (Python, C++, C#, transformers.js, etc.). El objetivo es facilitar el despliegue en produccion en GPU, CPU, NPU, WebGPU y WASM sin necesidad de reexportar el modelo.

El modelo base tiene una licencia Apache 2.0 y el repositorio ocupa 1.6 GB en total, con variantes individuales que van desde 140 MB (yd-q4sf16) hasta 446 MB (fp16). Es relevante para desarrolladores que necesitan inferencia multimodal ligera y portable en entornos donde no se dispone de PyTorch o donde se requiere un runtime unico para multiples plataformas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP (vision-language, doble codificador imagen-texto) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), q8f16 (8-bit weights + fp16 compute), yd-q4sf16 (Youni Dynamic, ~4.5 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (.onnx_data) |
| Tamano del repositorio | 1.6 GB |
| Libreria | onnx |
| Modelo base | jinaai/jina-clip-v1 |

## Arquitectura y entrenamiento

El modelo base jinaai/jina-clip-v1 es un CLIP de doble torre: un codificador de imagen y un codificador de texto entrenados de forma contrastiva para alinear representaciones de imagenes y textos en un espacio comun. La model card del repositorio ONNX no detalla la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden al modelo original de Jina AI y no estan disponibles en la informacion proporcionada.

La innovacion tecnica de este repositorio es el empaquetado multi-precision en ONNX. Cada componente se exporta en archivos `onnx/{component}_{precision}.onnx` con pesos externos adyacentes, de modo que un mismo programa ONNX Runtime puede cargar distintas precisiones sin cambios de codigo. Las variantes que perdian calidad o no aportaban ganancia fueron eliminadas. Los grafos en float32 son la referencia a partir de la cual se generan las demas precisiones, pero no se publican.

## Capacidades

- Recuperacion multimodal texto-imagen e imagen-texto mediante similitud en espacio latente compartido.
- Clasificacion zero-shot de imagenes (se reportan resultados en CIFAR-10 y STL-10).
- Generacion de embeddings de imagen y de texto para busqueda semantica y sistemas de recomendacion.
- Inferencia portable en multiples backends: GPU (CUDA, TensorRT), CPU, NPU, WebGPU y WASM.
- Carga directa desde Python, C++, C#, transformers.js y cualquier runtime compatible con ONNX Runtime.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni modo thinking; el modelo es un codificador multimodal, no un modelo generativo de lenguaje.

## Casos de uso

- Busqueda semantica de imagenes: indexar un catalogo de imagenes con embeddings del codificador visual y consultar en lenguaje natural usando el codificador de texto; la variante fp16 (446 MB) ofrece un equilibrio adecuado entre calidad y velocidad (170.1 imagenes/s en GPU).
- Moderacion y clasificacion zero-shot de contenido visual: clasificar imagenes en categorias definidas en tiempo de inferencia sin reentrenamiento, usando la variante q8f16 (260 MB) para despliegues en CPU o WASM.
- Sistemas de recomendacion multimodal: generar embeddings de productos (imagen + descripcion) y calcular similitud para sugerir articulos relacionados, con la variante yd-q4sf16 (140 MB) para entornos con memoria limitada.
- Procesamiento en navegador: usar la variante fp16 o q8f16 con WebGPU/WASM via transformers.js para busqueda visual local sin servidor.
- Despliegue en dispositivos edge con NPU: la variante int16 (A16W8, 298 MB) esta pensada para NPU, CPU, WebNN y WASM, adecuada para inferencia en dispositivos sin GPU dedicada.
- Pipelines de vision en produccion con TensorRT: la variante fp8 (225 MB, 218.3 imagenes/s) maximiza el throughput en GPU cuando se dispone de TensorRT y CUDA.
- Deduplicacion y agrupacion de imagenes: calcular embeddings y agrupar por similitud coseno para detectar duplicados o near-duplicates en grandes conjuntos de datos.

## Benchmarks y rendimiento

Los datos de calidad y rendimiento publicados en la model card corresponden a evaluaciones zero-shot en CIFAR-10 y STL-10, medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad se mide como similitud coseno respecto al grafo float32.

| Precision | Tamano | Calidad (CIFAR-10 top1) | Calidad (STL-10 top1) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 446 MB | 92.80 % | 97.40 % | 170.1 img/s (GPU) | 809 MB |
| fp8 | 225 MB | 92.20 % | 97.00 % | 218.3 img/s (GPU) | 539 MB |
| int16 | 298 MB | 92.40 % | 97.40 % | no disponible | no disponible |
| q8f16 | 260 MB | 92.60 % | 97.40 % | 199.7 img/s (GPU) | 587 MB |
| yd-q4sf16 | 140 MB | 91.00 % | 97.00 % | 206.4 img/s (GPU) | 437 MB |

Notas: la velocidad y memoria de fp8 son la ganancia sobre fp16 en TensorRT aplicada a la fila de fp16. Las celdas vacias de int16 indican que no se midieron en sus propias condiciones.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 437 MB (yd-q4sf16) y 809 MB (fp16) en carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementa el consumo.
- GPU recomendadas: NVIDIA RTX 4070 Ti (12 GB) fue el hardware de referencia para las mediciones; cualquier GPU con CUDA es compatible con fp16, q8f16 y yd-q4sf16; fp8 requiere TensorRT y CUDA.
- Cabe en GPU consumer: si, todas las variantes caben holgadamente en GPUs consumer con 4 GB o mas de VRAM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), CUDA, TensorRT, WebGPU, WASM, WebNN y NPU.
- Latencia y throughput estimados: 170.1 img/s (fp16), 199.7 img/s (q8f16), 206.4 img/s (yd-q4sf16) y 218.3 img/s (fp8) en GPU; no se reportan cifras para CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Younicorn/jina-clip-v1-ONNX | CLIP ONNX multi-precision | no disponible | no disponible | Apache 2.0 | ONNX | Hugging Face |
| jinaai/jina-clip-v1 | CLIP original | no disponible | no disponible | Apache 2.0 | PyTorch | Hugging Face |
| CLIP de OpenAI (ViT-B/32) | CLIP | no disponible | no disponible | MIT (segun version) | PyTorch/ONNX | Hugging Face |
| SigLIP | CLIP variante | no disponible | no disponible | Apache 2.0 (segun version) | PyTorch/ONNX | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada; la comparativa se limita a aspectos de formato, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo es un codificador multimodal, no un modelo generativo: no produce texto ni responde preguntas; solo genera embeddings y puntuaciones de similitud.
- La model card no documenta sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma; al ser un CLIP, la calidad multilingue depende del modelo base y no esta verificada aqui.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base jinaai/jina-clip-v1.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la fidelidad coseno desde este repositorio.
- Las mediciones de velocidad y memoria se realizaron en un hardware concreto (RTX 4070 Ti, i7-8700K, ONNX Runtime 1.29); el rendimiento en otros entornos puede variar.
- La variante fp8 requiere TensorRT y CUDA, lo que restringe su uso a entornos NVIDIA.
- El repositorio tiene pocas descargas (34) y likes (1), lo que sugiere una validacion comunitaria limitada.
- No se dispone de informacion sobre el numero de parametros, la longitud de contexto ni los idiomas soportados del modelo base en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/jina-clip-v1-ONNX
- Modelo base: https://huggingface.co/jinaai/jina-clip-v1
