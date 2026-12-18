# Younicorn/mxbai-rerank-base-v2-ONNX

## Resumen
`Younicorn/mxbai-rerank-base-v2-ONNX` es una conversión a formato ONNX del modelo de reranking `mixedbread-ai/mxbai-rerank-base-v2`, un cross-encoder basado en la arquitectura Qwen2 destinado a la reordenación de resultados de búsqueda y recuperación de información. El autor de la conversión es el usuario de Hugging Face Younicorn, mientras que el modelo original pertenece a Mixedbread AI.

El repositorio empaqueta en un único espacio hasta cuatro precisiones distintas (`fp16`, `q4f16`, `q4` y `mxfp4`), cada una con grafos ONNX y pesos externos `*.onnx_data`, de modo que cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlos directamente. El modelo original declara soporte para más de cien idiomas según los tags de la model card.

Su relevancia radica en que permite ejecutar un reranker de calidad en entornos sin GPU dedicada, en el navegador vía WebGPU o WASM, y en pipelines de búsqueda semántica donde la latencia y el consumo de memoria son críticos. La licencia Apache 2.0 facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only adaptado como cross-encoder de ranking) |
| Parametros totales | no disponible en la ficha (el repo pesa 3,8 GB con todas las precisiones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q4f16, q4, mxfp4 |
| Idiomas soportados | más de 100 (af, am, ar, as, az, be, bg, bn, br, bs, ca, cs, cy, da, de, el, en, eo, es, et, eu, fa, ff, fi, fr, fy, ga, gd, gl, gn, gu, ha, he, hi, hr, ht, hu, hy, id, ig, is, it, ja, jv, ka, kk, km, kn, ko, ku, ky, la, lg, li, ln, lo, lt, lv, mg, mk, ml, mn, mr, ms, my, ne, nl, no, ns, om, or, pa, pl, ps, pt, qu, rm, ro, ru, sa, sc, sd, si, sk, sl, so, sq, sr, ss, su, sv, sw, ta, te, th, tl, tn, tr, ug, uk, ur, uz, vi, wo, xh, yi, yo, zh, zu) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento
El modelo se basa en Qwen2, según los tags del repositorio, y se emplea como cross-encoder de ranking: recibe un par consulta-documento y produce una puntuación de relevancia, tarea habitual en la segunda fase de un pipeline de recuperación (retrieve-then-rerank). La model card de esta conversión no detalla la arquitectura interna ni el proceso de entrenamiento del modelo original; únicamente indica que es una conversión a ONNX de `mixedbread-ai/mxbai-rerank-base-v2` y que los grafos float32 de referencia no se publican.

Las innovaciones visibles en esta ficha son de despliegue, no de entrenamiento: se ofrecen cuatro precisiones (fp16, q4f16 con pesos de 4 bits y cómputo fp16, q4 con pesos de 4 bits y cómputo fp32, y mxfp4 con pesos en formato MXFP4 de bloques de 32 con escala compartida, según OCP Microscaling). La precisión mxfp4 está pensada para GPUs con soporte nativo de FP4 (TensorRT, CPU); en ONNX Runtime 1.29 no existe kernel para cómputo FP4 en la máquina de pruebas, por lo que su calidad se midió decodificando los pesos a fp16.

## Capacidades
- Reranking de pares consulta-documento (pipeline `text-ranking`).
- Generación de texto, según el tag `text-generation` del repositorio, aunque la tarea principal es el ranking.
- Ejecución multiplataforma vía ONNX Runtime: Python, C++, C#, y en navegador con `onnxruntime-web` 1.30 o superior (WebGPU y WASM).
- Cómputo en GPU (CUDA), CPU y WebGPU/WASM según la precisión elegida.
- Cobertura multilingüe amplia (más de 100 idiomas listados en los tags).
- Compatible con `text-embeddings-inference` y con endpoints compatibles, según los tags.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento extendido en la información disponible.

## Casos de uso
- Reranking en motores de búsqueda semántica: tras una primera fase de recuperación vectorial (por ejemplo, con un bi-encoder), el modelo reordena los candidatos según relevancia con la consulta; su naturaleza cross-encoder lo hace adecuado para esta segunda fase.
- Búsqueda en el navegador sin servidor: las variantes `fp16` y `q4f16` pueden cargarse con `onnxruntime-web` 1.30 o superior usando WebGPU, lo que permite reordenar resultados localmente en aplicaciones web sin enviar datos a un backend.
- Sistemas de preguntas y respuestas sobre documentación: el modelo puntúa fragmentos candidatos frente a una pregunta del usuario, útil en pipelines RAG donde se necesita filtrar los pasajes más relevantes antes de generar la respuesta.
- Búsqueda multilingüe: al cubrir más de cien idiomas, puede emplearse en catálogos o bases documentales con contenido en varios idiomas sin modelos separados por lengua.
- Despliegue en entornos con CPU únicamente: la variante `q4` (737 MB, cómputo fp32) está pensada para CPU y WASM; la model card reporta 0,057 queries/s en un Intel i7-8700K, adecuado para cargas de baja concurrencia o procesos batch.
- Filtrado de resultados en pipelines de e-commerce o soporte: reordenar artículos, tickets o artículos de base de conocimiento según la consulta del usuario antes de mostrarlos.
- Integración con Text Embeddings Inference: los tags `text-embeddings-inference` y `endpoints_compatible` indican compatibilidad con despliegues estándar de TEI para servir el reranker como endpoint HTTP.

## Benchmarks y rendimiento
La model card de la conversión ONNX reporta métricas de fidelidad y calidad de las distintas precisiones, medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad es la similitud coseno frente al grafo float32 de referencia.

| Precisión | Tamaño | Calidad (ndcg10 bitext-fr-en / squad-en) | Velocidad | Memoria |
|---|---|---|---|---|
| fp16 | 990 MB | 100,00 % / 95,77 % | 7,9 queries/s (GPU) | 1.323 MB |
| q4f16 | 476 MB | 99,82 % / 96,53 % | 7,6 queries/s (GPU) | 835 MB |
| q4 | 737 MB | 99,48 % / 96,56 % | 0,057 queries/s (CPU) | 731 MB |
| mxfp4 | 463 MB | 99,82 % / 95,84 % | no medida | no medida |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM estimada: alrededor de 1,3 GB para `fp16` y 835 MB para `q4f16` en carga ligera (medido en RTX 4070 Ti); `q4` ocupa 731 MB en CPU. Un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: la model card reporta mediciones en una RTX 4070 Ti (12 GB) con CUDA; `mxfp4` está orientado a GPUs con cómputo FP4 (TensorRT). No se especifican modelos concretos como A100 o H100.
- Cabe en GPUs de consumo: sí, las variantes `fp16`, `q4f16` y `q4` caben holgadamente en GPUs de consumo con 8 GB o más; `mxfp4` requiere hardware con soporte FP4.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), `onnxruntime-web` 1.30 o superior (WebGPU y WASM), `text-embeddings-inference` y endpoints compatibles según los tags.
- Latencia y throughput: 7,9 queries/s (fp16) y 7,6 queries/s (q4f16) en GPU RTX 4070 Ti; 0,057 queries/s (q4) en CPU i7-8700K. Para `mxfp4` no se reportan datos de velocidad ni memoria.

## Comparativa con modelos similares

| Modelo | Tipo | Precisión / formato | Licencia | Notas |
|---|---|---|---|---|
| Younicorn/mxbai-rerank-base-v2-ONNX | Cross-encoder Qwen2 | ONNX fp16/q4f16/q4/mxfp4 | apache-2.0 | Conversión ONNX multiformato del modelo original |
| mixedbread-ai/mxbai-rerank-base-v2 | Cross-encoder Qwen2 | Pesos originales (no ONNX) | apache-2.0 | Modelo base del que deriva esta conversión |
| Otros rerankers (p. ej. bge-reranker, Cohere Rerank) | Cross-encoder | Diversos | Diversas | No se dispone de datos comparativos en la información proporcionada |

No se dispone de una comparativa cuantitativa frente a alternativas concretas en la información proporcionada.

## Limitaciones y advertencias
- El repositorio es una conversión de terceros (Younicorn), no una publicación oficial de Mixedbread AI; la calidad depende del procedimiento de exportación y cuantización.
- Los grafos float32 de referencia no se publican, por lo que la fidelidad se mide contra un grafo no disponible públicamente.
- `mxfp4` no tiene kernel de cómputo FP4 en ONNX Runtime 1.29 en la máquina de pruebas; su calidad se midió decodificando a fp16, y no hay datos de velocidad ni memoria para esa precisión.
- En WebGPU, la model card advierte de que la importación simple `onnxruntime-web` usa un proveedor WebGPU antiguo en el que algunos grafos `fp16` producen salidas incorrectas; es necesario `onnxruntime-web/webgpu` 1.30 o superior.
- La variante `q4` es muy lenta en CPU (0,057 queries/s), por lo que no es apta para cargas interactivas.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni límites de contexto en la información disponible.
- Aunque la licencia es Apache 2.0, conviene revisar la licencia y condiciones del modelo base `mixedbread-ai/mxbai-rerank-base-v2` antes de uso comercial.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Younicorn/mxbai-rerank-base-v2-ONNX
- Modelo base: https://huggingface.co/mixedbread-ai/mxbai-rerank-base-v2
