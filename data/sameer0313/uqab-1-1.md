# Sameer0313/uqab-1.1

## Resumen

Uqab 1.1 (عُقاب 1.1) es un modelo de lenguaje bilingüe kashmiri-inglés de 9B parámetros, desarrollado por Sameer0313 y ajustado a partir de Qwen/Qwen3.5-9B (8.954B parámetros, arquitectura Qwen3_5ForCausalLM, solo texto). Su objetivo es resolver la escasez de modelos de calidad para el kashmiri escrito en perso-árabe, un idioma de bajos recursos que suele sufrir contaminación con devanagari o deriva hacia el urdu en los modelos generalistas.

El modelo se entrena mediante un currículo de tres etapas (CPT con alto diacrítico, SFT de precisión e DPO+NLL) y una interpolación de pesos entre los checkpoints de SFT y DPO (blend_a45). Destaca por su soporte nativo de tarjetas JSON con interfaz en kashmiri (claves ks, rom, en, facts) y por una tasa nula de fugas a devanagari en las evaluaciones del autor. Es un checkpoint de investigación, no un modelo de producción cerrado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3_5ForCausalLM, solo texto) |
| Parámetros totales | 8.954B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento usó bloques de 1.536 tokens) |
| Tipos de cuantización | No disponible (pesos en safetensors; cuantizaciones GGUF no publicadas) |
| Idiomas soportados | Kashmiri (perso-árabe, ks) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tamaño del repo: 14,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer causal solo texto, y se ajusta mediante LoRA en tres etapas seguidas de fusión de pesos. La etapa A (CPT, r=32, alpha=64) usa 29.500 filas limpias de kashmiri con alto diacrítico (1.142.400 palabras, 0,977 diacríticos por palabra, 4.712.846 tokens en 3.068 bloques de 1.536, 95 pasos, lr=2,5e-5 coseno), con pérdida que baja de 1,5532 a 1,4653. La etapa B (SFT, r=64, alpha=128, agrupado por longitud) emplea 36.515 ejemplos de entrenamiento y 1.440 de validación (1.140 pasos, lr=2,0e-5), añadiendo el corpus paralelo kashmiri-inglés SMUQamar, entradas de diccionario perso-árabe, QA de kswiki, replay en inglés estilo alpaca, pares de honestidad/abstención y 570 filas nativas de tarjetas JSON en kashmiri.

La etapa C aplica DPO+NLL en PyTorch puro (r=32, alpha=64, beta=0,1, alpha_nll=0,1, lr=5e-6) sobre 2.031 pares de preferencia (precisión diacrítica, pureza anti-urdu, gramática/cópula, abstención frente a alucinación), con pérdida DPO que baja de 0,6969 a 0,0916 y win_pct del 100%. El checkpoint promocionado (blend_a45) interpola pesos: 0,55 del SFT y 0,45 del DPO, buscando conservar las ganancias del DPO sin sobreoptimizar. El entrenamiento excluyó explícitamente devanagari y sharada, con 1.043 elementos en lista de bloqueo de evaluación.

## Capacidades

- Generación de texto conversacional bilingüe kashmiri (perso-árabe) e inglés.
- Salida estructurada nativa en JSON con claves ks (respuesta en kashmiri), rom (transliteración romana), en (significado en inglés) y facts (2-4 pares clave-valor).
- Razonamiento lógico en inglés y gramática kashmiri (15/15 en gramática y 15/15 en abstención según el autor).
- Comportamiento de abstención ante incertidumbre (15/15 en uqab_truth_60).
- Pureza de escritura: cero fugas a devanagari o urdu en las pruebas del autor.
- No se documenta soporte de tool calling, function calling ni capacidades multimodales (visión/audio).

## Casos de uso

- Atención al ciudadano en kashmiri: el modelo puede gestionar conversaciones multi-turno en perso-árabe con diacríticos correctos, evitando la deriva hacia urdu que presentan los modelos generalistas.
- Generación de tarjetas de interfaz JSON: integración en aplicaciones móviles o web que necesiten mostrar respuestas en kashmiri con transliteración y traducción al inglés, usando el esquema {"ks","rom","en","facts"}.
- Traducción asistida inglés-kashmiri en contextos de contenido educativo o noticioso, aunque el autor recomienda modelos específicos de traducción para esa tarea.
- Sistemas de RAG para trivia y conocimiento regional de Cachemira: el modelo se diseñó para combinarse con búsqueda verificada, dado que su recuerdo factual sin RAG es de 6/15 en trivia nicho.
- Asistentes de escritura con corrección diacrítica: útil para revisar precisión de diacríticos y concordancia gramatical en textos en kashmiri.
- Investigación lingüística sobre kashmiri perso-árabe: banco de pruebas para evaluar diacritización, abstención y pureza de escritura en un idioma de bajos recursos.
- Chatbot de bajo coste en GPU única: al ser un 9B en safetensors, puede desplegarse en una GPU L40S (donde el autor ejecutó sus evaluaciones) o con cuantización en GPUs consumer.

## Benchmarks y rendimiento

Resultados publicados por el autor en el gate de promoción sobre L40S (0 fugas a indic/devanagari en todos los modelos):

| Modelo | ud_zaan EN→KS (n=179) | m/w | KS→EN | OPUS EN→KS (n=194) | m/w | probes_35 | uqab_truth_60 (f, a, g, l) |
|---|---:|---:|---:|---:|---:|---:|---|
| Uqab 1.0 (baseline) | 26,05 / 3,27 BLEU | 0,796 | 60,46 | 26,56 / 4,93 BLEU | 0,682 | 16/35 | 48/60 (6, 15, 13, 14) |
| Uqab 1.1 SFT (α=0,00) | 25,52 / 3,73 BLEU | 0,753 | 60,62 | 28,12 / 6,49 BLEU | 0,763 | 17/35 | 48/60 (6, 14, 14, 14) |
| Uqab 1.1 blend_a25 | 25,90 / 3,93 BLEU | 0,795 | 60,43 | 28,76 / 6,52 BLEU | 0,818 | 14/35 | 49/60 (6, 14, 15, 14) |
| Uqab 1.1 blend_a45 (promocionado) | 26,32 / 4,04 BLEU | 0,837 | 60,67 | 28,07 / 6,07 BLEU | 0,850 | 13/35 | 50/60 (6, 15, 15, 14) |
| Uqab 1.1 DPO (α=1,00) | 28,90 / 4,76 BLEU | 1,195 | 60,66 | 24,01 / 3,55 BLEU | 1,220 | 11/35 | 44/60 (6, 13, 11, 14) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con pesos safetensors en precisión completa (14,2 GB de repo) se requiere aproximadamente una GPU con 16-24 GB de VRAM; con cuantización a 8 o 4 bits podría caber en GPUs consumer de 12-16 GB.
- GPU recomendadas: el autor ejecutó las evaluaciones en una L40S; para producción se recomiendan A100, H100 o L40S.
- Cabe en GPU consumer: probablemente en RTX 4090 (24 GB) en precisión nativa; en GPUs de 12-16 GB solo con cuantización no publicada.
- Opciones de despliegue: vLLM, TGI o llama.cpp (para cuantizaciones GGUF no publicadas); el autor ofrece una demo en Hugging Face Space.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Uqab 1.1 (blend_a45) | 8,954B | No disponible | ks, en | Apache 2.0 | Especializado en kashmiri perso-árabe, DPO, tarjetas JSON |
| Uqab 1.0 | 8,954B | No disponible | ks, en | Apache 2.0 | Baseline; menor BLEU y 48/60 en uqab_truth_60 |
| Qwen/Qwen3.5-9B | 9B (aprox.) | No disponible | Multilingüe | Apache 2.0 | Modelo base; no especializado en kashmiri |
| kashmiri-rotary-it2-1b-en2ks / ks2en | 1B (aprox.) | No disponible | ks, en | No disponible | Modelos dedicados a traducción EN↔KS del mismo autor |

## Limitaciones y advertencias

- Es un checkpoint de investigación: el autor recomienda verificar afirmaciones factuales o combinar con RAG.
- El recuerdo factual sin RAG en trivia nicho de Cachemira es bajo (6/15 en uqab_truth_60); riesgo de alucinación en conocimiento específico.
- Los resultados de probes_35 (13/35) indican que las comprobaciones estrictas por subcadena pueden no reflejar sinónimos válidos; el rendimiento en tareas abiertas es incierto.
- Contexto máximo no documentado; el entrenamiento usó bloques de 1.536 tokens, por lo que secuencias muy largas pueden degradar la calidad.
- Solo cubre kashmiri (perso-árabe) e inglés; no soporta devanagari ni sharada por diseño.
- Licencia Apache 2.0 permite uso comercial, pero el modelo hereda los sesgos y limitaciones de Qwen3.5-9B.
- No se documentan cuantizaciones oficiales ni benchmarks estándar que permitan comparación directa con otros modelos.

## Enlaces

- Hugging Face: https://huggingface.co/Sameer0313/uqab-1.1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Versión anterior: https://huggingface.co/Sameer0313/uqab-1.0
- Traducción EN→KS: https://huggingface.co/Sameer0313/kashmiri-rotary-it2-1b-en2ks
- Traducción KS→EN: https://huggingface.co/Sameer0313/kashmiri-rotary-it2-1b-ks2en
- Demo en Hugging Face Space: https://huggingface.co/spaces/Sameer0313/cipher-kashmiri-stt
