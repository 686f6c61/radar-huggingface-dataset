# SrDarkX/Fenix-500M-Instruct

## Resumen

Fénix-500M-Instruct es un modelo de lenguaje causal denso de 489,29 millones de parámetros (447,35 M sin embeddings) desarrollado desde cero por SrDarkX, con especialización nativa en español. Emplea la arquitectura estándar `LlamaForCausalLM` de transformers, sin necesidad de `trust_remote_code`, y un tokenizador BPE propio denominado Fénix-32k con un vocabulario de 32.768 tokens.

El modelo fue preentrenado sobre 8,68 mil millones de tokens con un schedule WSD (Warmup-Stable-Decay, con un cooldown de 1,10 mil millones de tokens) y posteriormente alineado mediante un pipeline multi-etapa verificable: SFT en dos fases, Born-Again Self-Distillation, Verifiable SimPO, Dr. GRPO + DAPO + OPSD y Model Soup con pulido conversacional, sin utilizar salidas destiladas de LLMs propietarios. Su relevancia radica en que demuestra que es posible entrenar un modelo competitivo en español desde cero con un presupuesto de aproximadamente 10 dólares en GPU alquilada, ofreciendo alternativas abiertas bajo licencia Apache 2.0 para despliegue en CPU y dispositivos edge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (`LlamaForCausalLM`) con RoPE (theta=10000), SwiGLU, RMSNorm, GQA y embeddings atados |
| Parametros totales | 489,29 M (447,35 M sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | Safetensors (BF16/F16), GGUF: Q8_0 (521 MB), Q4_K_M (325 MB con imatrix español), F16 (980 MB) |
| Idiomas soportados | Español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, GGUF |

Detalles adicionales de arquitectura: 26 capas, `hidden_size=1280`, `intermediate_size=3456`, 20 cabezas de atención para Q y 4 para KV (GQA, `head_dim=64`), tokenizador Fénix-32k con plantilla ChatML.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura clásica de transformer decoder con atención agrupada por consultas (GQA), normalización RMSNorm, activación SwiGLU, codificación posicional rotatoria RoPE con theta=10000 y embeddings de palabras atados. El tokenizador Fénix-32k es un BPE nativo en español con 32.768 entradas de vocabulario, que según la model card produce un 22,1 % menos de tokens que Qwen2.5 en FLORES-200 ES (4,97 B/tok).

El preentrenamiento se realizó sobre 8,68 mil millones de tokens con un schedule WSD que incluye una fase de cooldown de 1,10 mil millones de tokens. La alineación posterior combinó SFT en dos fases, Born-Again Self-Distillation, Verifiable SimPO, Dr. GRPO + DAPO + OPSD y un Model Soup con pulido conversacional. El autor indica que no se utilizaron salidas destiladas de LLMs propietarios y que el entrenamiento completo se llevó a cabo en 21 días (8-29 de diciembre de 2026) con un gasto aproximado de 10 USD en GPU alquilada más cómputo gratuito en Kaggle (TPU v5e-8 y T4).

## Capacidades

- Generación de texto en español con plantilla conversacional ChatML.
- Comprensión lectora y razonamiento en español, con resultados destacados en HellaSwag-ES y XNLI-ES.
- Seguimiento de instrucciones verificable (IFEval en español).
- RAG fiel con abstención: la model card reporta un 100 % (10/10) en RAG fiel con abstención y un 80 % en honestidad.
- Capacidad conversacional multi-turno dentro de la ventana de 2.048 tokens.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la información disponible.
- No se documenta soporte de visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.
- Capacidades multilingües limitadas al español según los metadatos del Hub.

## Casos de uso

- Atención al cliente automatizada en español: el modelo puede gestionar conversaciones multi-turno dentro de su ventana de 2.048 tokens, adecuado para consultas frecuentes de soporte de bajo coste en CPU o dispositivos edge.
- Generación de respuestas RAG con abstención: su comportamiento documentado de RAG fiel (100 % con abstención) lo hace apto para asistentes documentales que deben reconocer cuándo no disponen de información suficiente.
- Extracción estructurada y JSON estricto: la model card recomienda decodificación determinista (`do_sample=False`) para tareas de extracción, tablas Markdown y restricciones de formato, útil en pipelines de procesamiento de documentos en español.
- Clasificación y análisis de texto en español: los resultados en XNLI-ES (45,22 %) y HellaSwag-ES (40,63 %) lo respaldan para tareas de inferencia de lenguaje natural y comprensión de sentido común en español.
- Asistente educativo o de redacción en español: con temperatura recomendada de 0,3-0,5, top_p 0,90 y repetition_penalty 1,08, puede emplearse en generación de explicaciones y borradores de texto.
- Despliegue en entornos con recursos limitados: las cuantizaciones GGUF Q4_K_M (325 MB) y Q8_0 (521 MB) permiten ejecutarlo en CPU, Raspberry Pi o portátiles sin GPU dedicada mediante llama.cpp u Ollama.
- Evaluación de instrucciones y formato en español: el rendimiento en BSC-LT/IFEval_es (22,55 % P-strict / 33,69 % I-strict) lo hace utilizable como componente de verificación de cumplimiento de instrucciones en flujos internos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia comparada |
|---|---|---|
| FLORES-200 ES (BPB) | 0,8997 | Qwen2.5-0.5B-Base: 1,0307 |
| HellaSwag-ES | 40,63 % | #1 entre modelos ≤0,6B evaluados |
| XNLI-ES | 45,22 % | #1 entre modelos ≤0,6B evaluados |
| es_core (media, LIMIT=None) | 35,68 | Base propio: 33,42 (+2,26 pp, 6/6 tareas) |
| BSC-LT/IFEval_es (P-strict) | 22,55 % | Qwen2.5-0.5B-Instruct: diferencia de 0,74 pp |
| BSC-LT/IFEval_es (I-strict) | 33,69 % | Supera a Alfa-1-0.5B-Instruct y SmolLM2-360M-Instruct |
| Fénix-Eval 40 | 70,0 % (28/40) | — |
| RAG fiel con abstención | 100 % (10/10) | — |
| Honestidad | 80 % | — |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/F16: aproximadamente 1 GB de pesos (980 MB en GGUF F16) más overhead de contexto y KV cache.
- VRAM estimada en Q8_0: alrededor de 521 MB de pesos.
- VRAM estimada en Q4_K_M: alrededor de 325 MB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 4090, RTX 3060, etc.) es sobrada; también funciona en T4 y en CPU.
- Cabe en GPU consumer y en dispositivos edge; el autor destaca el despliegue en CPU/edge.
- Opciones de despliegue: transformers, vLLM, llama.cpp, Ollama y text-generation-inference (tags del Hub), sin `trust_remote_code`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas de rendimiento |
|---|---|---|---|---|
| Fénix-500M-Instruct | 489,29 M | 2.048 | Apache 2.0 | FLORES-200 ES 0,8997 BPB; HellaSwag-ES 40,63; XNLI-ES 45,22 |
| Qwen2.5-0.5B-Instruct | ~0,5 B | no disponible en la información | no disponible en la información | Entrenado sobre 18T tokens; a 0,74 pp en IFEval_es P-strict |
| Alfa-1-0.5B-Instruct | ~0,5 B | no disponible en la información | no disponible en la información | Superado por Fénix en IFEval_es |
| SmolLM2-360M-Instruct | ~360 M | no disponible en la información | no disponible en la información | Superado por Fénix en IFEval_es |

## Limitaciones y advertencias

- Ventana de contexto limitada a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Modelo pequeño (489 M parámetros): riesgo elevado de alucinación en conocimiento factual fuera de su distribución de entrenamiento.
- Soporte lingüístico restringido al español según los metadatos; el rendimiento en otros idiomas no está documentado.
- No se documentan capacidades de tool calling, agentes ni visión, lo que limita su uso en pipelines que requieran esas funciones.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el archivo LICENSE enlazado en el repositorio.
- El modelo se entrenó sin datos destilados de LLMs propietarios, lo que puede implicar menor cobertura de conocimiento general frente a modelos entrenados con datasets más amplios.
- Los benchmarks reportados provienen de la model card del autor y no de una evaluación independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/SrDarkX/Fenix-500M-Instruct
- Licencia: https://huggingface.co/SrDarkX/Fenix-500M-Instruct/blob/main/LICENSE
- Dataset SFT: https://huggingface.co/datasets/SrDarkX/fenix-sft-es
- Modelo predecesor: https://huggingface.co/SrDarkX/Fenix-226M-Chat
