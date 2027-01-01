# Younicorn/mxbai-rerank-large-v2-ONNX

## Resumen

Younicorn/mxbai-rerank-large-v2-ONNX es una redistribucion en formato ONNX del modelo de reranking mixedbread-ai/mxbai-rerank-large-v2, desarrollado por Mixedbread a partir de una arquitectura Qwen2. El repositorio, publicado por el usuario Younicorn, empaqueta los grafos ONNX del modelo base en tres precisiones (fp16, q4f16 y q4) junto con sus pesos externos, de modo que cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js o navegador) pueda cargarlos directamente sin pasar por PyTorch.

La tarea principal es text-ranking: dado un par consulta-documento, el modelo devuelve una puntuacion de relevancia que permite reordenar resultados de busqueda o recuperacion. Es la pieza de segunda etapa habitual en pipelines RAG y motores de busqueda, donde un retriever denso recupera candidatos y el reranker los reordena con mayor precision.

La relevancia practica de esta version concreta esta en el empaquetado: la variante q4f16 ocupa 987 MB y corre en GPU y WebGPU con una fidelidad de 0,995 respecto al grafo float32, mientras que q4 (961 MB) esta pensada para CPU y WASM. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder) para reranking, exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q4f16 (4-bit pesos, computo fp16), q4 (4-bit pesos, computo fp32) |
| Idiomas soportados | 100+ codigos ISO listados en la model card (af, am, ar, as, az, be, bg, bn, br, bs, ca, cs, cy, da, de, el, en, eo, es, et, eu, fa, ff, fi, fr, fy, ga, gd, gl, gn, gu, ha, he, hi, hr, ht, hu, hy, id, ig, is, it, ja, jv, ka, kk, km, kn, ko, ku, ky, la, lg, li, ln, lo, lt, lv, mg, mk, ml, mn, mr, ms, my, ne, nl, no, ns, om, or, pa, pl, ps, pt, qu, rm, ro, ru, sa, sc, sd, si, sk, sl, so, sq, sr, ss, su, sv, sw, ta, te, th, tl, tn, tr, ug, uk, ur, uz, vi, wo, xh, yi, yo, zh, zu) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/{component}_{precision}.onnx` con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es mixedbread-ai/mxbai-rerank-large-v2, basado en Qwen2 y especializado en ranking de pares consulta-documento. Esta distribucion no reentrena ni modifica el modelo: exporta la arquitectura a grafos ONNX y genera variantes cuantizadas. Segun la model card, los grafos float32 son la referencia a partir de la cual se construyen las demas precisiones y no se publican; las variantes que perdian calidad o no aportaban nada fueron eliminadas.

Las tres precisiones publicadas comparten estructura y solo difieren en pesos y tipo de computo: fp16 (float16 en pesos y computo), q4f16 (pesos de 4 bits, computo float16) y q4 (pesos de 4 bits, computo float32). No se detalla en la informacion disponible el dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Reranking de pares consulta-documento con puntuaciones de relevancia (pipeline text-ranking).
- Reordenacion de resultados en pipelines de recuperacion en dos etapas.
- Inferencia en ONNX Runtime desde Python, C++, C# y transformers.js.
- Ejecucion en navegador mediante onnxruntime-web 1.30 o superior con WebGPU y WASM.
- Compatibilidad con text-embeddings-inference y endpoints compatibles segun los tags del repositorio.
- Cobertura multilingue amplia: la model card lista mas de 100 codigos de idioma.
- Variante q4 pensada para CPU y WASM; q4f16 para GPU y WebGPU.

## Casos de uso

- RAG en produccion: reordenar los 20-100 fragmentos recuperados por un retriever denso antes de pasarlos al LLM generador, mejorando la precision de las citas con una latencia baja gracias a la variante q4f16 en GPU.
- Busqueda documental interna: integrar el reranker como segunda etapa de un motor BM25 o vectorial en una aplicacion Python con ONNX Runtime, sin dependencias de PyTorch.
- Reranking en el navegador: desplegar la variante q4f16 con onnxruntime-web y WebGPU para reordenar resultados de busqueda local en el cliente sin enviar datos al servidor.
- Atencion al cliente: puntuar articulos de una base de conocimiento frente a la consulta del usuario para seleccionar los fragmentos que se pasan al modelo generativo.
- Evaluacion de calidad de conjuntos de datos: usar las puntuaciones del reranker para filtrar pares pregunta-respuesta de baja relevancia en pipelines de curaci On de datos (con la variante q4 en CPU para lotes grandes).
- Sistemas de recomendacion textual: ordenar descripciones de productos o articulos frente a una consulta de usuario en un servicio C# o C++.
- Pipelines de CI/CD sin GPU: al no depender de PyTorch, el grafo ONNX q4 puede ejecutarse en runners CPU para tests de regresion de calidad de retrieval.

## Benchmarks y rendimiento

La model card publica resultados de calidad, fidelidad, velocidad y memoria medidos en una NVIDIA RTX 4070 Ti (12 GB) con CUDA y un Intel i7-8700K, ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Calidad (ndcg10 bitext-fr-en / squad-en) | Fidelidad vs float32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp16 | 3.090 MB | GPU | 100,00 % / 96,90 % | 1,000 | 3,3 queries/s | 3.467 MB |
| q4f16 | 987 MB | GPU, WebGPU | 100,00 % / 97,32 % | 0,995 | 3,0 queries/s | 1.361 MB |
| q4 | 961 MB | CPU, WASM | 100,00 % / 96,88 % | 0,988 | 0,014 queries/s | 1.030 MB |

No se publican en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales; el modelo es de ranking y las unicas metricas reportadas son ndcg10 sobre bitext-fr-en y squad-en.

## Requisitos de hardware

- VRAM estimada: 3.467 MB en fp16 (GPU), 1.361 MB en q4f16 (GPU) y 1.030 MB en q4 (CPU), segun las mediciones de la model card; con lotes mayores o el pool de memoria por defecto de ONNX Runtime el consumo aumenta.
- GPU recomendadas: la model card referencia una RTX 4070 Ti de 12 GB; por tamano, cualquier GPU con 4 GB o mas es suficiente para fp16, y 2 GB para q4f16.
- Consumer GPU: cabe en practicamente cualquier GPU consumer reciente para q4f16 y en gamas medias-altas para fp16.
- Despliegue: ONNX Runtime (Python, C++, C#), transformers.js, onnxruntime-web 1.30 o superior con WebGPU/WASM, y text-embeddings-inference segun los tags del repo.
- Latencia y throughput: 3,3 queries/s (fp16), 3,0 queries/s (q4f16) en la RTX 4070 Ti; 0,014 queries/s (q4) en un i7-8700K.

## Comparativa con modelos similares

| Modelo | Precisiones | Tamano | Licencia | Formato | Calidad ndcg10 (squad-en) |
|---|---|---|---|---|---|
| Younicorn/mxbai-rerank-large-v2-ONNX | fp16, q4f16, q4 | 961-3.090 MB | Apache 2.0 | ONNX | 96,88-97,32 % |
| mixedbread-ai/mxbai-rerank-large-v2 | float32/original | no disponible | Apache 2.0 | PyTorch | no disponible |
| Otras variantes ONNX de rerankers Qwen2-based | no disponible | no disponible | no disponible | ONNX | no disponible |

La comparativa con alternativas concretas de la misma categoria (por ejemplo otros rerankers ONNX) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Reescalado de calidad: hay que asumir la fidelidad reportada (0,995 en q4f16 y 0,988 en q4 respecto al grafo float32); la variante q4 pierde mas calidad y velocidad en CPU (0,014 queries/s).
- Grafos float32 no publicados: si se necesita la referencia exacta de precision, no esta en este repositorio.
- Rendimiento medido en un unico hardware (RTX 4070 Ti e i7-8700K); en otras GPUs o CPU los numeros pueden variar.
- No es un modelo generativo de proposito general, aunque los tags incluyan text-generation: su uso previsto es text-ranking.
- No se documentan sesgos, tasas de alucinacion ni el contexto maximo del modelo en la informacion disponible.
- Para navegador con WebGPU es obligatorio onnxruntime-web 1.30 o superior; versiones anteriores no soportan los grafos.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia original del modelo base mixedbread-ai/mxbai-rerank-large-v2.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/mxbai-rerank-large-v2-ONNX
- Modelo base: https://huggingface.co/mixedbread-ai/mxbai-rerank-large-v2
- ONNX Runtime: https://onnxruntime.ai/ (no enlazado en la informacion disponible)
