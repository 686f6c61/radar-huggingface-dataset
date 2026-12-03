# udomain/kestrel-explainer-4b-v3.2

## Resumen

Kestrel-Explainer-4B v3.2 es un ajuste fino del modelo Qwen3-4B de Alibaba, desarrollado por udomain, especializado en el análisis de cumplimiento normativo de la Ordenanza de Datos Personales de Hong Kong (PDPO, Cap. 486). El modelo actúa como analista de cumplimiento: recibe un texto en lenguaje natural (típicamente un dossier biográfico empresarial en tercera persona) y devuelve un JSON estructurado que evalúa qué Principios de Protección de Datos (DPP1 a DPP6), las disposiciones de marketing directo de la Parte 6A, las exenciones de la Parte 8 y la sección 64 sobre doxxing resultan aplicables o están potencialmente incumplidos.

La versión 3.2 introduce una mejora sustancial sobre la 3.1 mediante un pipeline de alineación multi-etapa que combina DPO sobre dossiers narrativos con oraciones desordenadas, Mini-SFT quirúrgico y mezcla temprana de RPO/DPO. El resultado es un aumento de la precisión en la detección estricta de DPP4 (de 538/1000 a 882/1000 sobre un benchmark externo de 1.000 casos) y una reducción drástica de las contradicciones entre niveles de veredicto (de 274/1000 a 84/1000).

El modelo tiene 4.022.468.096 parámetros en BF16, se distribuye con licencia Apache 2.0 y está disponible tanto en safetensors como en GGUF Q8_0. Su ventana de contexto efectiva evaluada llega a 6k tokens (con pruebas de posición inicio/medio/final) y soporta inglés, chino tradicional (ZH-Hant) y chino simplificado (ZH-Hans) con paridad casi perfecta entre los tres idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3ForCausalLM) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens recomendados en despliegue; evaluado hasta 6k en pruebas L4 |
| Tipos de cuantizacion | BF16 (repo principal); GGUF Q8_0 (repo secundario, 8.5011 BPW). W4A16 retirado en v3.2 |
| Idiomas soportados | en, zh (ZH-Hant y ZH-Hans) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 7.5 GB); GGUF Q8_0 (4.0 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer decoder-only denso de 4.000 millones de parámetros con plantilla de chat nativa de Qwen3 y soporte para modo thinking (desactivado en este ajuste mediante `enable_thinking=False`). Sobre esa base, udomain aplica un pipeline de alineación on-policy multi-etapa que incluye: DPO sobre dossiers narrativos biográficos de tercera persona con oraciones desordenadas y sin prefijos, un Mini-SFT quirúrgico y una mezcla temprana de RPO/DPO (denominada "soup"). El objetivo declarado es mejorar la precisión en la anclaje de credenciales al DPP4(1) y eliminar contradicciones entre los niveles de veredicto (Confirmed / Unverified / Not engaged).

No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF adicional más allá del DPO/RPO mencionado. La model card sí detalla que el ajuste se centró en dossiers biográficos empresariales de tercera persona, con evaluación específica sobre 1.000 casos estáticos con credenciales y sobre el conjunto `eval_v2.1/locked` (N=944). Se mencionan tres "hard blockers" de release (`myth_rate=0`, `gold_span_leak=0`, `schema_ok=100.0%`) que el modelo supera en ambos formatos (BF16 y GGUF Q8_0) y en ambos harnesses (`kestrel` y `v4_legacy`).

## Capacidades

- Análisis de cumplimiento de la PDPO de Hong Kong: clasificación de textos según DPP1 a DPP6, Parte 6A (marketing directo), Parte 8 (exenciones) y sección 64 (doxxing).
- Salida estructurada en JSON con campos de veredicto (`if_violate`), etiquetas DPP, citas estatutarias y nivel de confianza (Confirmed / Unverified / Not engaged).
- Detección de DPP4(1) anclada a credenciales: identifica menciones en prosa de DPP4 junto con anclaje explícito de credenciales en el texto.
- Cobertura completa de los 6 DPP: contabilidad de los seis principios en un mismo dossier (928/1000 en el benchmark externo).
- Citación estatutaria limpia: reduce citas inválidas (DPP4(3), s.36) a 7/1000 y afirmaciones espurias de doxxing s.64(3A) sobre DPP3 a 24/1000.
- Multilingüe: paridad EN / ZH-Hant / ZH-Hans del 98,25% (225/229) en el conjunto de tripletas.
- Manejo de contexto largo: evaluación L4 a 2k/4k/6k tokens en posiciones inicio/medio/final con 100% de acierto.
- Robustez ante paráfrasis: paridad del 100% en el conjunto de paráfrasis.
- No soporta tool calling ni function calling de forma nativa según la información disponible; su función es la clasificación y explicación de cumplimiento, no la orquestación de agentes.
- Modo thinking desactivado por diseño (`enable_thinking=False`); no se recomienda activarlo para esta tarea.

## Casos de uso

- Auditoría de dossiers de compliance: el modelo recibe un dossier biográfico empresarial en tercera persona y devuelve un JSON con los DPP aplicables, veredicto de violación y citas estatutarias. Es adecuado porque su entrenamiento se centró específicamente en este formato y en la anclaje de credenciales a DPP4(1).
- Revisión de marketing directo (Parte 6A): analiza comunicaciones comerciales para detectar si cumplen los requisitos de consentimiento y opt-out de la Parte 6A de la PDPO, con cobertura de los 6 DPP en un mismo documento.
- Detección de doxxing (s.64): evalúa si un texto contiene datos personales divulgados con intención de causar daño, diferenciando entre afirmaciones de s.64(3A) y DPP3, con una tasa de falsos positivos de doxxing espurio de 24/1000.
- Triaje multilingüe en Hong Kong: procesa documentos en inglés, chino tradicional y chino simplificado con paridad del 98,25%, útil para despachos y departamentos legales que operan en los tres idiomas.
- Procesamiento de documentos largos: con contexto evaluado hasta 6k tokens y buen rendimiento en posiciones inicio/medio/final, puede analizar contratos, políticas de privacidad o informes extensos sin truncar.
- Generación de explicaciones citadas: produce citas estatutarias limpias (7/1000 inválidas) que pueden incorporarse directamente a informes de cumplimiento o a sistemas de gestión de casos.
- Pre-filtrado en pipelines de revisión legal: al devolver JSON estructurado con `schema_ok=100%`, se puede integrar como primer paso en un flujo automatizado que derive los casos ambiguos a revisión humana.

## Benchmarks y rendimiento

Datos publicados en la model card sobre `eval_v2.1/locked` (N=944) y benchmark externo de 1.000 casos:

| Metrica | kestrel | v4_legacy |
|---|---|---|
| Hard blockers (myth_rate / gold_span_leak / schema_ok) | 3/3 PASSED | 3/3 PASSED |
| Primary DPP accuracy (label) | 98,09% (926/944) | 96,50% (911/944) |
| Verdict accuracy (if_violate) | 91,74% (866/944) | 92,37% (872/944) |
| Explicit multi-DPP macro-F1 (P7) | 0,9550 | no disponible |
| EN / ZH-Hant / ZH-Hans triplet parity | 98,25% (225/229) | no disponible |
| Statutory s.64 citation (S1) | 100,0% | no disponible |
| Long-context L4 (2k/4k/6k, start/middle/end) | 100,0% | no disponible |
| Paraphrase parity | 100,0% | no disponible |

Benchmark externo de 1.000 casos (500 EN + 500 ZH-Hant-HK, fp=0,0), comparativa v3.2 vs v3.1 BF16:

| Metrica | v3.2 | v3.1 BF16 |
|---|---|---|
| Prose DPP4 + credential en Confirmed | 991/1000 | 950/1000 |
| DPP4-only Confirmed (sin sobreafirmación DPP1/2/3) | 882/1000 | 538/1000 |
| Cobertura completa de 6 DPP | 928/1000 | 854/1000 |
| Solapamiento cross-tier | 84/1000 | 274/1000 |
| Citas inválidas | 7 | 29 |
| s.64(3A) espurio sobre DPP3 | 24 | 51 |
| s.65 no fundamentado | 4 | no disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks generalistas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para pesos, más overhead de activaciones y KV cache; la model card recomienda >=10 GB de GPU.
- VRAM estimada para inferencia en GGUF Q8_0: 4,0 GB de pesos; cabe en GPUs de 8 GB como la RTX 3070 con `num_ctx 8192`.
- GPU recomendadas: para BF16, A100, H100, L40S o RTX 4090 (24 GB); para Q8_0, RTX 3070/3080/4060 Ti de 8 GB en adelante.
- Cabe en GPU consumer: sí, tanto en BF16 (RTX 4090, 24 GB) como en Q8_0 (RTX 3070, 8 GB).
- Opciones de despliegue: transformers (BF16), vLLM (BF16, `--dtype bfloat16 --max-model-len 8192`), llama.cpp y Ollama (GGUF Q8_0).
- Parámetros de generación recomendados: `temperature: 0.0`, `max_tokens: 768`, `repetition_penalty: 1.05`, `frequency_penalty: 0.0`, stops `["<|im_end|>", "<|endoftext|>"]`, `chat_template_kwargs: {"enable_thinking": false}`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Kestrel-Explainer-4B v3.2 | 4,02B | 8.192 recomendado (evaluado 6k) | Apache 2.0 | Cumplimiento PDPO HK (Cap. 486) | HF safetensors + GGUF Q8_0 |
| Qwen3-4B (base) | 4,02B | 32.768 nativo (no verificado en esta ficha) | Apache 2.0 | Modelo generalista | HF safetensors |
| Kestrel-Explainer-4B v3.1 | 4,02B | no disponible | Apache 2.0 | Versión anterior del mismo ajuste | HF (BF16 y W4A16) |

La comparativa con alternativas especializadas en cumplimiento normativo de otras jurisdicciones no está disponible en la información proporcionada. Frente a su base Qwen3-4B, Kestrel v3.2 sacrifica generalidad a cambio de precisión específica en la PDPO: 98,09% de accuracy en etiquetas DPP y 0,9550 de macro-F1 multi-DPP en el conjunto bloqueado.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado exclusivamente para la PDPO de Hong Kong (Cap. 486); su uso fuera de esa jurisdicción o para otras normativas de privacidad no está validado.
- Riesgo de alucinación estatutaria: aunque las citas inválidas se han reducido a 7/1000, siguen existiendo; no debe usarse como sustituto de revisión legal humana.
- Falsos positivos de doxxing: persisten 24/1000 afirmaciones espurias de s.64(3A) sobre DPP3, lo que puede generar alertas incorrectas en producción.
- Sesgo de dominio: entrenado sobre dossiers biográficos empresariales de tercera persona; su rendimiento en otros géneros textuales (conversaciones, formularios, textos legales puros) no está documentado.
- Cobertura lingüística limitada a inglés y chino (tradicional y simplificado); no soporta castellano ni otras lenguas.
- El modo thinking debe permanecer desactivado; activarlo puede degradar la calidad de la salida estructurada.
- `frequency_penalty` debe ser 0.0 para no penalizar tokens repetidos de DPP al final de resúmenes de 6 DPP.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la idoneidad legal de las salidas; la responsabilidad de validación recae en el integrador.
- No se han publicado evaluaciones de sesgo demográfico, robustez adversarial ni comportamiento fuera de distribución.

## Enlaces

- Modelo en Hugging Face (BF16): https://huggingface.co/udomain/kestrel-explainer-4b-v3.2
- Modelo en Hugging Face (GGUF Q8_0): https://huggingface.co/udomain/kestrel-explainer-4b-v3.2-gguf
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Texto de la PDPO Cap. 486 (referencia normativa): no disponible en la información proporcionada
- Paper, blog o repositorio adicional del autor: no disponible en la información proporcionada
