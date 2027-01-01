# Younicorn/multilingual-e5-large-ONNX

## Resumen

`Younicorn/multilingual-e5-large-ONNX` es una conversión a formato ONNX del modelo de embeddings `intfloat/multilingual-e5-large`, una variante multilingüe de XLM-RoBERTa diseñada para recuperación de información y similitud semántica. El autor, Younicorn, publica en un único repositorio gráficos ONNX en siete precisiones distintas (`fp16`, `fp8`, `int16`, `q8`, `yd-q4sf16`, `q4f16` y `mxfp4`), lo que permite ejecutar el modelo tanto en GPU/NPU como en CPU, navegador (WebGPU/WASM) o dispositivos de borde sin depender de PyTorch.

La propuesta resuelve un problema práctico: el modelo original requiere el runtime Transformer con decenas de miles de millones de operaciones en float32, mientras que estos gráficos ONNX con cuantización dinámica reducen el peso a entre 351 MB y 1.332 MB según la variante, con pérdidas de fidelidad frente al float32 de entre el 0,1% y el 4,5% (coseno). Es relevante ahora porque facilita desplegar búsqueda semántica multilingüe en producción y en cliente (navegador) usando ONNX Runtime 1.29/1.30 sin infraestructura dedicada.

El repositorio tiene 98 descargas y 0 likes en el momento de consulta, con un tamaño total de 6,5 GB (la suma de todas las variantes). La licencia es MIT, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder) con pooling para sentence-embeddings |
| Parámetros totales | 560 M (heredados de intfloat/multilingual-e5-large; no se indica recuento explícito en la model card) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card no lo indica) |
| Tipos de cuantización | fp16, fp8 (E4M3 W8A8), int16 (A16W8), q8 (int8 dinámico), yd-q4sf16 (4,5 bits medios, cómputo fp16), q4f16 (4 bits, cómputo fp16), mxfp4 (float4 en bloques de 32) |
| Idiomas soportados | 94 idiomas (multilingüe; af, am, ar, as, az, be, bg, bn, br, bs, ca, cs, cy, da, de, el, en, eo, es, et, eu, fa, fi, fr, fy, ga, gd, gl, gu, ha, he, hi, hr, hu, hy, id, is, it, ja, jv, ka, kk, km, kn, ko, ku, ky, la, lo, lt, lv, mg, mk, ml, mn, mr, ms, my, ne, nl, no, om, or, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, so, sq, sr, su, sv, sw, ta, te, th, tl, tr, ug, uk, ur, uz, vi, xh, yi, zh) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); nombres `onnx/{component}_ {precision}.onnx` |

## Arquitectura y entrenamiento

El modelo base `intfloat/multilingual-e5-large` emplea un transformer encoder XLM-RoBERTa de 560 M de parámetros (24 capas, 1024 de dimensión de embedding, 16 cabezas) entrenado por Microsoft sobre texto multilingüe en 100 idiomas. La variante E5 lo especializa para embeddings de oración mediante preentrenamiento con pares texto-texto etiquetados como "companion" y "query/passage" (objetivo mixto de similitud). No se dispone de datos detallados de composición del dataset ni de si se empleó RLHF o DPO en el modelo base en la información proporcionada.

La conversión de Younicorn no altera la arquitectura: produce gráficos ONNX equivalentes con pesos externos que cualquier runtime ONNX (Python, C++, C#, transformers.js, onnxruntime-web 1.30+) puede cargar. La innovación relevante está en las precisiones: `yd-q4sf16` ("Youni Dynamic") usa 4,5 bits medios con cómputo fp16 y reduce el tamaño a 351 MB manteniendo una fidelidad de coseno de 0,981 frente a float32; `mxfp4` usa float4 OCP Microscaling en bloques de 32 con escala compartida, orientado a GPUs con cómputo FP4. Las variantes con peor calidad fueron eliminadas y los gráficos float32 de referencia no se publican.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica, recuperación de información y clustering, en modo `query` o `passage` según la convención E5.
- Similitud de oraciones y comparación semántica entre pares de textos (etiqueta `sentence-similarity`).
- Multilingüe real: 94 idiomas según la model card, con capacidad de comparación entre idiomas (por ejemplo, consulta en español contra pasajes en inglés).
- Integración con Sentence Transformers y con `text-embeddings-inference` (el repo declara `endpoints_compatible`), por lo que expone una API compatible con TEI.
- Ejecución en navegador con WebGPU y WASM mediante onnxruntime-web 1.30 o superior (se recomienda la importación `onnxruntime-web/webgpu` para WebGPU).
- Ejecución en CPU, GPU (CUDA/TensorRT), NPU y WebNN, según la precisión seleccionada.
- No es un modelo generativo: no soporta tool calling, agentes, visión, audio ni razonamiento multi-paso generativo.

## Casos de uso

- Búsqueda semántica multilingüe en backend: desplegar `fp16` o `q8` con ONNX Runtime o vLLM/TEI para indexar documentos y consultar en 94 idiomas, sirviendo `ndcg10` de 91-99% en los benchmarks publicados.
- Motor de recuperación en navegador (RAG cliente): usar `yd-q4sf16` (351 MB) con WebGPU y onnxruntime-web 1.30 para búsqueda semántica local sin enviar datos al servidor.
- Deduplicación y clustering de corpora: calcular embeddings de millones de documentos con `q4f16` o `q8` en CPU para agrupar noticias o tickets por similitud.
- Filtrado de contenido y moderación: comparar embeddings de mensajes contra conjuntos de frases de referencia en varios idiomas para detectar temas sensibles sin un modelo generativo.
- Re-ranking de resultados de búsqueda léxica (BM25): recalcular la similitud semántica de los top-k resultados con el tokenizador E5 (`query: ...` / `passage: ...`) en una sola pasada por lote.
- Enrutamiento de consultas y clasificación zero-shot: embedder prototipos de clases y clasificar peticiones por proximidad coseno para dirigir la petición a un flujo o agente concreto.
- Recomendación de contenido y comparación de similitud entre artículos, productos o perfiles técnicos en aplicaciones multilingües.

## Benchmarks y rendimiento

La model card publica metricas de calidad y fidelidad por precisión, medidas en una RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29:

| Precisión | Tamaño | ndcg10 bitext-fr-en | ndcg10 squad-en | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp16 | 1.118 MB | 99,88 % | 91,91 % | 1,000 | 1.245,7 queries/s (GPU) | 1.275 MB |
| fp8 | 561 MB | 99,83 % | 91,50 % | 0,989 | 1.565,0 queries/s | 993 MB |
| int16 | 1.332 MB | 99,83 % | 91,74 % | 0,999 | No medida | No medida |
| q8 | 595 MB | 99,66 % | 91,01 % | 0,999 | 17,5 queries/s (CPU) | 609 MB |
| yd-q4sf16 | 351 MB | 99,71 % | 91,44 % | 0,981 | 1.354,9 queries/s (GPU) | 555 MB |
| q4f16 | 684 MB | 99,54 % | 91,23 % | 0,964 | 1.228,5 queries/s (GPU) | 873 MB |
| mxfp4 | 675 MB | 99,63 % | 90,91 % | 0,955 | No medida | No medida |

Nota del autor: la velocidad y memoria de `fp8` corresponden a la ganancia sobre `fp16` en TensorRT aplicada a la fila de `fp16`. La calidad de `mxfp4` se midió decodificando los mismos pesos a float16, porque ONNX Runtime 1.29 no dispone de kernels para cómputo float4 en la máquina de pruebas.

No se publican resultados en la ficha para MMLU, HumanEval, GSM8K ni benchmarks generativos, ya que el modelo no es generativo; las métricas disponibles son de recuperación (ndcg10) y de fidelidad numérica frente a float32.

## Requisitos de hardware

- VRAM/RAM en inferencia: entre 351 MB y 1.332 MB de pesos según la precisión; el proceso ligero clase UQ de ONNX Runtime consume entre 555 MB y 1.275 MB en `yd-q4sf16` y `fp16` respectivamente.
- GPU recomendadas:
  - RTX 4070 Ti (12 GB): referencia medida por el autor; todas las variantes caben con margen amplio.
  - Cualquier GPU CUDA con >2 GB de VRAM para `fp16`/`yd-q4sf16`/`q4f16`.
  - GPUs con cómputo FP4 (por ejemplo, Blackwell) para `mxfp4`.
  - GPUs con TensorRT y soporte FP8 para `fp8`.
- Consumer GPU: sí, cabe en GPUs de gama media y baja (RTX 3060 6 GB, RTX 4060 8 GB), incluso en iGPU mediante WebGPU/WASM para `yd-q4sf16`.
- CPU: `q8` corre en CPU a 17,5 queries/s en i7-8700K (memoria 609 MB en `q8`); `int16` está orientado a NPU/CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++ y C#), onnxruntime-web 1.30 o superior (WebGPU/WASM), `text-embeddings-inference` (el repo aparece como `endpoints_compatible`), TensorRT (para `fp8`), WebNN (para `int16`).
- Latencia y throughput: en GPU (RTX 4070 Ti, ONNX Runtime 1.29) las variantes fp16 e int4 rondan 1.200-1.570 queries/s. No hay datos publicados de latencia por petición individual.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato/Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/multilingual-e5-large-ONNX | 560 M | No disponible en la model card | 94 | MIT | ONNX, 7 precisiones, 6,5 GB total |
| intfloat/multilingual-e5-large (original) | 560 M | No disponible en la model card | 94 | MIT | Safetensors/PyTorch en Hugging Face |
| intfloat/multilingual-e5-base | 278 M | No disponible en la model card | 94 | MIT | Safetensors/PyTorch en Hugging Face |
| BGE-M3 (BAAI) | ~560 M | 8.192 (según su model card pública) | Multilingüe (100+) | MIT | PyTorch/Safetensors |

La comparativa se limita a parámetros, disponibilidad y licencia: la model card consultada no publica el ndcg10 de los modelos alternativos, por lo que no se puede contrastar calidad directamente con los benchmarks mostrados.

## Limitaciones y advertencias

- Es un modelo de embeddings, no un generador: no produce texto, no ejecuta agentes ni tool calling.
- Riesgo de alucinación semántica: en bases heterogéneas o dominios muy específicos puede confundir fragmentos por proximidad léxica implícita en XLM-RoBERTa; el ndcg10 de `squad-en` (90-92 %) es sensiblemente inferior al de `bitext-fr-en` (99,5-99,9 %).
- La cuantización a 4 bits reduce la fidelidad a float32 hasta 0,955 (`mxfp4`) o 0,964 (`q4f16`); en tareas de recuperación estricta conviene usar `fp16`, `int16` o `q8`.
- La model card no indica la longitud de contexto del modelo base ni cómo se trunca la entrada, por lo que no se puede garantizar comportamiento en textos largos sin consultar la documentación de `intfloat/multilingual-e5-large`.
- `mxfp4` no dispone de kernels en ONNX Runtime 1.29 para ejecución FP4; hay que cargarlo en FP4 o ejecutarlo decodificado a fp16 y, en ese caso, no se han publicado cifras de velocidad ni consumo de memoria.
- El uso de `yd-q4sf16` y los gráficos fp16 en WebGPU requiere onnxruntime-web 1.30 o superior; con la importación antigua (`onnxruntime-web` plano) el proveedor WebGPU puede fallar en capas de 8 bits.
- En producción, el autor advierte de que un batch mayor o la memoria pool por defecto de ONNX Runtime incrementa el uso de RAM/VRAM respecto a las cifras publicadas.
- Licencia MIT heredada del modelo base: sin restricciones comerciales conocidas, pero con la obligación habitual de conservar el aviso de copyright.
- El repositorio tiene 98 descargas y 0 likes en el momento de la consulta; la disponibilidad de soporte comunitario es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/multilingual-e5-large-ONNX
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-large
- Model card del modelo base (referenciada en la ficha original): https://huggingface.co/intfloat/multilingual-e5-large
