# skypro1111/lapa-12b-uk-stressor-lora

## Resumen

`lapa-12b-uk-stressor-lora` es un adaptador LoRA (con una cabeza personalizada `VowelStressHead`) publicado por el usuario `skypro1111` sobre el modelo base ucraniano `lapa-llm/lapa-12b-pt`, derivado de Gemma-3 12B. El adaptador convierte el decodificador causal original en un codificador bidireccional mediante desenmascaramiento de atención estilo LLM2Vec en las 48 capas de texto, y añade una cabeza de predicción de acento léxico a nivel de carácter y vocal. El objetivo es resolver la predicción de estrés léxico en ucraniano, incluyendo desambiguación de homógrafos y casos que requieren contexto a la derecha (catáfora).

El repositorio contiene únicamente los pesos del adaptador y de la cabeza (~276 MB en lugar de los 24 GB del modelo base), con un script de inferencia en 4 bits NF4 que ocupa aproximadamente 7,1 GB de VRAM. El autor lo empleó como profesor discursivo y árbitro de anotación junto a `skypro1111/xlmr-large-uk-stressor` para construir el dataset `skypro1111/uk-stress-dataset` y destilar el modelo compacto `skypro1111/lilstressor-uk` (22,6 M de parámetros).

Es relevante porque demuestra que un LLM grande convertido a bidireccional mediante LoRA puede superar a un encoder dedicado (XLM-R Large) en tareas que dependen del contexto posterior, como la catáfora o el diálogo pregunta-respuesta, manteniendo un coste de despliegue reducido gracias a la cuantización 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional (Gemma3TextModel de 48 capas, hidden=3840) con atención desenmascarada estilo LLM2Vec + LoRA + cabeza `VowelStressHead` |
| Parametros totales | No disponible (adaptador ~276 MB; base 12B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max_len de entrenamiento; visibilidad bidireccional hasta 512 tokens hacia delante y hacia atrás) |
| Tipos de cuantizacion | 4-bit NF4 (bnb_4bit_compute_dtype=bfloat16, double quant) para el base; adaptador en bf16 safetensors; cabeza en fp32 |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | gemma |
| Formato de pesos | safetensors (PEFT/LoRA) + cabeza personalizada |

## Arquitectura y entrenamiento

El adaptador parte de `lapa-llm/lapa-12b-pt` (revisión `b8687549c90a72be2fca579664d3c6e0117b8c8d`), un decodificador causal multimodal `Gemma3ForConditionalGeneration`. El autor aplica cuatro modificaciones: recorta `vision_tower`, `multi_modal_projector` y `lm_head` para quedarse solo con el transformer de texto de 48 capas; activa `use_bidirectional_attention` y fija `is_causal = False` en los 48 módulos de atención, pasando una máscara booleana 4D no-padding a las capas `full_attention` y `sliding_attention`; entrena un LoRA QLoRA (r=32, α=64, dropout=0,05) sobre las siete proyecciones lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) de las 48 capas; y añade la cabeza `VowelStressHead(d_teacher=3840, head_dim=512)`, que hace pooling por palabra de subwords, un CNN por carácter (k=5) con embeddings de posición directa e inversa, máscara de vocales y clase `NO_STRESS`.

El entrenamiento se realizó en una RTX 3090 Ti (24 GB) en 4 bits NF4 con gradient checkpointing no reentrante, `max_len=512` y batch efectivo de 32 (batch=8 × grad_accum=4). La función de pérdida es un Marginal NLL doublet-aware con pesos por clase (`lex_homograph=8.0`, `gram_homograph=5.0`, `oov=2.0`, `unambig=1.0`, `mono=0.25`, `no_vowel=0.1`). El proceso consta de cuatro fases; la model card solo detalla la fase 1 (adaptación a atención bidireccional y anotación base). Antes del entrenamiento se validó la bidireccionalidad con un test de perturbación: modificar la última palabra del enunciado altera el estado oculto del primer token, algo que no ocurre en el control causal.

## Capacidades

- Predicción de acento léxico en ucraniano a nivel de vocal, con soporte de clase `NO_STRESS` y máscara estricta sobre consonantes (cero violaciones multi-stress).
- Desambiguación de homógrafos léxicos y gramaticales mediante contexto bidireccional.
- Resolución de casos que dependen de contexto posterior (catáfora, anáfora inversa, diálogo pregunta-respuesta, cambio de tema entre oraciones).
- Robustez frente a ruido ortográfico (sustitución `ґ → г`).
- Manejo de nombres fuera de vocabulario y neologismos.
- No soporta tool calling, agentes, visión ni audio: el adaptador elimina el `vision_tower` y el `lm_head`, y está especializado en la tarea de estrés léxico.

## Casos de uso

- Síntesis de voz (TTS) en ucraniano: el modelo predice la vocal acentuada de cada palabra para alimentar el front-end de un sistema TTS y evitar errores de pronunciación en palabras ambiguas.
- Desambiguación de homógrafos en pipelines de lectura aumentada: dado un texto, se marca el acento correcto según el contexto completo de la oración, incluyendo cuando la palabra que desambigua aparece más adelante.
- Anotación asistida de corpus: el modelo actúa como profesor discursivo y árbitro de etiquetado para construir datasets de estrés léxico, como el propio `skypro1111/uk-stress-dataset`.
- Destilación de modelos compactos: se usa como teacher para generar etiquetas de alta calidad que entrenan modelos pequeños como `lilstressor-uk` (22,6 M), desplegables en CPU.
- Procesamiento de diálogos y transcripciones: su rendimiento en `dialogue_qa` (87,50% de precisión estricta por pares) lo hace adecuado para anotar guiones o transcripciones donde la respuesta aclara el acento de la pregunta.
- Corrección ortográfica y normalización de texto ucraniano: combinado con un lexicón, permite validar y corregir marcas de acento en documentos o subtítulos.
- Evaluación de sistemas de acentuación: sirve como referencia de alta precisión en benchmarks internos (UK-StressBench v1) para comparar modelos más ligeros.

## Benchmarks y rendimiento

| Benchmark / metrica | Lapa 12B v16 (bidi) | XLM-R Large v16 | LilStressor v17 (22,6M) |
|---|---:|---:|---:|
| UK-StressBench v1 Composite | 93,69% | 93,59% | 89,67% |
| `discourse_cross_sent` (Strict Pair Acc, 165 pares) | 78,79% | 74,55% | 52,73% |
| `short_phrases` (Target Acc) | 99,38% | 99,07% | 98,45% |
| `unambig_and_morph` (Target Acc) | 99,51% | 99,48% | 99,40% |
| `robustness_noise` (Target Acc) | 98,31% | 96,20% | 98,73% |
| `head_homographs` (Macro-F1) | 97,88% | 99,16% | 97,31% |
| `longtail_homographs` (Macro-F1) | 97,08% | 97,40% | 95,57% |
| `oov_names_neologisms` (Target Acc) | 90,45% | 92,27% | 92,73% |
| UNLP 2025 Official Macro-F1 | 82,79% | 84,85% | 80,94% |
| UNLP 2025 Doublet-Aware (PR#3) Macro-F1 | 88,95% | 90,90% | 87,44% |
| UNLP 2025 Unambiguous Acc | 99,25% | 99,24% | 99,46% |
| Latencia (RTX 3090 Ti, 4-bit NF4 + bf16) | 31,9 ms/item | 8,0 ms/item | 4,49 ms (CPU 4T) |

Desglose de `discourse_cross_sent` (Strict Pair Accuracy): `anaphora_back` 73,68%, `cataphora_lookahead` 70,45% (100%, 22/22 pares en `cross_sent_lookahead_v1`), `dialogue_qa` 87,50% (+15,0 pp sobre XLM-R Large), `topic_pivot` 83,72%, `robustness_noise` (`ґ → г`) 98,0% frente a 86,0% de XLM-R Large.

## Requisitos de hardware

- VRAM estimada: ~7,1 GB en 4-bit NF4 + bf16 para el modelo base; el adaptador y la cabeza suman ~276 MB.
- GPU recomendadas: RTX 3090 Ti (usada en entrenamiento e inferencia), RTX 4090, A100, H100.
- Cabe en GPU de consumo con 8 GB o más de VRAM en cuantización 4 bits.
- Opciones de despliegue: el repositorio incluye un script de inferencia independiente en 4 bits NF4; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 31,9 ms por ítem en RTX 3090 Ti con 4-bit NF4 + bf16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | UK-StressBench Composite | UNLP 2025 Macro-F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Lapa 12B v16 (bidi) | 12B (base) + LoRA | 512 tokens | 93,69% | 82,79% | gemma | Hugging Face |
| XLM-R Large v16 | 560M | no disponible | 93,59% | 84,85% | no disponible | Hugging Face |
| LilStressor v17 | 22,6M | no disponible | 89,67% | 80,94% | no disponible | Hugging Face |

## Limitaciones y advertencias

- Especializado exclusivamente en ucraniano; no soporta otros idiomas.
- No es un modelo generativo: el `lm_head` fue eliminado y solo produce predicciones de acento léxico.
- Ventana de contexto limitada a 512 tokens; textos más largos requieren fragmentación.
- La licencia `gemma` impone restricciones de uso comercial que deben revisarse antes de desplegar en producción.
- Riesgo de error en homógrafos de cola larga (Macro-F1 97,08%) y en nombres fuera de vocabulario o neologismos (90,45%), donde XLM-R Large y LilStressor obtienen mejores resultados.
- Latencia de 31,9 ms/item, superior a la de XLM-R Large (8,0 ms/item) y LilStressor (4,49 ms en CPU), lo que limita su uso en escenarios de muy baja latencia.
- La model card solo detalla la fase 1 del entrenamiento; las fases 2 a 4 no están descritas en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/skypro1111/lapa-12b-uk-stressor-lora
- Modelo base: https://huggingface.co/lapa-llm/lapa-12b-pt
- Dataset: https://huggingface.co/datasets/skypro1111/uk-stress-dataset
- Modelo comparativo XLM-R Large: https://huggingface.co/skypro1111/xlmr-large-uk-stressor
- Modelo estudiante LilStressor: https://huggingface.co/skypro1111/lilstressor-uk
