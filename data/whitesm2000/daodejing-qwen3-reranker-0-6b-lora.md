# whitesm2000/daodejing-qwen3-reranker-0.6b-lora

## Resumen

`daodejing-qwen3-reranker-0.6b-lora` es un adaptador LoRA PEFT de tipo cross-encoder para reordenamiento (reranking) de resultados de recuperación de información, entrenado por el usuario whitesm2000 sobre el modelo base `Qwen/Qwen3-Reranker-0.6B`. Su propósito es especializar un reranker generalista en la recuperación filológica del *Daodejing*: emparejar consultas en inglés o chino clásico con pasajes de seis testimonios textuales y cinco tradiciones de comentario clásico, incluyendo escenarios cross-lingüe (inglés ↔ chino clásico) y cross-era.

El adaptador es extremadamente ligero (unos 18 MB en `adapter_model.safetensors`) y se distribuye bajo licencia Apache 2.0. No es un modelo autónomo: requiere cargar el modelo base Qwen3-Reranker-0.6B y aplicar el adaptador encima, integrándose como segunda etapa de un pipeline híbrido BM25 + reranker. Está orientado a humanidades digitales y a sistemas de recuperación especializados en textos pre-Qin.

Su relevancia radica en que demuestra que un ajuste LoRA pequeño y bien curado (2.122 filas de entrenamiento, 389 de validación, con negativos duros minados por BM25) puede mejorar de forma medible un reranker zero-shot en un dominio muy concreto: MRR global de 0,875 a 0,911, MRR cross-lingüe de 0,838 a 0,899 y MRR de ambigüedad de 0,942 a 1,000 (20/20 en rank-1) frente al reranker base sin ajustar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder sobre transformer decoder (Qwen3-Reranker-0.6B) con objetivo de logit `yes`/`no` en la posición final de etiquetas think; adaptador LoRA |
| Parametros totales | 0,6B en el modelo base; adaptador LoRA de ~18 MB (r=16 sobre q_proj, k_proj, v_proj, o_proj) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada; el entrenamiento usa `max_length=384` |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización dependería del modelo base) |
| Idiomas soportados | chino clásico (lzh), chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-Reranker-0.6B`, cargado como `AutoModelForCausalLM`, que puntúa pares consulta-documento mediante el logit nativo del token `yes`/`no` en la posición final de las etiquetas think, preservando los tokens de sufijo durante el truncado. La configuración LoRA es `r=16`, `lora_alpha=32`, `lora_dropout=0.05`, `bias="none"` y módulos objetivo `q_proj`, `k_proj`, `v_proj` y `o_proj`.

El entrenamiento se realizó sobre `retrieval_train.jsonl` (2.122 filas) y `retrieval_val.jsonl` (389 filas), derivados estrictamente de la estructura del corpus (`commentary_to_witness`, `cross_witness`, `bilingual_concept`, `commentary_lookup`) con negativos duros minados por BM25. El conjunto fue auditado para garantizar 0 solapamientos exactos y un `max_jaccard = 0,6316 < 0,70` frente al conjunto de evaluación `daodejing_eval_v1.jsonl`. La optimización usó 2 épocas, batch efectivo de 16 (`bs=2`, `grad_accum=8`), 2 negativos duros por fila, `max_length=384`, `lr=1e-4` con warmup lineal y decaimiento coseno, `bfloat16` y gradient checkpointing sobre Apple M4 Max (MPS), con un tiempo total de unos 39 minutos. Las métricas de validación en la mejor época (época 2) fueron `val_pairwise_acc = 0,9692`, `val_mrr = 0,9717` y `val_loss = 0,1787`.

## Capacidades

- Reordenamiento cross-encoder de pares consulta-documento mediante puntuación `yes`/`no` sobre el modelo base Qwen3-Reranker-0.6B.
- Recuperación cross-lingüe inglés ↔ chino clásico sobre el corpus del *Daodejing*.
- Recuperación cross-era entre distintos testimonios textuales y tradiciones de comentario.
- Manejo de consultas ambiguas: alcanza MRR de 1,000 (20/20 en rank-1) en el subconjunto de ambigüedad de la evaluación.
- Detección de premisas falsas: el conjunto de evaluación incluye 20 trampas de premisa falsa.
- Integración como segunda etapa en pipelines híbridos BM25 + reranker o RRF (BM25 + embedding + reranker).
- No soporta generación de texto libre, tool calling, agentes ni visión: es exclusivamente un reranker.

## Casos de uso

- Búsqueda filológica en el *Daodejing*: dado un pipeline BM25 de primera etapa con `stage1_k=30`, el adaptador reordena los candidatos para colocar primero los pasajes relevantes, mejorando el MRR global de 0,844 (BM25) a 0,911.
- Consultas comparativas entre comentaristas: preguntas como "Compare Wang Bi and Heshang Gong on Chapter 19" se resuelven con mayor precisión gracias al MRR de comentario de 0,803 frente a 0,753 del baseline léxico.
- Recuperación cross-lingüe para investigadores angloparlantes: consultas en inglés sobre pasajes en chino clásico alcanzan R@5 de 0,892 y MRR de 0,899 en el adaptador (frente a 0,762 de MRR en BM25).
- Humanidades digitales y edición crítica: localización de variantes entre los seis testimonios textuales mediante el tipo de par `cross_witness`.
- Sistemas de preguntas y respuestas sobre textos clásicos: como etapa de recuperación previa a un generador, enriqueciendo la calidad de las fuentes citadas.
- Detección de premisas falsas en consultas académicas: el modelo se entrenó y evaluó con trampas de premisa falsa, útil en asistentes de investigación que deben señalar preguntas mal planteadas.
- Búsqueda conceptual bilingüe: el tipo de par `bilingual_concept` permite mapear conceptos filosóficos entre inglés y chino clásico.

## Benchmarks y rendimiento

Evaluación zero-shot sobre 100 preguntas retenidas (`daodejing_eval_v1.jsonl`, 80 preguntas académicas positivas + 20 trampas de premisa falsa, sin fuga de datos):

| Sistema | R@5 global | R@10 global | MRR global | MRR comentario | R@5 cross-lingüe | MRR cross-lingüe | MRR ambigüedad |
|---|---:|---:|---:|---:|---:|---:|---:|
| Baseline M2 (LexicalHybrid BM25) | 0,931 | 0,960 | 0,844 | 0,753 | 0,825 | 0,762 | 0,892 |
| Híbrido BM25 + Qwen3-Reranker-0.6B zero-shot | 0,960 | 0,973 | 0,875 | 0,756 | 0,942 | 0,838 | 0,942 |
| Híbrido BM25 + LoRA Qwen3-Reranker-0.6B (este adaptador) | 0,948 | 0,960 | 0,911 | 0,803 | 0,892 | 0,899 | 1,000 |
| Híbrido RRF (BM25 + embedding zero-shot + este LoRA) | 0,944 | 0,988 | 0,862 | 0,753 | 0,875 | 0,914 | 0,870 |
| Híbrido RRF (BM25 + embedding LoRA + este LoRA) | 0,956 | 0,963 | 0,901 | 0,754 | 0,950 | 0,953 | 0,950 |

Hallazgo principal: el cross-encoder LoRA supera tanto a BM25 como al reranker zero-shot en MRR global (+0,067 frente a BM25, +0,036 frente a zero-shot), MRR de comentario (+0,050), MRR cross-lingüe (+0,137) y MRR de ambigüedad (1,000). Métricas de validación del entrenamiento: `val_pairwise_acc = 0,9692`, `val_mrr = 0,9717`, `val_loss = 0,1787`.

## Requisitos de hardware

- El adaptador ocupa ~18 MB; el modelo base Qwen3-Reranker-0.6B requiere aproximadamente 1,2 GB en FP16 (no confirmado en la información proporcionada, estimación por tamaño de parámetros).
- Entrenado en Apple M4 Max con MPS en unos 39 minutos; la inferencia puede ejecutarse en CPU, GPU consumer o Apple Silicon.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para el modelo base en FP16; RTX 3060/4060 en adelante son suficientes. A100/H100 no son necesarias.
- Cabe en GPU consumer sin problema, dado el tamaño de 0,6B del modelo base.
- Opciones de despliegue: PEFT + Transformers (uso documentado mediante `ddj_workbench.neural_retrieval.build_retriever`); vLLM, llama.cpp, Ollama o TGI no están documentados para este adaptador en la información disponible.
- Latencia y throughput: no disponibles; el entrenamiento usó `max_length=384` y la inferencia se plantea como segunda etapa sobre un pool de ~30 candidatos (`stage1_k=30`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MRR global (misma eval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (LoRA sobre Qwen3-Reranker-0.6B) | 0,6B base + LoRA 18 MB | no disponible | 0,911 | Apache 2.0 | Hugging Face |
| Qwen3-Reranker-0.6B zero-shot | 0,6B | no disponible | 0,875 | Apache 2.0 (modelo base) | Hugging Face |
| Baseline léxico BM25 | no aplica | no aplica | 0,844 | no aplica | no disponible |

No se dispone de comparación con otros rerankers de propósito general (por ejemplo, de la familia BGE o Cohere) en la información proporcionada.

## Limitaciones y advertencias

- Entrenado específicamente sobre el corpus del *Daodejing* (6 testimonios, 5 comentarios) y consultas en inglés/chino clásico; la generalización a otros textos pre-Qin (*Zhuangzi*, *Analects*) no está probada.
- Debe usarse como segunda etapa sobre un pool de candidatos de alta cobertura (léxico o RRF, `stage1_k=30`), no como escáner autónomo de todo el corpus.
- No es un modelo generativo: no produce texto, no soporta tool calling ni agentes.
- Riesgo de sobreajuste al dominio y a la distribución de consultas del corpus de entrenamiento.
- El conjunto de evaluación es pequeño (100 preguntas), por lo que las diferencias en R@5 y R@10 deben interpretarse con cautela.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-Reranker-0.6B tiene su propia licencia que debe verificarse por separado.
- Sin descargas ni likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.
- No se han documentado sesgos específicos ni tasas de alucinación; al ser un reranker, el riesgo principal es el ranking erróneo, no la fabricación de contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/whitesm2000/daodejing-qwen3-reranker-0.6b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
