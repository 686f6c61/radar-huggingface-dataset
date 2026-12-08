# SpaceshipCreative/Vetti-Rerank-1.5B

## Resumen

Vetti Rerank 1.5B es un reranker del tipo cross-encoder desarrollado por SpaceshipCreative, afinado a partir de mixedbread-ai/mxbai-rerank-large-v2 (arquitectura Qwen2, 28 capas, contexto de 32K). Su proposito es la segunda etapa de recuperacion (reranking) en sistemas de memoria de agentes, concretamente en los frameworks Hindsight y Honcho, donde sustituye a rerankers con licencia no comercial por una alternativa Apache 2.0 de alto rendimiento.

El modelo cuenta con 1.543.714.304 parametros (1,54B) y se sirve de forma nativa mediante vllm serve con el endpoint /v1/rerank, sin necesidad de wrappers FastAPI personalizados. El autor lo presenta como un reemplazo directo y comercialmente permisivo de rerankers como Jina 3.5 (CC BY-NC 4.0), con perfiles de puntuacion calibrados y sin caidas por memoria (OOM) en cargas densas de hasta 300 candidatos o 18K caracteres.

Forma parte de una suite de tres modelos para memoria de agentes: AMMiE-2B como motor de decision, Spaceship-Embed como motor de embeddings y este Vetti Rerank 1.5B como motor de reranking. Su relevancia actual reside en que ofrece calidad competitiva frente a Jina 3.5 en tareas de memoria conversacional con una licencia permisiva y una huella de memoria contenida (9,5 GiB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen2ForCausalLM), 28 capas, adaptado como cross-encoder |
| Parametros totales | 1.543.714.304 (1,54B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Modelo base | mixedbread-ai/mxbai-rerank-large-v2 (finetune) |
| Pipeline | text-ranking |
| Tamano del repositorio | 3,1 GB |
| Metodo de ajuste | LoRA |

## Arquitectura y entrenamiento

El modelo parte de mxbai-rerank-large-v2, un Qwen2ForCausalLM de 28 capas y 32K de contexto, y se ha afinado mediante LoRA como cross-encoder para puntuar pares consulta-documento. El ajuste esta orientado especificamente al rendimiento en recuperacion de memoria de agentes dentro de Hindsight y Honcho, no a un reranking generico de web o de dominio abierto.

Segun la model card, el entrenamiento incluye herramientas de calibracion de puntuaciones (perfiles simetricos como el "Profile B") que mejoran la coherencia de los scores entre consultas. El autor publica los scripts de entrenamiento, las herramientas de calibracion y el informe de release completo en el repositorio github.com/SpaceshipCreative/hindsight-models. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, ni si se empleo RLHF o DPO. La evaluacion se realizo en un unico harness (eval_reranker_suite.py) con pools de candidatos identicos y con LongMemEval mantenido en cuarentena hasta una unica ejecucion de release posterior al congelado.

## Capacidades

- Reranking de pares consulta-documento como cross-encoder, con puntuaciones calibradas.
- Recuperacion de memoria de agentes en Hindsight y Honcho (etapas de reranking RRF-50 y DIALECTIC_RANK).
- Servicio nativo en vllm serve mediante el endpoint /v1/rerank, sin wrapper FastAPI.
- Tolerancia a payloads densos: sin OOM en cargas de 300 candidatos o 18K caracteres.
- Compatible con text-embeddings-inference y endpoints_compatible.
- Soporte de tooling de recuperacion en pipelines RAG de dos etapas (dense retrieval + rerank).
- Capacidad multilingue limitada al ingles.
- No se documentan capacidades de generacion abierta, vision, audio ni modo thinking; el uso previsto es exclusivamente de ranking.

## Casos de uso

- Memoria de agentes conversacionales: como etapa 2 de recuperacion en Hindsight u Honcho, el modelo reordena los recuerdos recuperados por similitud densa para que el agente seleccione los mas relevantes; su ajuste especifico en LongMemEval (90,18) lo hace adecuado para conversaciones multi-sesion.
- Asistentes con memoria a largo plazo: en sistemas que acumulan historial de usuario, el reranker filtra los candidatos recuperados por el motor de embeddings (Spaceship-Embed) antes de inyectarlos en el contexto del LLM.
- RAG empresarial en ingles: integrado en un pipeline de dos etapas con recuperacion BM25 o densa, reordena los 50-100 documentos candidatos; el contexto de 32K permite procesar fragmentos largos sin truncado agresivo.
- Busqueda semantica de documentacion tecnica: el modelo puntua pares consulta-fragmento con calibracion estable, lo que facilita fijar umbrales de corte en produccion.
- Servicio de reranking de alto throughput: desplegado con vllm serve en el puerto 8003 de la suite, con 66 ms de latencia a N=50 y sin OOM en lotes grandes, adecuado para APIs internas de recuperacion.
- Evaluacion y benchmarking de sistemas de memoria: al publicar el harness y los conjuntos (LongMemEval, ConvoMem, MemBench, KnowMeBench, LoCoMo, NanoBEIR-13, BRIGHT-12), sirve como referencia reproducible para comparar pipelines de recuperacion.
- Sustitucion de rerankers no comerciales: proyectos que usaban Jina 3.5 (CC BY-NC 4.0) pueden migrar a este modelo Apache 2.0 manteniendo o mejorando la calidad en dominios de memoria conversacional.

## Benchmarks y rendimiento

Resultados del harness unificado del autor (CIs bootstrap al 95% emparejadas/agrupadas):

| Suite | Stage-1 | hs-rerank-1 (114M) | Jina 3.5 (CC BY-NC) | mxbai-large-v2 (base) | Vetti Rerank 1.5B |
|---|---|---|---|---|---|
| LongMemEval (500q) | 75,81 | 88,97 | 85,65 | 89,54 | 90,18 (R@10 95,12) |
| ConvoMem (300q, top-50) | 63,56 | 69,18 | 67,90 | 73,15 | 74,24 |
| MemBench (300q, top-50) | 69,56 | 78,48 | 79,03 | 82,30 | 82,27 |
| KnowMeBench (300q, top-50) | 44,95 | 50,27 | 60,47 | 55,41 | 56,48 |
| LoCoMo_dev (300q) | 49,32 | 64,42 | 70,42 | 70,46 | 70,81 |
| Hindsight RRF-50 | 59,57 | 71,35 | 84,29 | 81,72 | 85,17 (R@10 97,07) |
| Hindsight RRF-50 (post-boost) | — | 76,66 | 84,02 | 81,98 | 85,84 (R@10 97,25) |
| Honcho RRF-50 (overall) | 63,63 | 77,77 | 84,06 | 80,61 | 83,15 |
| Honcho DIALECTIC_RANK (20q) | — | 17/20 | 16/20 | 18/20 | 19/20 (95%) |
| NanoBEIR-13 (BM25-100) | 54,89 | 67,19 | 67,78 / 67,81 | 69,46 / 69,47 | 69,15 / 69,16 (0 OOM) |
| BRIGHT-12 (BM25-100) | 9,46 | 13,97 / 14,32 | 16,95 / 17,17 | 14,86 / 15,05 | 14,34 / 14,54 (0 OOM) |

Diferencias significativas frente a la base: +0,64 en LongMemEval ([+0,02, +1,28]), +1,09 en ConvoMem ([+0,48, +1,78]), +3,45 en Hindsight RRF-50 ([+2,27, +4,66]). Frente a Jina 3.5: +4,53 en LongMemEval ([+3,04, +5,93]), +6,35 en ConvoMem ([+4,59, +8,15]), +3,24 en MemBench ([+1,79, +4,69]). En NanoBEIR-13 y BRIGHT-12 queda por detras de Jina 3.5, aunque Jina sufrio 718 fallbacks por OOM en esos conjuntos frente a 0 de Vetti con la misma memoria de GPU (9,5 GiB).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9,5 GiB en la configuracion empleada por el autor (misma huella que Jina 3.5 en su comparativa); el repo pesa 3,1 GB en safetensors, por lo que en fp16 se situa en torno a 3 GB de pesos mas overhead de servicio.
- GPU recomendadas: A100 y H100 para produccion con vllm; RTX 4090 (24 GB) suficiente para el modelo completo en fp16.
- Cabe en GPU de consumo: si, en tarjetas con 8-24 GB de VRAM (RTX 3090, 4090, A10, L4) segun cuantizacion y tamano de lote.
- Opciones de despliegue: vllm serve con /v1/rerank (soporte nativo, recomendado), text-embeddings-inference, transformers; Ollama y llama.cpp no estan documentados en la informacion disponible.
- Latencia y throughput: 66 ms a N=50 en el despliegue del autor; sin OOM en cargas de 300 candidatos o 18K caracteres.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LongMemEval | Licencia | Servicio nativo |
|---|---|---|---|---|---|
| Vetti Rerank 1.5B | 1,54B | 32K | 90,18 | Apache 2.0 | vllm /v1/rerank |
| mxbai-rerank-large-v2 | 1,54B | 32K | 89,54 | No disponible en la informacion | transformers / TEI |
| Jina 3.5 | No disponible | No disponible | 85,65 | CC BY-NC 4.0 | API / servicio |
| hs-rerank-1 | 114M | No disponible | 88,97 | MIT | No disponible |

Vetti supera a su base y a Jina 3.5 en los conjuntos de memoria conversacional (LongMemEval, ConvoMem, Hindsight), empata en MemBench y LoCoMo y queda por detras en KnowMeBench y en los conjuntos de dominio abierto NanoBEIR-13 y BRIGHT-12. Frente a hs-rerank-1 (114M, MIT) gana en todas las suites de memoria con un coste de parametros mucho mayor.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta rendimiento multilingue.
- Ajustado especificamente a memoria de agentes (Hindsight, Honcho); su ventaja se reduce o desaparece en dominios de recuperacion general, donde Jina 3.5 y la base obtienen mejores resultados en BRIGHT-12 y KnowMeBench.
- Riesgo de alucinacion no aplica directamente por ser un reranker, pero las puntuaciones calibradas pueden desviarse fuera de la distribucion de entrenamiento.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales documentadas; conviene verificar los terminos del modelo base (mxbai-rerank-large-v2) antes de redistribuir.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de terceros; todos los benchmarks proceden del autor.
- El ajuste se realizo con LoRA; no se detalla si se publican los adaptadores o los pesos fusionados.
- No se documentan sesgos conocidos ni evaluaciones de robustez fuera de los conjuntos del autor.

## Enlaces

- Hugging Face: https://huggingface.co/SpaceshipCreative/Vetti-Rerank-1.5B
- Modelo base: https://huggingface.co/mixedbread-ai/mxbai-rerank-large-v2
- Repositorio de scripts y benchmarks: https://github.com/SpaceshipCreative/hindsight-models
- Harness de evaluacion: https://github.com/SpaceshipCreative/hindsight-models/blob/main/benchmarks/eval_reranker_suite.py
- Hindsight: https://hindsight.ai y https://github.com/hindsightai/hindsight
- Honcho: https://honcho.dev y https://github.com/plastic-labs/honcho
- AMMiE-2B: https://huggingface.co/SpaceshipCreative/AMMiE-2B
- Spaceship-Embed: https://huggingface.co/SpaceshipCreative/Spaceship-Embed
- Motor de inferencia AMMiE: https://github.com/SpaceshipCreative/AMMiE-2B-Inference-Engine
