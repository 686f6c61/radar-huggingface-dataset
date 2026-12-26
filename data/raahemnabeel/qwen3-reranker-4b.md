# raahemnabeel/qwen3-reranker-4b

## Resumen

`raahemnabeel/qwen3-reranker-4b` es un paquete de despliegue del modelo Qwen3-Reranker-4B, un cross-encoder de reordenacion (reranking) textual de 4.000 millones de parametros desarrollado originalmente por el equipo Qwen. El modelo puntua la relevancia de un documento respecto a una consulta leyendo la diferencia de logits entre las respuestas "yes" y "no" al final de un prompt especifico, y se expone como API HTTP compatible con el formato `/v1/rerank` de Cohere, Jina y vLLM.

La aportacion de este repositorio no es un reentrenamiento, sino un port a hardware Tenstorrent Blackhole (p100, p150 y p300, en configuraciones de uno a cuatro chips) mediante el stack TTNN, empaquetado con `tt-model-manager` 0.1.0 (esquema de manifiesto 5.1). Los pesos se mantienen sin modificar respecto al modelo base publicado por Qwen.

Es relevante porque cubre la segunda etapa de pipelines de recuperacion y RAG: tras una busqueda por embeddings (por ejemplo con Qwen3-Embedding), reordena los candidatos top-k con puntuaciones de relevancia mas precisas. El modelo base declara soporte para mas de 100 idiomas y codigo, con una ventana de 8192 tokens por par consulta-documento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer cross-encoder (reranker) basado en Qwen3; inferencia sobre TTNN en Tenstorrent Blackhole |
| Parametros totales | 4B (segun el nombre del modelo y el modelo base Qwen/Qwen3-Reranker-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens por par consulta-documento (truncado, segun la documentacion del paquete) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 100+ idiomas y codigo (segun la model card; no se detalla la lista) |
| Licencia | apache-2.0 |
| Formato de pesos | Checkpoint convertido para TTNN (repo de 1.0 GB); requiere ~10 GB libres en disco para checkpoint y pesos convertidos |

## Arquitectura y entrenamiento

El modelo base es un cross-encoder derivado de la familia Qwen3: procesa conjuntamente la consulta y el documento con una `<Instruct>` de tarea y puntua la relevancia mediante `logit("yes") - logit("no")` sobre el ultimo token del prompt. La puntuacion de relevancia expuesta por la API es `sigmoid(score)`, equivalente a `exp(log_softmax([no, yes]))[yes]`. El port TTNN reutiliza la pila compartida de rerankers Qwen3 (`qwen_qwen3_reranker_4b` sobre `qwen_qwen3_vl_reranker_8b`) y no modifica los pesos.

No se dispone de informacion detallada sobre volumen de tokens de entrenamiento, composicion del dataset ni si hubo fases de RLHF o DPO para el modelo base en la informacion proporcionada. La innovacion tecnica del paquete es el despliegue nativo en Blackhole: cada chip aloja una copia completa del modelo (paralelismo de datos), de modo que anadir chips escala directamente los documentos procesados por segundo; la compilacion de kernels en el primer arranque tarda varios minutos.

## Capacidades

- Reordenacion de documentos y fragmentos de codigo dada una consulta (pipeline `text-ranking`), con instruccion de tarea configurable.
- Puntuacion por pares via `POST /v1/score` (formato `text_1`/`text_2` de vLLM).
- API de rerank con formato Cohere/Jina/vLLM: `query`, `documents` (1 a 1000), `instruction`, `top_n`, `return_documents` y `raw_scores`.
- Multilingue: mas de 100 idiomas y codigo segun la model card del modelo base.
- Endpoint `GET /health` con estado por chip.
- No es un modelo generativo: no produce texto, herramientas ni razonamiento multietapa.

## Casos de uso

- Segunda etapa en RAG: tras recuperar los 50-100 mejores fragmentos con un modelo de embeddings como Qwen3-Embedding, reordenarlos con este cross-encoder antes de construir el prompt del LLM generador, lo que mejora la precision de los fragmentos elegidos.
- Busqueda empresarial sobre documentacion interna: exponer `/v1/rerank` como microservicio y llamarlo desde el buscador para ordenar resultados con la instruccion adecuada ("Given a web search query, retrieve relevant passages that answer the query").
- Recuperacion sobre repositorios de codigo: el modelo soporta codigo y documentos de hasta 8192 tokens, util para ordenar fragmentos de archivos candidatos ante una consulta tecnica.
- Busqueda multilingue: al cubrir mas de 100 idiomas, permite reordenar documentos en idiomas distintos al de la consulta en sistemas de atencion internacional.
- Despliegue en infraestructura Tenstorrent: en configuracion p300x2 (cuatro chips, una copia por chip) el rendimiento escalaria aproximadamente x4 respecto al perfil p150; util en entornos que ya operan hardware Blackhole y quieren evitar GPUs.
- Evaluacion offline de candidatos: con `return_documents` y `raw_scores` se pueden registrar puntuaciones crudas y calibracion (`sigmoid`) para auditar la calidad de un sistema de recuperacion.

## Benchmarks y rendimiento

Resultados publicados en la model card del paquete, comparados con la implementacion de referencia en Hugging Face (transformers en CPU con fp32/bf16 y el prompt oficial):

| Eval | Metrica | Paquete TTNN | Referencia HF | Tamano |
|---|---|---:|---:|---|
| Conjunto fijo de pares (texto; ingles, multilingue, codigo, documentos de 2K-8K tokens) | Pearson r de la puntuacion | 0.9997 | 1 (fp32) | 188 pares |
| | Diferencia media / maxima absoluta de logits | 0.140 / 0.64 | 0 | |
| | Mismo top-1 por grupo | 33/33 | | |
| | Mismo orden en pares separados por HF >= 0.5 | 100.0% | | 449 pares |
| MTEB reranking, ingles (subconjunto SciDocsRR + AskUbuntuDupQuestions) | NDCG@10 | 94.35 | 94.35 | 60 grupos, 600 pares |
| MIRACL reranking, subconjunto de/ja/ar | NDCG@10 | 95.42 | 96.19 | 45 grupos, 450 pares |

Los propios autores advierten que estas filas corresponden a subconjuntos fijos con listas cortas de candidatos y muestran paridad con la referencia de Hugging Face, no resultados de leaderboard.

## Requisitos de hardware

- Hardware dedicado Tenstorrent Blackhole: perfil `p150` (por defecto, un chip), `p100` (un chip, 7 bancos DRAM, rendimiento similar), `p300` (dos chips de un p300, ~2x p150), `p300x2` (QuietBox 2, cuatro chips, ~4x p150), `p150x2` y `p150x4` (dos y cuatro placas p150, una copia por chip).
- Requiere Docker, Tenstorrent CLI (`tt`, via `uv tool install tenstorrent`) o `tt-model serve`, y 1 GB de hugepages montadas en `/dev/hugepages-1G`.
- Disco: unos 10 GB libres para el checkpoint y sus pesos convertidos; el repositorio en Hugging Face ocupa 1.0 GB.
- No se indica VRAM ni soporte en GPU convencionales (A100, H100, RTX 4090) ni en CPU: el paquete esta orientado exclusivamente a Blackhole.
- Despliegue: `tt serve raahemnabeel/qwen3-reranker-4b` (servidor HTTP en el puerto 20000) o `tt-model serve`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no se publican cifras absolutas; solo las relaciones x2 (p300) y x4 (p300x2) respecto a p150. El primer arranque compila kernels y tarda varios minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto por par | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| raahemnabeel/qwen3-reranker-4b | 4B | 8192 tokens | Reranker cross-encoder sobre TTNN | apache-2.0 | HF + hardware Tenstorrent |
| Qwen/Qwen3-Reranker-4B | 4B | 8192 tokens (segun el paquete) | Reranker cross-encoder original | apache-2.0 | HF, implementacion transformers |
| Qwen3-Embedding (familia) | no disponible | no disponible | Modelo de embeddings (primera etapa) | no disponible | HF |

No se dispone de datos comparativos con otros rerankers de la misma categoria (por ejemplo, de Cohere o Jina) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para chat, generacion de texto ni tool calling; la API expuesta no es compatible con el esquema de chat de OpenAI.
- Entrada multimodal rechazada: imagenes y video devuelven error 400.
- Los pares se truncan a 8192 tokens, lo que puede perder informacion en documentos largos.
- En MIRACL multilingue (de/ja/ar) el NDCG@10 es ligeramente inferior a la referencia de Hugging Face (95.42 frente a 96.19), por lo que hay una pequena perdida numerica en el port.
- Riesgo de sesgo y alucinacion no evaluado en la informacion disponible; al ser un sistema de puntuacion, los errores se manifiestan como ordenaciones incorrectas, no como texto inventado.
- La licencia apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen/Qwen3-Reranker-4B y las condiciones del stack TTNN.
- Dependencia de hardware propietario: sin chip Tenstorrent no hay ruta de ejecucion documentada para este paquete.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/raahemnabeel/qwen3-reranker-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-4B (revision `22e683669bc0f0bd69640a1354a6d0aebcfeede5`)
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI y prerequisitos: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
