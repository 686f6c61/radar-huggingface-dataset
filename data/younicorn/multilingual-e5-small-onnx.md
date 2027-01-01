# Younicorn/multilingual-e5-small-ONNX

## Resumen

`Younicorn/multilingual-e5-small-ONNX` es una redistribución en formato ONNX del modelo de embeddings `intfloat/multilingual-e5-small`, una variante multilingüe de la familia E5 orientada a similitud semántica de frases y recuperación de información. El autor, Younicorn, no entrena un modelo nuevo: exporta los grafos ONNX del modelo base en múltiples precisiones (fp16, fp8, int16, q8, yd-q4mf16 y mxfp4) y los publica en un único repositorio para que cualquier runtime de ONNX Runtime los cargue directamente.

El problema que resuelve es el despliegue: el modelo original se distribuye en PyTorch, mientras que esta versión ofrece grafos listos para ONNX Runtime en CPU, GPU CUDA/TensorRT, NPU, WebGPU y WASM, con tamaños que van de 79 MB a 407 MB según la precisión. Es relevante para desarrolladores que necesitan embeddings multilingües en entornos sin PyTorch, navegador o edge, o que quieren reducir el consumo de memoria sin perder fidelidad respecto al grafo float32.

El modelo base es un BERT pequeño (arquitectura encoder) con 118 millones de parámetros y una ventana de contexto de 512 tokens, entrenado con el objetivo de similitud contrastiva de E5. La información proporcionada no detalla hiperparámetros del entrenamiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), modelo base `intfloat/multilingual-e5-small` |
| Parametros totales | 118 millones (según el modelo base; no confirmado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base usa 512 tokens) |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q8 (int8 dinámico), yd-q4mf16 (4,85 bits de media, cómputo fp16), mxfp4 (4-bit float en bloques de 32) |
| Idiomas soportados | Multilingüe; la model card lista 95 códigos de idioma (af, am, ar, as, az, be, bg, bn, br, bs, ca, cs, cy, da, de, el, en, eo, es, et, eu, fa, fi, fr, fy, ga, gd, gl, gu, ha, he, hi, hr, hu, hy, id, is, it, ja, jv, ka, kk, km, kn, ko, ku, ky, la, lo, lt, lv, mg, mk, ml, mn, mr, ms, my, ne, nl, no, om, or, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, so, sq, sr, su, sv, sw, ta, te, th, tl, tr, ug, uk, ur, uz, vi, xh, yi, zh) |
| Licencia | MIT |
| Formato de pesos | ONNX (`onnx/{componente}_{precision}.onnx` con pesos externos `.onnx_data`), incompatibles con PyTorch/safetensors |

## Arquitectura y entrenamiento

Esta publicación no entrena un modelo: es una conversión del encoder BERT de `intfloat/multilingual-e5-small` a grafos ONNX en seis precisiones. Cada grafo se acompaña de pesos externos en ficheros `*.onnx_data`, de modo que un programa ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos sin depender de PyTorch. Para WebGPU y WASM en navegador se requiere onnxruntime-web 1.30 o posterior.

Las precisiones han sido cribadas por el autor: las variantes que perdían calidad o no aportaban mejora se eliminaron y no se listan. Los grafos float32 son la referencia sobre la que se construyen los demás y no se publican. La fidelidad se mide como similitud coseno de la salida frente al grafo float32 sobre entradas reales. Los datos de entrenamiento del modelo base, incluido el proceso de similitud contrastiva de E5, el volumen de tokens y la composición del corpus, no se detallan en la información disponible.

## Capacidades

- Generación de embeddings de frases y párrafos para tareas de similitud semántica (pipeline `sentence-similarity`).
- Recuperación de información y búsqueda semántica multilingüe en 95 idiomas, incluido español.
- Clasificación de pares de texto, deduplicación y agrupación semántica sobre vectores generados.
- Compatibilidad con `Sentence Transformers` y con `text-embeddings-inference` (tags del repositorio).
- Ejecución en navegador mediante onnxruntime-web con WebGPU (requiere versión 1.30 o posterior) y WASM.
- Ejecución en CPU, GPU CUDA/TensorRT, NPU (int16) y WebNN (int16) según la precisión elegida.
- No es un modelo generativo: no soporta chat, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Búsqueda semántica multilingüe en producción: generar embeddings de consultas y documentos con `q8` en CPU o `fp16` en GPU y almacenarlos en un índice vectorial (FAISS, Qdrant, pgvector); el multilingüismo permite indexar una vez y consultar en varios idiomas.
- Atención al cliente con base de conocimiento: recuperar pasajes relevantes de una FAQ a partir de la pregunta del usuario mediante similitud coseno, con fidelidad 0,999 frente a float32 en `q8`.
- Búsqueda en navegador sin backend: desplegar `yd-q4mf16` (79 MB) o `q8` (120 MB) con onnxruntime-web en WASM o WebGPU para búsqueda local en la aplicación cliente, evitando enviar consultas a un servidor.
- Deduplicación y clustering de corpus: calcular embeddings de millones de registros y agrupar por similitud para eliminar duplicados; `yd-q4mf16` rinde 2223,9 queries/s en GPU con 285 MB de memoria, adecuado para procesos por lotes.
- Recomendación semántica de contenidos: vectorizar catálogos de artículos o productos y recomendar ítems similares combinando metadatos con puntuación coseno, en entornos edge o contenedores sin PyTorch.
- Despliegue en edge o dispositivos con NPU: la variante `int16` (A16W8, 407 MB) está pensada para NPU, WebNN y WASM, útil en dispositivos con aceleración de enteros y restricciones de memoria.
- Servicios de embeddings autoalojados: servir el grafo con `text-embeddings-inference` o un programa propio de ONNX Runtime para APIs compatibles con endpoints de embeddings.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card, medidos en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precisión | Tamaño | ndcg10 bitext-fr-en | ndcg10 squad-en | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp16 | 235 MB | 97,17 % | 87,22 % | 1,000 | 3228,2 queries/s (GPU) | 441 MB |
| fp8 | 118 MB | 96,66 % | 87,51 % | 0,998 | 3976,3 queries/s | 384 MB |
| int16 | 407 MB | 97,30 % | 87,22 % | 1,000 | No disponible | No disponible |
| q8 | 120 MB | 98,38 % | 85,38 % | 0,999 | 186,2 queries/s | 149 MB |
| yd-q4mf16 | 79 MB | 97,32 % | 87,04 % | 0,999 | 2223,9 queries/s (GPU) | 285 MB |
| mxfp4 | 204 MB | 97,21 % | 86,74 % | 0,978 | No disponible | No disponible |

Notas del autor: la velocidad y memoria de `fp8` son la ganancia sobre `fp16` en TensorRT aplicada a la fila de `fp16`. En `mxfp4` no se pudo medir velocidad ni memoria porque ONNX Runtime 1.29 no dispone de kernel que compute float de 4 bits en la máquina de pruebas; la calidad se midió decodificando los mismos pesos a float16. Las celdas vacías corresponden a precisions no medidas en sus propias condiciones. No se han publicado resultados de MMLU, HumanEval ni GSM8K, que no aplican a un modelo de embeddings.

## Requisitos de hardware

- Memoria del proceso a carga ligera: entre 149 MB (`q8`, CPU) y 441 MB (`fp16`, GPU); el autor advierte de que lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: el autor midió con una NVIDIA RTX 4070 Ti (12 GB); `fp8` está orientado a TensorRT y CUDA, y `mxfp4` a GPUs que computen FP4. Cualquier GPU consumer con al menos 1 GB disponible puede ejecutar `fp16` o `yd-q4mf16`; los 12 GB de la 4070 Ti no son un requisito real, sino la máquina de pruebas.
- CPU: el autor midió con un Intel i7-8700K; `q8`, `int16` y `yd-q4mf16` están orientados a CPU compatible con WASM.
- Navegador: WebGPU y WASM requieren onnxruntime-web 1.30 o posterior; con el import `onnxruntime-web` antiguo, las capas de 8 bits de `yd-q4mf16` no cargan y algunos grafos `fp16` producen salidas incorrectas.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web, TensorRT, `text-embeddings-inference` y `Sentence Transformers`.
- Latencia y throughput: 3228,2 queries/s en GPU con `fp16`, 3976,3 queries/s con `fp8` en TensorRT y 186,2 queries/s en CPU con `q8`; no se han publicado latencias por query ni tamaños de lote asociados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| `Younicorn/multilingual-e5-small-ONNX` | 118 millones (modelo base) | No disponible (512 en el base) | 95 | MIT | ONNX en 6 precisiones |
| `intfloat/multilingual-e5-small` | 118 millones | 512 tokens | ~100 | MIT | PyTorch/safetensors en Hugging Face |
| `intfloat/multilingual-e5-base` | ~278 millones | 512 tokens | ~100 | MIT | PyTorch/safetensors en Hugging Face |
| `BAAI/bge-m3` | No disponible en la información proporcionada | No disponible | Multilingüe | No disponible | No disponible |

La ventaja específica de esta publicación frente al modelo base es la disponibilidad de grafos ONNX en varias precisiones con métricas de fidelidad y memoria medidas; en calidad bruta de retrieval, los ndcg10 publicados (85,38 %-98,38 %) corresponden al propio modelo base convertido, no a un modelo distinto. No se dispone de comparativas de rendimiento con e5-base ni con bge-m3 en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, código ni respuestas; solo embeddings. No debe evaluarse con benchmarks de generación.
- Riesgo de alucinación no aplica en sentido clásico, pero los rankings de similitud pueden devolver pasajes semánticamente cercanos y factualmente irrelevantes; conviene combinar con filtros léxicos o metadatos.
- La ventana de contexto no se especifica en la ficha; el modelo base está limitado a 512 tokens, por lo que textos más largos deben trocearse.
- El rendimiento en idiomas de bajos recursos incluidos en la lista de 95 códigos no está cuantificado en los benchmarks publicados (solo bitext-fr-en y squad-en).
- `mxfp4` no tiene velocidad ni memoria medidas en la máquina del autor; su uso en producción depende de disponer de kernels FP4, y su fidelidad a float32 es la más baja (0,978).
- Los grafos float32 de referencia no se publican; no es posible reproducir la medición de fidelidad desde el repositorio.
- En navegador, usar onnxruntime-web 1.30 o posterior; versiones anteriores dan salidas incorrectas con algunos grafos `fp16` y no cargan `yd-q4mf16`.
- La licencia MIT se hereda del modelo base; no hay restricciones comerciales conocidas, pero conviene verificar los términos del modelo `intfloat/multilingual-e5-small`.
- Repositorio con 108 descargas y 0 likes en el momento de la consulta: es una conversión de terceros, no mantenida por el autor original del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/multilingual-e5-small-ONNX
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
