# Younicorn/granite-embedding-311m-multilingual-r2-ONNX

## Resumen

`Younicorn/granite-embedding-311m-multilingual-r2-ONNX` es la conversión a ONNX del modelo de embeddings de texto `ibm-granite/granite-embedding-311m-multilingual-r2`, publicado por IBM sobre arquitectura ModernBERT y entrenado para tareas de recuperación de información y similitud semántica multilingüe. El repositorio lo mantiene el usuario Younicorn y ofrece los grafos ONNX en nueve precisiones distintas dentro de un mismo espacio de nombres (`onnx/{componente}_{precisión}.onnx`), de modo que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos sin conversión previa.

El modelo encaja en la familia de "encoders" ligeros de 311 millones de parámetros orientados a búsqueda semántica, con vectores Matryoshka (recortables a dimensiones menores sin reentrenar) y cobertura de 52 idiomas. Su interés práctico radica en la variedad de formatos cuantizados: desde `fp16` (624 MB) hasta variantes de 4 bits como `yd-q4sf16` (195 MB), pasando por `fp8`, `int8`, `int16`, `mxfp4` y `q4f16`, lo que permite desplegar el mismo modelo en GPU de escritorio, CPU, NPU, WebGPU o WASM en el navegador.

Es relevante ahora porque la cuantización ONNX de un modelo de IBM de licencia Apache 2.0 facilita la inferencia local y en el navegador con calidad verificada frente al grafo de referencia en float32 (fidelidad coseno entre 0.929 y 1.000 según la precisión). Los grafos float32 originales son la referencia de construcción, pero no se publican.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer bidireccional con embeddings tipo decoder) |
| Parámetros totales | 311 M (según el identificador del modelo) |
| Parámetros activos | N/A (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp16, fp8 (W8A8), int16 (A16W8), int8 estático (W8A8), q8 dinámico, yd-q4sf16 (4.5 bits promedio, cómputo fp16), q4f16, q4 (fp32 compute), mxfp4 (bloques de 32) |
| Idiomas soportados | 52 idiomas: ar, az, bg, bn, ca, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr, hu, id, is, it, ja, ka, kk, km, ko, lt, lv, mr, ms, nl, no, pl, pt, ro, ru, sk, sl, sq, sr, sv, sw, te, th, tl, tr, uk, ur, uz, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`*.onnx` + `*.onnx_data` externos) |

## Arquitectura y entrenamiento

El modelo base es `granite-embedding-311m-multilingual-r2`, un encoder ModernBERT de IBM. ModernBERT sustituye la atención completa clásica por atención alternando bloques locales y globales, mejora la eficiencia de memoria y longitud de secuencia frente a BERT, y añade embeddings rotatorios (RoPE). La familia `granite-embedding` está entrenada con objetivos de recuperación contrastiva y similitud de frases, evaluada en MTEB, y con soporte de técnicas Matryoshka: un mismo vector de salida puede truncarse a dimensiones menores manteniendo la búsqueda razonable.

El proceso de entrenamiento, tokens, composición de datos, uso de RLHF/DPO y datos cuantitativos de la pipeline no están detallados en la información disponible de la ficha. Los únicos datos de calidad medidos y publicados aquí corresponden a la cuantización ONNX, con la fidelidad coseno frente al grafo float32 como métrica clave: `fp16` (1.000), `fp8` (0.994), `int16` (0.998), `int8` estático (0.929, el peor de la tabla), `q8` (0.997), `yd-q4sf16` (0.983), `q4f16` (0.975), `q4` (0.965) y `mxfp4` (0.963, medido decodificando los pesos MXFP4 a float16 ante la ausencia de kernel nativo en ONNX Runtime 1.29).

## Capacidades

- Generación de embeddings de texto multilingüe para similitud semántica y recuperación (retrieval).
- Extracción de características (pipeline `feature-extraction`).
- Embeddings Matryoshka, truncables a dimensiones reducidas.
- Cobertura de 52 idiomas, incluidos español, catalán, inglés, francés, alemán, árabe, hindi, chino, japonés, coreano y tailandés.
- Ejecutable en CPU, GPU (CUDA/TensorRT), WebGPU y WASM.
- Ejecución en navegador con onnxruntime-web 1.30 o superior (proveedor WebGPU propio; `yd-q4sf16` y algunos `fp16` requieren ese proveedor, ya que el `onnxruntime-web` clásico falla con ellos).
- Compatible con `text-embeddings-inference` (tags del repo) y endpoints.
- No es un modelo generativo: no hace chat, razonamiento generativo, tool calling ni agentes.

## Casos de uso

- Búsqueda semántica en catálogos multilingües: indexar productos o artículos en 52 idiomas y recuperar por similitud coseno consulta-documento, usando el grafo `q8` o `yd-q4sf16` sobre CPU/Hugging Face Inference Endpoints.
- RAG para asistentes documentales: generar embeddings de trozos (chunks) y consultas, almacenar los vectores en un motor como FAISS o pgvector y obtener pasajes relevantes antes de pasarlos a un LLM.
- Clustering y deduplicación de contenidos: agrupar noticias, tickets o reseñas por similitud semántica; la variante `yd-q4sf16` (195 MB) permite procesar lotes grandes en una máquina de 12 GB sin agotar memoria.
- Búsqueda en el navegador: desplegar el modelo en una extensión o web con onnxruntime-web y WebGPU para clasificar o recomendar localmente, sin enviar los datos a un servidor.
- Sistemas de detección de duplicados en bases multilingües (por ejemplo, soporte de usuarios en castellano, catalán y portugués) aprovechando la cobertura idiomática.
- Enrutado de consultas y filtrado previo: decidir a qué servicio o índice enviar una pregunta antes de invocar un LLM, ahorrando coste computacional.
- Evaluación de calidad y benchmarking de pipelines propios: usar `fp16` como referencia (fidelidad 1.000) y comparar variantes cuantizadas en las métricas de retrieval publicadas (bitext-fr-en y squad-en).

## Benchmarks y rendimiento

La ficha no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MTEB) en la información disponible. La model card sí publica métricas de calidad para la cuantización ONNX en dos tareas de recuperación (ndcg@10):

| Precisión | Tamaño | bitext-fr-en ndcg10 | squad-en ndcg10 | Fidelidad vs fp32 | Velocidad (entorno medido) | Memoria |
|---|---|---|---|---|---|---|
| fp16 | 624 MB | 99.88 % | 82.07 % | 1.000 | 66.0 runs/s (GPU) | 853 MB |
| fp8 | 313 MB | 99.75 % | 81.55 % | 0.994 | 109.3 runs/s (TensorRT) | 720 MB |
| int16 | 917 MB | 99.88 % | 82.10 % | 0.998 | no disponible | no disponible |
| int8 | 917 MB | no disponible | no disponible | 0.929 | 17.4 runs/s (CPU) | 908 MB |
| q8 | 321 MB | 99.75 % | 80.72 % | 0.997 | 5.0 runs/s | 355 MB |
| yd-q4sf16 | 195 MB | 99.75 % | 81.78 % | 0.983 | 58.4 runs/s (GPU) | 405 MB |
| q4f16 | 465 MB | 99.63 % | 82.33 % | 0.975 | 62.7 runs/s (GPU) | 659 MB |
| q4 | 865 MB | 99.88 % | 82.23 % | 0.965 | 14.8 runs/s | 864 MB |
| mxfp4 | 462 MB | 99.75 % | 81.85 % | 0.963 | no disponible | no disponible |

Mediciones realizadas en una NVIDIA RTX 4070 Ti (12 GB) y una Intel i7-8700K con ONNX Runtime 1.29. No se proporcionan resultados comparativos con otros modelos de embeddings.

## Requisitos de hardware

- VRAM estimada: desde los 405 MB de `yd-q4sf16` hasta los 908 MB de `int8` o los 853 MB de `fp16` en carga ligera; un lote grande o el pool de memoria por defecto de ONNX Runtime aumentan el consumo.
- GPU recomendadas: cualquier GPU consumer con CUDA (RTX 4070 Ti, RTX 4090, etc.) ejecuta `fp16`, `q4f16` y `yd-q4sf16`; las densas de 8 bits requieren TensorRT o CUDA. `mxfp4` está pensado para GPUs con cómputo FP4, no para CPU.
- Cabe ampliamente en GPU consumer: el tamaño máximo de un grafo en la tabla es 917 MB (`int8`/`int16`).
- Despliegue: ONNX Runtime (Python, C++, C#), TensorRT, onnxruntime-web (WebGPU y WASM 1.30+), WebNN, NPU; el repositorio está marcado como compatible con `text-embeddings-inference` y endpoints.
- Latencia y throughput por precisión (un "run" es una llamada de todos los componentes sobre entradas grabadas): `fp8` 109.3 runs/s, `fp16` 66.0 runs/s, `q4f16` 62.7 runs/s, `yd-q4sf16` 58.4 runs/s, `int8` 17.4 runs/s en CPU, `q4` 14.8 runs/s, `q8` 5.0 runs/s.

## Comparativa con modelos similares

No se dispone de comparativa directa publicada en la información de la ficha. La fila siguiente resume la referencia frente a su modelo base:

| Modelo | Parámetros | Contexto | Calidad publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/granite-embedding-311m-multilingual-r2-ONNX | 311 M | no disponible | ndcg10 82.07 % en squad-en (fp16) | Apache 2.0 | Solo Hugging Face, 9 precisiones ONNX |
| ibm-granite/granite-embedding-311m-multilingual-r2 | 311 M | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face (original PyTorch/Safetensors) |
| Alternativas de la misma tarea (p. ej. modelos de embeddings multilingües de ~300 M) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos: no hay documentación sobre sesgos en la ficha; al ser un modelo entrenado con datos web y multilingües, son esperables sesgos de dominio y culturales.
- Alucinación: al no ser un modelo generativo, no produce texto libre pero puede devolver recuperaciones irrelevantes si los embeddings de dominio no se parecen a los del entrenamiento.
- `int8` estático pierde bastante calidad (fidelidad 0.929 frente a 1.000 de `fp16`): si la búsqueda es sensible al ranking, conviene evitar esa variante.
- `mxfp4` no tiene medición real de velocidad ni memoria en ONNX Runtime 1.29; su calidad se midió con pesos decodificados a float16. Requiere GPUs con cómputo FP4 para aceleración real.
- En navegador, el `onnxruntime-web` clásico no carga `yd-q4sf16` y puede producir salidas erróneas en algunos grafos `fp16`; es obligatorio `onnxruntime-web/webgpu` 1.30 o superior para el proveedor WebGPU.
- La longitud máxima de contexto no está publicada en la ficha; los grafos float32 de referencia no se distribuyen.
- Licencia Apache 2.0: uso comercial permitido con atribución, sin restricciones adicionales documentadas.

## Enlaces

- Repositorio principal: https://huggingface.co/Younicorn/granite-embedding-311m-multilingual-r2-ONNX
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-311m-multilingual-r2
- Página del fabricante del modelo base: no disponible
- Paper y blog del modelo base: no disponible en la información proporcionada
- Demo: no disponible
