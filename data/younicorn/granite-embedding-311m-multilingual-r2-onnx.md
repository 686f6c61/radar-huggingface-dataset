# Younicorn/granite-embedding-311m-multilingual-r2-ONNX

## Resumen

Repositorio de grafos ONNX cuantizados del modelo de embeddings `ibm-granite/granite-embedding-311m-multilingual-r2`, publicado por el usuario Younicorn. El modelo base es un codificador de texto tipo ModernBERT desarrollado por IBM Granite, con 311 millones de parámetros, orientado a extracción de características (feature extraction): genera representaciones vectoriales densas de texto para similitud semántica, recuperación de información y búsqueda vectorial.

El repositorio empaqueta en un único espacio hasta nueve precisiones distintas (`fp16`, `fp8`, `int16`, `int8`, `q8`, `yd-q4sf16`, `q4f16`, `q4`, `mxfp4`) en formato `onnx/{component}_{precision}.onnx` con pesos externos `*.onnx_data`. Esto permite ejecutar el modelo en cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js), incluyendo navegador con WebGPU o WASM, sin necesidad de convertir pesos manualmente.

Es relevante porque facilita el despliegue de un modelo de embeddings multilingüe apto para 52 idiomas en entornos con restricciones de tamaño, memoria, plataforma de cómputo o aceleración (NPU, TensorRT, CUDA, WebGPU, WASM), con calidades verificadas frente al grafo float32 de referencia en el propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (según etiquetas del repositorio; detalles internos del base no disponibles en la información proporcionada) |
| Parametros totales | 311 millones (según nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 (W8A8 estático), q8 (dinámico), q4f16, q4, mxfp4, yd-q4sf16 (4,5 bits promedio, cómputo fp16) |
| Idiomas soportados | 52: ar, az, bg, bn, ca, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr, hu, id, is, it, ja, ka, kk, km, ko, lt, lv, mr, ms, nl, no, pl, pt, ro, ru, sk, sl, sq, sr, sv, sw, te, th, tl, tr, uk, ur, uz, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es `ibm-granite/granite-embedding-311m-multilingual-r2`, un codificador de embeddings de la familia Granite de IBM. Las etiquetas del repositorio indican arquitectura ModernBERT, capacidad multilingüe (52 idiomas) y uso de embeddings Matryoshka (truncables a menor dimensión). La tarea principal es la extracción de características para similitud semántica y recuperación de información en el contexto del benchmark MTEB.

El repositorio en sí no es el modelo base, sino una colección de conversiones ONNX cuantizadas. Las innovaciones técnicas propias del repositorio son: (a) empaquetado de todas las precisiones en un mismo espacio; (b) la precisión patentada `yd-q4sf16` ("Youni Dynamic"), con 4,5 bits en promedio y cómputo float16; (c) selección de precisiones verificadas frente a float32 (las variantes que perdían calidad o no aportaban ventajas fueron eliminadas); y (d) mediciones publicadas de fidelidad, velocidad y memoria por precisión en un NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. No se proporciona información sobre corpus, número de tokens de entrenamiento ni técnica de ajuste (RLHF, DPO, etc.) del modelo base.

## Capacidades

- Generación de embeddings de texto densos para similitud semántica y recuperación de información (retrieval).
- Soporte multilingüe en 52 idiomas, incluyendo español, inglés, francés, alemán, chino, árabe, hindi, ruso y japonés, entre otros.
- Embeddings Matryoshka: representaciones truncables para trade-off entre dimensión y calidad.
- Ejecución en ONNX Runtime en múltiples plataformas: CPU, GPU CUDA, TensorRT, NPU, WebGPU y WASM.
- Uso directo desde Python, C++, C#, transformers.js y onnxruntime-web (WebGPU/WASM requieren onnxruntime-web 1.30 o posterior).
- Compatibilidad con text-embeddings-inference y endpoints compatibles (según etiquetas).
- No es un modelo generativo: no hace chat, no soporta tool calling, ni razonamiento multi-paso. Solo feature extraction.

## Casos de uso

- Búsqueda semántica multilingüe: indexar documentos en 52 idiomas y consultar en cualquier idioma combinando un modelo de embeddings multilingüe con una base vectorial; la ventaja comercializable por precisión permite desplegar en CPU (`q8`, `q4`) o GPU (`fp16`, `fp8`, `yd-q4sf16`) según presupuesto.
- Recuperación aumentada (RAG) ligera: usar `q8` (348 MB de proceso) o `yd-q4sf16` (195 MB de archivo) en servicios de embeddings de bajo coste con el modelo original de IBM como base.
- Búsqueda en navegador sin backend: ejecutar `fp16` o `yd-q4sf16` con onnxruntime-web y WebGPU/WASM para búsqueda semántica local en aplicaciones web o extensiones, sin enviar datos al servidor.
- Deduplicación y agrupamiento de documentos: calcular embeddings de grandes corpora y agrupar por similitud coseno para deduplicación, detección de temas recurrentes o curación de datasets.
- Clasificación de texto por similitud a prototipos: crear embeddings de etiquetas y asignar categorías mediante vecino más cercano; adecuado por su soporte multilingüe y disponibilidad en CPU.
- Sistemas de recomendación basados en contenido: representar ítems (artículos, noticias, productos) y usuarios como vectores para recuperación por similitud, ejecutando en NPU o GPU con TensorRT (`fp8`, `mxfp4`) en entornos con hardware dedicado.
- Moderación y detección de duplicados en foros multilingües: comparar mensajes por similitud para detectar spam o contenidos repetidos en múltiples idiomas con coste reducido en WASM o CPU.

## Benchmarks y rendimiento

Datos publicados en el repositorio (medidos en RTX 4070 Ti 12 GB + Intel i7-8700K con ONNX Runtime 1.29). Fidelidad = similitud coseno frente al grafo float32; tamaño = tamaño de un programa cargado (decoder fusionado o par separado, no ambos); velocidad = llamadas de todos los componentes sobre entradas grabadas.

| Precision | Tamano | Plataformas | Calidad (retrieval) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 624 MB | GPU, CPU, WebGPU, WASM | bitext-fr-en ndcg10 99,88 %; squad-en ndcg10 82,07 % | 66,0 runs/s (GPU) | 853 MB |
| fp8 | 313 MB | TensorRT, CUDA | bitext-fr-en ndcg10 99,75 %; squad-en ndcg10 81,55 % | 109,3 runs/s | 720 MB |
| int16 | 917 MB | NPU, CPU, WebNN, WASM | bitext-fr-en ndcg10 99,88 %; squad-en ndcg10 82,10 % | No disponible | No disponible |
| int8 | 917 MB | NPU, TensorRT, CPU, WebNN, WASM | Fidelidad frente a float32: 0,929 | 17,4 runs/s (CPU) | 908 MB |
| q8 | 312 MB | CPU, WASM | bitext-fr-en ndcg10 99,75 %; squad-en ndcg10 80,72 % | 17,7 runs/s | 348 MB |
| yd-q4sf16 | 195 MB | GPU, CPU, WebGPU, WASM | bitext-fr-en ndcg10 99,75 %; squad-en ndcg10 81,78 % | 58,4 runs/s (GPU) | 405 MB |
| q4f16 | 465 MB | GPU, CPU, WebGPU, WASM | bitext-fr-en ndcg10 99,63 %; squad-en ndcg10 82,33 % | 62,7 runs/s (GPU) | 659 MB |
| q4 | 865 MB | CPU, WASM | bitext-fr-en ndcg10 99,88 %; squad-en ndcg10 82,23 % | 14,8 runs/s | 864 MB |
| mxfp4 | 462 MB | TensorRT, CPU | bitext-fr-en ndcg10 99,75 %; squad-en ndcg10 81,85 % | No disponible | No disponible |

Notas: la velocidad y memoria de `fp8` son la mejora observada sobre `fp16` en TensorRT aplicada a la fila `fp16`. `mxfp4` almacena pesos en floats de 4 bits en bloques de 32 con una escala compartida (OCP Microscaling); el ONNX Runtime 1.29 de la máquina de pruebas no tenía kernels FP4, por lo que la calidad se midió decodificando los pesos a float16 y no se reporta velocidad ni memoria. No hay datos de benchmarks completos de MTEB en la información proporcionada.

## Requisitos de hardware

- VRAM o memoria de proceso según precisión (medida a carga ligera; lotes mayores o el pool por defecto de ONNX Runtime consumen más): `yd-q4sf16` ~405 MB, `q8` ~348 MB, `fp16` ~853 MB, `fp8` ~720 MB, `int8` ~908 MB, `q4` ~864 MB, `q4f16` ~659 MB.
- Cabe en cualquier GPU de consumo: la medición de referencia se hizo en una RTX 4070 Ti de 12 GB con todas las precisiones; por tamaño también cabe en GPUs con 2-4 GB para `yd-q4sf16`, `q8` y `fp16`. En CPU es viable en portátiles y equipos de escritorio.
- GPU recomendadas según caso: TensorRT/CUDA para `fp8` y `mxfp4` (GPU con soporte FP4 para aprovechar `mxfp4`); CUDA genérica para `fp16` y `q4f16`; NPU con `int16` e `int8`; WebGPU para navegador con `fp16`, `q4f16` y `yd-q4sf16`.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, Web, WebGPU, WebNN), transformers.js, onnxruntime-web 1.30 o posterior (importar `onnxruntime-web/webgpu` para el proveedor WebGPU actual), text-embeddings-inference, endpoints compatibles y cualquier runtime compatible con ONNX.
- Rendimiento estimado: hasta 109,3 runs/s en `fp8` (según la nota de derivación desde `fp16`), 66,0 runs/s en `fp16` GPU, 62,7 en `q4f16`, 58,4 en `yd-q4sf16` GPU y ~15-18 runs/s en las precisiones orientadas a CPU (`q8`, `q4`, `int8`) con el i7-8700K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Estado |
|---|---|---|---|---|---|---|
| Este repo (granite-embedding-311m-multilingual-r2-ONNX) | 311 M | No disponible | 52 | Apache 2.0 | ONNX (9 precisiones) | Publicado, 111 descargas |
| ibm-granite/granite-embedding-311m-multilingual-r2 | 311 M | No disponible | 52 | Apache 2.0 | Pesos originales (formato no disponible) | Modelo base del repo |
| Otros modelos de embeddings ONNX cuantizados | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos públicos comparativos (evaluaciones cruzadas, latencias en hardware idéntico, MTEB completo) frente a terceros en la información proporcionada.

## Limitaciones y advertencias

- El modelo es solo de embeddings: no genera texto ni realiza razonamiento, tool calling o agentes.
- La calidad se presenta mediante ndcg10 en dos tareas de retrieval y fidelidad coseno frente a float32; no se han publicado resultados completos de MTEB en esta información.
- El grafo float32 de referencia no está publicado; solo se distribuyen versiones cuantizadas.
- En navegador, la importación simple de `onnxruntime-web` mantiene el proveedor WebGPU antiguo: las capas 8-bit (`yd-q4sf16`) no cargan y algunos grafos `fp16` dan salidas incorrectas; es necesario `onnxruntime-web/webgpu` 1.30 o posterior.
- `mxfp4` está destinado a GPUs con cómputo FP4; en CPU no dispone de kernels que aceleren su ejecución en ONNX Runtime 1.29.
- Las mediciones de memoria corresponden a carga ligera; en producción con lotes grandes o el pool de memoria por defecto del runtime, el consumo será mayor, por lo que conviene ajustar el batch y el pool de memoria.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de recuperaciones irrelevantes por problemas de dominio o idiomas de baja representación; la cobertura no está cuantificada.
- Sesgos del modelo base (IBM Granite) no documentados en el repositorio.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de licencia; conviene conservar el aviso.
- El repositorio ocupa 6,3 GB por contener todas las precisiones; si solo se necesita una, descargar ficheros individuales en lugar del clon completo.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/granite-embedding-311m-multilingual-r2-ONNX
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-311m-multilingual-r2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- OCP Microscaling (referencia mxfp4): no disponible en la información proporcionada
- Paper, blog, demo o repositorio adicional: no disponible en la información proporcionada
