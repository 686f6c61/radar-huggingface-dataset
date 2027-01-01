# Younicorn/multilingual-e5-base-ONNX

## Resumen

multilingual-e5-base-ONNX es la exportación a formato ONNX de intfloat/multilingual-e5-base, un modelo de embeddings de frases basado en XLM-RoBERTa con 278 millones de parámetros, entrenado para similitud semántica y recuperación de información multilingüe. Lo publica el usuario Younicorn en Hugging Face y se caracteriza por ofrecer todas las precisiones en un único repositorio (`onnx/{componente}_{precision}.onnx`), de modo que cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlas directamente. La relevancia principal es práctica: quien necesite un encoder multilingüe para RAG, búsqueda semántica o clustering sin depender de PyTorch, ahora dispone de variantes cuantizadas (fp16, int16, q4f16 y la propietaria yd-q4sf16) con fidelidad medida respecto al grafo float32 de referencia.

El objetivo del modelo es producir representaciones vectoriales de frases y documentos en más de 90 idiomas para tareas de búsqueda semántica, similitud y clasificación. La variante q4f16 pesa 433 MB y la yd-q4sf16 solo 174 MB, con rendimientos medidos en una RTX 4070 Ti de 12 GB superando las 2500 queries por segundo, lo que la hace apta para despliegues en navegador (WebGPU/WASM) y en máquinas sin GPU dedicada. Actualmente el repositorio acumula 116 descargas y 0 likes, y fue actualizado el 31 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder XLM-RoBERTa (12 capas, 768 de dimensión, 12 cabezas) |
| Parametros totales | 278 millones (corresponde a intfloat/multilingual-e5-base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (según la configuración de XLM-RoBERTa del modelo base) |
| Tipos de cuantizacion | fp16, int16 (A16W8), q4f16 (4 bits, cómputo fp16), yd-q4sf16 (Youni Dynamic, 4.5 bits promedio, cómputo fp16) |
| Idiomas soportados | Más de 90 (af, am, ar, as, az, be, bg, bn, br, bs, ca, cs, cy, da, de, el, en, eo, es, et, eu, fa, fi, fr, fy, ga, gd, gl, gu, ha, he, hi, hr, hu, hy, id, is, it, ja, jv, ka, kk, km, kn, ko, ku, ky, la, lo, lt, lv, mg, mk, ml, mn, mr, ms, my, ne, nl, no, om, or, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, so, sq, sr, su, sv, sw, ta, te, th, tl, tr, ug, uk, ur, uz, vi, xh, yi, zh) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tamano del repositorio | 2,3 GB |
| Libreria | onnx (compatible con text-embeddings-inference y endpoints) |
| Pipeline | sentence-similarity |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura XLM-RoBERTa del base intfloat/multilingual-e5-base: un encoder transformer de 12 capas, dimensión oculta de 768 y 12 cabezas de atención, con alrededor de 278 millones de parámetros. No es un modelo generativo, sino un encoder de embeddings que transforma frases y documentos en vectores de dimensión 768; el pipeline asociado es `sentence-similarity` y los resultados del modelo base figuran en el ranking MTEB. El proceso de entrenamiento original (no detallado en la model card de esta exportación) corresponde al del modelo intfloat/multilingual-e5-base, que combina preentrenamiento multilingüe sobre texto en más de 90 idiomas y ajuste supervisado para similitud semántica con el prefijo `query:` / `passage:`.

La innovación aportada por esta ficha no está en el entrenamiento sino en la conversión y cuantización: el autor genera cuatro precisiones ONNX a partir del grafo float32 de referencia (no publicado) y elimina las variantes que perdían calidad o no aportaban ganancia. Incluye una cuantización propietaria llamada "Youni Dynamic" (yd-q4sf16) que usa 4,5 bits en promedio con cómputo en fp16. La fidelidad se mide como similitud coseno de las salidas respecto al grafo float32: 1,000 en fp16, 0,999 en int16, 0,976 en yd-q4sf16 y 0,949 en q4f16.

## Capacidades

- Generación de embeddings de frases y documentos multilingües (más de 90 idiomas) para similitud semántica y búsqueda.
- Recuperación de información (retrieval) evaluada en MTEB, con soporte de prefijos `query:` y `passage:`.
- Similitud entre textos y clasificación basada en vectores (sentiment, temática, deduplicación).
- Ejecución en navegador mediante WebGPU (onnxruntime-web 1.30+) y WASM.
- Ejecución en CPU, GPU CUDA y NPU/WebNN (la variante int16 está diseñada para NPU).
- Compatibilidad con text-embeddings-inference y endpoints de Hugging Face.
- No dispone de generación de texto, tool calling, razonamiento multi-paso, visión ni audio: es exclusivamente un modelo de embeddings.

## Casos de uso

- Búsqueda semántica multilingüe en producción: indexar documentación o catálogo en español, inglés y otros idiomas y recuperar pasajes relevantes mediante el prefijo `query:` frente a los pasajes indexados con `passage:`. La ventana de 512 tokens cubre pasajes y chunks típicos de RAG.
- RAG sobre bases de conocimiento heterogéneas: usar la variante fp16 en GPU (2715 queries/s en una RTX 4070 Ti) para embeddings de consultas y pasajes, con la variante q4f16 cuando el presupuesto de memoria sea limitado (486 MB de proceso).
- Deduplicación de textos masiva en pipelines de datos: agrupar documentos por similitud coseno usando la variante yd-q4sf16 (174 MB, 2702 queries/s en GPU) con pérdida de fidelidad del 2,4 % respecto a float32.
- Búsqueda y filtrado en el navegador: cargar el grafo ONNX con `onnxruntime-web/webgpu` (import `onnxruntime-web/webgpu` 1.30+) para búsqueda semántica local sin coste de servidor, o WASM para fallback CPU.
- Clasificación de tickets y correos de soporte: calcular embeddings y entrenar un clasificador ligero (regresión logística, SVM) encima, aprovechando la cobertura multilingüe para el mismo flujo en varios idiomas.
- Sistemas de recomendación basados en contenido: representar ítems y descripciones con el encoder y ordenar por similitud respecto al perfil del usuario.
- Detección de contenido duplicado o近 duplicado en corpus multilingües de moderación: comparar similitudes coseno con umbrales calibrados y ejecución en NPU usando la variante int16.

## Benchmarks y rendimiento

| Precision | Tamano | Calidad (retrieval) | Fidelidad vs float32 | Velocidad (GPU, RTX 4070 Ti) | Memoria de proceso |
|---|---|---|---|---|---|
| fp16 | 555 MB | bitext-fr-en ndcg10 99,29 % · squad-en ndcg10 89,29 % | 1,000 | 2715,2 queries/s | 745 MB |
| int16 | 856 MB | bitext-fr-en ndcg10 99,15 % · squad-en ndcg10 89,33 % | 0,999 | no disponible | no disponible |
| yd-q4sf16 | 174 MB | bitext-fr-en ndcg10 99,01 % · squad-en ndcg10 89,95 % | 0,976 | 2702,2 queries/s | 389 MB |
| q4f16 | 433 MB | bitext-fr-en ndcg10 99,17 % · squad-en ndcg10 88,15 % | 0,949 | 2580,3 queries/s | 486 MB |

Los datos fueron medidos por el autor en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 (GPU con CUDA) y un Intel i7-8700K para CPU. No se publican resultados en MTEB completos para esta exportación, solo las métricas de retrieval de los dos conjuntos indicados. La comparación directa con el modelo base float32 no figura en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: las variantes ONNX tienen exactamente el tamaño indicado en la tabla (555 MB fp16, 856 MB int16, 433 MB q4f16, 174 MB yd-q4sf16), más los pesos externos `*.onnx_data`. La memoria de proceso medida es 745 MB para fp16, 486 MB para q4f16 y 389 MB para yd-q4sf16 con carga ligera; aumentará con lotes mayores o el pool de memoria por defecto de ONNX Runtime.
- GPU recomendadas: cualquier NVIDIA con CUDA que cargue los grafo (RTX 4070 Ti con 12 GB fue la referencia), también A100/H100/L4 por capacidad de sobra; el modelo cabe en GPU de consumo (por ejemplo RTX 3060 de 12 GB o incluso GTX 1650 de 4 GB con yd-q4sf16).
- Ejecución en CPU: disponible en fp16, int16 y las cuantizadas; int16 está pensada para NPU/WebNN además de CPU y WASM. El modelo cabe en CPU de escritorio con i7-8700K como referencia.
- Despliegue: ONNX Runtime (Python, C++, C#), transformers.js para navegador, text-embeddings-inference y endpoints de Hugging Face.
- Latencia y throughput: en GPU, 2715,2 queries/s con fp16, 2702,2 queries/s con yd-q4sf16 y 2580,3 queries/s con q4f16. La velocidad de las variantes int16 y CPU no fue medida en la model card.
- En el navegador: WebGPU requiere `onnxruntime-web` 1.30 o posterior e importar `onnxruntime-web/webgpu`; con el import estándar de onnxruntime-web, las capas de 8 bits (yd-q4sf16) no cargan y algunos grafos fp16 producen salidas incorrectas. WASM funciona con ambos imports.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Formato |
|---|---|---|---|---|---|
| Younicorn/multilingual-e5-base-ONNX | 278 M | 512 tokens | MIT | ONNX, Hugging Face | ONNX cuantizado (fp16/int16/q4f16/yd-q4sf16) |
| intfloat/multilingual-e5-base | 278 M | 512 tokens | MIT | PyTorch/Safetensors, Hugging Face | PyTorch |
| No disponible (no se citan otros modelos comparables en la información proporcionada) | — | — | — | — | — |

La diferencia frente al modelo base intfloat/multilingual-e5-base es el formato y la cuantización: la variante ONNX ofrece ejecución sin PyTorch y versiones de 4 bits, mientras que el original se distribuye en safetensors/PyTorch. En calidad de retrieval multilingüe, la información proporcionada solo incluye ndcg10 de esta versión ONNX, sin métricas publicadas para otros modelos comparables.

## Limitaciones y advertencias

- No es un modelo generativo: no puede responder preguntas ni generar texto; solo produce embeddings. Cualquier caso de uso que requiera chat, razonamiento o tool calling necesita otro modelo.
- La longitud de contexto está limitada a 512 tokens (heredada de XLM-RoBERTa); documentos más largos han de fragmentarse en chunks.
- Sesgos conocidos: la model card de esta exportación no documenta un análisis de sesgos; al heredar de intfloat/multilingual-e5-base y XLM-RoBERTa, se esperan sesgos de género, etnia y culturales similares a los de modelos multilingües preentrenados en CommonCrawl, especialmente en idiomas de bajos recursos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las similitudes pueden producir falsos positivos en búsqueda; use umbrales calibrados y validación con conjuntos propios.
- Idiomas: aunque la lista incluye más de 90 códigos, la calidad varía notablemente entre idiomas; los benchmarks publicados por el autor cubren solo inglés y francés (squad-en y bitext-fr-en), sin datos para español ni para el resto de idiomas listados.
- En navegador, algunas combinaciones de importación de onnxruntime-web producen salidas incorrectas en fp16 o no cargan yd-q4sf16; requiere versiones 1.30+ y el import `onnxruntime-web/webgpu`.
- La memoria de proceso puede crecer por encima de lo indicado con lotes grandes o el pool de memoria por defecto de ONNX Runtime; planifique presupuesto de VRAM con margen.
- La variante q4f16 pierde más fidelidad (0,949) que yd-q4sf16 (0,976); si la calidad de retrieval es crítica, use fp16 o int16.
- La licencia MIT permite uso comercial sin restricciones adicionales; no obstante, si el uso implica datos personales, aplicar las obligaciones del RGPD que correspondan, ajenas a la licencia del modelo.
- El tamaño del repositorio es de 2,3 GB porque contiene todas las precisiones; en despliegues solo debe descargarse la variante necesaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/multilingual-e5-base-ONNX
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-base
- ONNX Runtime: https://onnxruntime.ai/
- Documentación de onnxruntime-web (WebGPU/WASM): https://onnxruntime.ai/docs/tutorials/web/
- text-embeddings-inference: https://github.com/huggingface/text-embeddings-inference
- Dataset MTEB: https://huggingface.co/spaces/mteb/leaderboard
