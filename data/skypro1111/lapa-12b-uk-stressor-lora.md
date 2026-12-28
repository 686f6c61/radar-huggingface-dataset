# skypro1111/lapa-12b-uk-stressor-lora

## Resumen

`skypro1111/lapa-12b-uk-stressor-lora` es un adaptador LoRA, junto con una cabeza personalizada `VowelStressHead`, que convierte el modelo base `lapa-llm/lapa-12b-pt` (arquitectura Gemma-3 de 12B) en un codificador bidireccional especializado en predicción de acento léxico (estrés) del ucraniano. Resuelve un problema concreto: asignar el acento correcto a palabras en texto ucraniano, incluyendo casos de homógrafos y desambiguación que dependen de contexto posterior al token objetivo, algo imposible para un decoder causal.

La relevancia técnica del proyecto está en su doble papel: se usó como modelo profesor y árbitro de anotación junto a `skypro1111/xlmr-large-uk-stressor` (560M) para construir el dataset `skypro1111/uk-stress-dataset` y para destilar un modelo compacto (`skypro1111/lilstressor-uk`, 22,6M). El adaptador pesa unos 276 MB frente a los 24 GB del base, y se puede ejecutar en 4-bit NF4 con aproximadamente 7,1 GB de VRAM.

El repositorio tiene 41 descargas, 0 likes, y fue creado el 23 de diciembre de 2026 (actualizado el 27 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional (Gemma3TextModel, 48 capas, hidden=3840) con atención desenmascarada LLM2Vec + LoRA QLoRA (r=32, alpha=64, dropout=0.05) sobre las 7 proyecciones lineales y cabeza personalizada `VowelStressHead` (head_dim=512) |
| Parametros totales | 12B en el modelo base; adaptador + cabeza ~276 MB (LoRA ~262 MB en bf16 + cabeza ~14 MB en fp32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | max_len=512 durante el entrenamiento; visibilidad completa hacia atrás y hacia delante en esa ventana |
| Tipos de cuantizacion | 4-bit NF4 (bnb_4bit_compute_dtype=bfloat16, double quant activada); adaptador en bf16 safetensors |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma |
| Formato de pesos | safetensors con librería PEFT; repo de 0,3 GB |

## Arquitectura y entrenamiento

El modelo parte de `lapa-llm/lapa-12b-pt` (`Gemma3ForConditionalGeneration`, revision `b8687549c90a72be2fca579664d3c6e0117b8c8d`) y aplica cuatro modificaciones arquitectónicas: (1) se eliminan `vision_tower`, `multi_modal_projector` y `lm_head`, conservando solo el transformer de texto de 48 capas; (2) se desenmascara la atención con el enfoque LLM2Vec (`use_bidirectional_attention=True`, `is_causal=False` en los 48 módulos, y una máscara booleana 4D pasada a `full_attention` y `sliding_attention`); (3) se adapta con QLoRA (r=32, alpha=64, dropout=0.05) en `q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj`; (4) se añade `VowelStressHead(3840 → 512)` con pooling por palabra sobre subwords, embeddings de caracteres (`vocab_size=426`), posiciones directas e inversas, convolución residual `Conv1d(k=5)`, máscara de vocales con `-1e4` que impide predicciones fuera de vocales y clase NO_STRESS.

La verificación de bidireccionalidad (`bidi-check`) se hizo mediante un test de perturbación sobre la versión real en 4-bit: modificar la última palabra del enunciado altera el estado oculto del primer token, mientras que en el control causal permanece invariable. El entrenamiento se realizó en una RTX 3090 Ti (24 GB) en 4-bit NF4 con gradient checkpointing non-reentrant, `max_len=512` y batch efectivo de 32 (batch 8 × acumulación 4), en cuatro fases con pérdida Marginal NLL doublet-aware y pesos de clase (`lex_homograph=8.0`, `gram_homograph=5.0`, `oov=2.0`, `unambig=1.0`, `mono=0.25`, `no_vowel=0.1`). La model card solo detalla la fase 1 (adaptación a atención bidireccional y anotación base); el detalle de las fases restantes está truncado en la información disponible.

## Capacidades

- Predicción de acento léxico (estrés) en texto ucraniano, con modo TTS de un único acento por palabra.
- Desambiguación de homógrafos a nivel léxico y gramatical (métricas `head_homographs` y `longtail_homographs`).
- Resolución de anáfora, catáfora y coherencia discursiva entre oraciones gracias a la atención bidireccional sobre 512 tokens.
- Manejo de nombres OOV y neologismos (categoría específica del benchmark).
- Robustez ante ruido de carácter (sustitución `ґ → г`: 98,0% frente al 86,0% de XLM-R Large).
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en el adaptador final; el modelo base sí era multimodal pero los componentes de visión y `lm_head` fueron eliminados.

## Casos de uso

- Síntesis de voz (TTS) en ucraniano: el modelo genera la posición del acento por palabra en modo single-stress, listo para alimentar un frontend fonético que evite errores de pronunciación.
- Anotación de corpus lingüísticos: se empleó como profesor/árbitro para construir `skypro1111/uk-stress-dataset`, un caso reproducido por quien necesite etiquetar datos de estrés a gran escala.
- Destilación de modelos compactos: sirve como referencia para entrenar modelos ligeros como `lilstressor-uk` (22,6M) para despliegue en producción.
- Desambiguación de homógrafos en diccionarios y correctores ortográficos: las métricas en `head_homographs` (97,88% macro-F1) y `longtail_homographs` (97,08%) lo hacen apto para aplicar acento a entradas ambiguas según el contexto.
- Procesamiento de diálogos y preguntas-respuestas: la atención bidireccional da 87,50% en `dialogue_qa`, relevante para sistemas que resuelven el acento cuando la palabra discriminante aparece en la respuesta.
- Normalización de texto para asistentes de voz y lectura: su modo robusto ante ruido (`ґ → г`, 98,0%) permite usarlo sobre transcripciones automáticas con errores ortográficos de conversión.
- Evaluación comparativa de estrés ucraniano: sus cifras en UK-StressBench v1 y UNLP 2025 (82,79% macro-F1 oficial) permiten usarlo como línea base reproducible para experimentos.

## Benchmarks y rendimiento

| Benchmark / Metrica | Lapa 12B v16 (bidi) | XLM-R Large v16 | LilStressor v17 (22,6M) |
|---|---:|---:|---:|
| UK-StressBench v1 Composite | 93,69% | 93,59% | 89,67% |
| discourse_cross_sent (Strict Pair Acc, 165 pares) | 78,79% | 74,55% | 52,73% |
| short_phrases (Target Acc) | 99,38% | 99,07% | 98,45% |
| unambig_and_morph (Target Acc) | 99,51% | 99,48% | 99,40% |
| robustness_noise (Target Acc) | 98,31% | 96,20% | 98,73% |
| head_homographs (Macro-F1) | 97,88% | 99,16% | 97,31% |
| longtail_homographs (Macro-F1) | 97,08% | 97,40% | 95,57% |
| oov_names_neologisms (Target Acc) | 90,45% | 92,27% | 92,73% |
| UNLP 2025 Official Macro-F1 | 82,79% | 84,85% | 80,94% |
| UNLP 2025 Doublet-Aware (PR#3) Macro-F1 | 88,95% | 90,90% | 87,44% |
| UNLP 2025 Unambiguous Acc | 99,25% | 99,24% | 99,46% |
| Latencia (RTX 3090 Ti, 4-bit NF4 + bf16) | 31,9 ms/item | 8,0 ms/item | 4,49 ms (CPU 4T) |

Desglose de `discourse_cross_sent` (Strict Pair Accuracy): `anaphora_back` 73,68%; `cataphora_lookahead` 70,45% (incluye 22/22 pares en `cross_sent_lookahead_v1`); `dialogue_qa` 87,50% (+15,0 pp sobre XLM-R Large); `topic_pivot` 83,72%; `robustness_noise` (`ґ → г`) 98,0%.

## Requisitos de hardware

- VRAM estimada: unos 7,1 GB en 4-bit NF4 para el modelo base más adaptador y cabeza; el repo del adaptador ocupa 0,3 GB.
- GPU recomendadas: el entrenamiento se realizó en una RTX 3090 Ti (24 GB), lo que marca un mínimo práctico para fine-tuning; la inferencia en 4-bit cabe en GPUs consumer de gama alta (3090, 3090 Ti, 4090, 4080 con margen) y en GPUs de datacenter (A100, H100).
- Cabe en GPU consumer: sí, en modelos con al menos 8 GB de VRAM en cuantización NF4 (sin margen para el contexto completo de 512 tokens en tarjetas de 8 GB).
- Opciones de despliegue: la model card describe un inferencia standalone en 4-bit NF4; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 31,9 ms por ítem en RTX 3090 Ti con 4-bit NF4 + bf16. No hay datos de throughput ni de latencia en otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (UNLP 2025 oficial) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Lapa 12B v16 (bidi) | 12B base + adaptador | 512 | 82,79% macro-F1 | gemma | Hugging Face, 41 descargas |
| XLM-R Large v16 | ~560M | no disponible | 84,85% macro-F1 | no disponible | Hugging Face (`skypro1111/xlmr-large-uk-stressor`) |
| LilStressor v17 | 22,6M | no disponible | 80,94% macro-F1 | no disponible | Hugging Face (`skypro1111/lilstressor-uk`) |

Lapa 12B v16 destaca en `discourse_cross_sent` (78,79% frente a 74,55% de XLM-R Large), gracias a la atención bidireccional; XLM-R Large gana en macro-F1 oficial (84,85% vs 82,79%), homógrafos y OOV, con mucha menor latencia (8,0 ms frente a 31,9 ms).

## Limitaciones y advertencias

- Licencia `gemma`: el uso comercial está sujeto a los términos de la licencia de Google Gemma; conviene revisarla antes de integrar en producción.
- El modelo está especializado exclusivamente en ucraniano; no hay soporte multilingüe documentado.
- El modo single-stress TTS impone un único acento por palabra; no se cubren palabras con acento doble o variantes dialectales.
- `VowelStressHead` fuerza predicciones en vocales y prohíbe múltiples acentos, lo que puede ocultar errores en palabras con estructura anómala o préstamos.
- El modelo es un codificador de 512 tokens; textos más largos deben segmentarse, y la dependencia de contexto entre oraciones más allá de esa ventana no está verificada.
- El detalle de las fases 2 a 4 del entrenamiento no está disponible en la model card, por lo que no se puede confirmar la composición exacta del dataset de entrenamiento ni si hubo etapas de refinamiento adicionales.
- Rendimiento inferior al de XLM-R Large en homógrafos de cabeza (97,88% vs 99,16% macro-F1) y en nombres OOV/neologismos (90,45% vs 92,27%), situaciones en las que conviene combinar o priorizar el modelo más pequeño.
- No se documentan mitigaciones de sesgo todavía; el modelo trabaja sobre texto ucraniano y hereda el comportamiento de su base Gemma-3.

## Enlaces

- Hugging Face: https://huggingface.co/skypro1111/lapa-12b-uk-stressor-lora
- Modelo base: https://huggingface.co/lapa-llm/lapa-12b-pt
- Dataset: https://huggingface.co/datasets/skypro1111/uk-stress-dataset
- Modelo profesor XLM-R Large: https://huggingface.co/skypro1111/xlmr-large-uk-stressor
- Modelo destilado: https://huggingface.co/skypro1111/lilstressor-uk
- Model card en ucraniano: https://huggingface.co/skypro1111/lapa-12b-uk-stressor-lora/blob/main/README.md
- Model card en inglés: https://huggingface.co/skypro1111/lapa-12b-uk-stressor-lora/blob/main/README.en.md
