# Younicorn/multilingual-e5-base-ONNX

## Resumen

`Younicorn/multilingual-e5-base-ONNX` es una exportación a formato ONNX del modelo de embeddings de frases `intfloat/multilingual-e5-base`, publicado por el usuario Younicorn. Se trata de un encoder basado en XLM-RoBERTa orientado a la similitud semántica entre frases y a la recuperación de información multilingüe, con soporte para más de 90 idiomas. El repositorio empaqueta en un único lugar varias precisiones (fp16, int16, q4f16 y una cuantización dinámica propietaria denominada yd-q4sf16) para ejecutarse con ONNX Runtime en Python, C++, C#, WebGPU y WASM.

La relevancia de esta ficha radica en que permite desplegar un modelo de embeddings multilingüe en entornos donde no hay soporte nativo de PyTorch o Transformers, como navegadores, aplicaciones de escritorio o dispositivos con NPU. El repositorio ocupa 2,3 GB e incluye el grafo ONNX junto con sus pesos externos (`*.onnx_data`). La licencia es MIT, heredada del modelo base, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer) |
| Parametros totales | no disponible (modelo base multilingual-e5-base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), q4f16 y yd-q4sf16 (4,5 bits en promedio) |
| Idiomas soportados | más de 90 idiomas (af, am, ar, as, az, be, bg, bn, br, bs, ca, cs, cy, da, de, el, en, eo, es, et, eu, fa, fi, fr, fy, ga, gd, gl, gu, ha, he, hi, hr, hu, hy, id, is, it, ja, jv, ka, kk, km, kn, ko, ku, ky, la, lo, lt, lv, mg, mk, ml, mn, mr, ms, my, ne, nl, no, om, or, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, so, sq, sr, su, sv, sw, ta, te, th, tl, tr, ug, uk, ur, uz, vi, xh, yi, zh) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer basado en XLM-RoBERTa, entrenado por el equipo de intfloat como parte de la familia E5 (EmbEddings from bidirEctional Encoder rEpresentations). Está diseñado para producir representaciones vectoriales de frases y pasajes, orientadas a tareas de similitud semántica y recuperación. El repositorio de Younicorn no contiene información sobre el dataset de entrenamiento, el número de tokens ni si se aplicaron técnicas de RLHF o DPO; estos datos corresponden al modelo base `intfloat/multilingual-e5-base` y no se detallan aquí.

La contribución técnica de esta exportación es la conversión a ONNX con múltiples precisiones y una cuantización dinámica propia (`yd-q4sf16`, 4,5 bits de media con cómputo en float16). El autor indica que las variantes que perdían calidad o no aportaban ventajas fueron eliminadas, y que los grafos en float32 son la referencia de la que se construyen las demás precisiones, aunque no se publican.

## Capacidades

- Generación de embeddings de frases y pasajes para similitud semántica y recuperación de información.
- Soporte multilingüe en más de 90 idiomas, incluyendo español, inglés, francés, alemán, árabe, chino, hindi y muchos otros.
- Ejecución en múltiples backends mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU y WASM.
- Compatible con Sentence Transformers y con la librería `text-embeddings-inference`.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Compatible con endpoints de Hugging Face (etiqueta `endpoints_compatible`).

## Casos de uso

- Búsqueda semántica multilingüe: el modelo puede indexar documentos en varios idiomas y recuperar los más relevantes para una consulta en otro idioma, gracias a su entrenamiento multilingüe y a la salida de embeddings normalizados.
- Sistemas de recomendación de contenido: se pueden calcular similitudes entre ítems (artículos, productos, noticias) para sugerir contenido relacionado, usando la precisión `q4f16` o `yd-q4sf16` para reducir el consumo de memoria.
- Clasificación de texto por similitud: asignar etiquetas comparando el embedding de un texto con los embeddings de descripciones de categorías, sin necesidad de entrenar un clasificador específico.
- Deduplicación de documentos: detectar textos casi idénticos o paráfrasis en corpus multilingües comparando embeddings con un umbral de similitud coseno.
- RAG (Retrieval-Augmented Generation) en el navegador: desplegar el modelo con `onnxruntime-web` y WebGPU para hacer recuperación semántica local sin servidor, útil en aplicaciones web con requisitos de privacidad.
- Moderación de contenido: comparar mensajes de usuarios con listas de ejemplos de contenido no deseado en varios idiomas para filtrar automáticamente.
- Agrupamiento (clustering) de documentos: generar embeddings de un corpus y aplicar clustering para organizar grandes volúmenes de texto por temática.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad (similitud coseno de las salidas respecto al grafo float32) y de rendimiento en una RTX 4070 Ti (12 GB) con un Intel i7-8700K y ONNX Runtime 1.29:

| Precision | Tamano | Calidad (retrieval bitext-fr-en ndcg10) | Calidad (retrieval squad-en ndcg10) | Velocidad (GPU) | Memoria |
|---|---|---|---|---|---|
| fp16 | 555 MB | 99,29 % | 89,29 % | 2715,2 queries/s | 745 MB |
| int16 | 856 MB | 99,15 % | 89,33 % | no disponible | no disponible |
| yd-q4sf16 | 174 MB | 99,01 % | 89,95 % | 2702,2 queries/s | 389 MB |
| q4f16 | 433 MB | 99,17 % | 88,15 % | 2580,3 queries/s | 486 MB |

No se han publicado resultados de benchmarks estándar (MMLU, MTEB, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 389 MB (yd-q4sf16) y 745 MB (fp16) en carga ligera, según las mediciones del autor.
- GPU recomendadas: el autor midió con una NVIDIA RTX 4070 Ti (12 GB); cualquier GPU con soporte CUDA puede ejecutar las variantes fp16, q4f16 y yd-q4sf16.
- Cabe en GPU de consumo: sí, incluso en GPUs con 4 GB o menos, usando yd-q4sf16 (174 MB de pesos, 389 MB de proceso).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), `onnxruntime-web` (WebGPU y WASM, versión 1.30 o superior para WebGPU), transformers.js, y `text-embeddings-inference`.
- Latencia y throughput estimados: 2715,2 queries/s en GPU para fp16, 2702,2 queries/s para yd-q4sf16 y 2580,3 queries/s para q4f16, medidos en RTX 4070 Ti.
- La variante int16 está orientada a NPU, CPU, WebNN y WASM; no se publicaron métricas de velocidad ni memoria para ella.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/multilingual-e5-base-ONNX | no disponible (base multilingual-e5-base) | no disponible | más de 90 | MIT | ONNX (fp16, int16, q4f16, yd-q4sf16) |
| intfloat/multilingual-e5-base | no disponible | no disponible | más de 90 | MIT | PyTorch / safetensors |
| intfloat/multilingual-e5-large | no disponible | no disponible | más de 90 | MIT | PyTorch / safetensors |

No se dispone de datos de benchmarks comparativos en la información proporcionada para comparar el rendimiento frente a estas alternativas.

## Limitaciones y advertencias

- El modelo es un encoder de embeddings, no un modelo generativo: no produce texto ni responde preguntas directamente.
- Riesgo de alucinación: no aplica en el sentido generativo, pero los embeddings pueden producir similitudes engañosas en textos cortos o ambiguos.
- Limitaciones de contexto: la longitud máxima de secuencia no está documentada en esta ficha; se debe consultar el modelo base.
- La cuantización yd-q4sf16 es una técnica propietaria del autor; su comportamiento fuera de las condiciones medidas no está garantizado.
- En navegador, la variante `yd-q4sf16` requiere `onnxruntime-web` 1.30 o superior con el proveedor WebGPU; con la importación antigua (`onnxruntime-web` sin `/webgpu`) las capas de 8 bits no cargan y algunos grafos fp16 dan salidas incorrectas.
- La licencia MIT permite uso comercial, pero se recomienda revisar los términos del modelo base `intfloat/multilingual-e5-base`.
- El repositorio no incluye los grafos float32 de referencia, solo las precisiones cuantizadas.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/multilingual-e5-base-ONNX
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-base
- Repositorio de Sentence Transformers: no disponible en la información proporcionada
- Paper de E5: no disponible en la información proporcionada
