# Theunixroot/Qwen4-9B-A3B

## Resumen

Qwen4-9B-A3B es un artefacto de investigación publicado por el usuario Theunixroot en Hugging Face: se trata de una versión podada estructuralmente del modelo Qwen/Qwen4-35B-A3B, reducida de 256 a 48 expertos por capa sin ningún tipo de entrenamiento posterior (cero pasos de gradiente). El resultado es un Mixture-of-Experts de 9.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, manteniendo la arquitectura Qwen4MoeForCausalLM y la licencia Apache 2.0 del modelo base. El autor lo etiqueta explícitamente como "research artifact, not a chat model" y advierte que no supera la puerta de coherencia (perplejidad 3 veces la del profesor, batería greedy de 6/12 con 4 respuestas en bucles de repetición).

El interés técnico del checkpoint reside en que documenta de forma reproducible el paso de poda aislado, antes del "healing pass" que da lugar al modelo curado publicado en la rama principal. La selección de expertos se realizó con el criterio C3b (variante suma del saliency REAP, arXiv 2510.13999) sobre un corpus de calibración multilingüe de 98.304 tokens, y se compactó la tabla de embeddings por capa (PLE) del profesor de aproximadamente 20.500 millones de parámetros a 151,7 millones mediante una tabla de n-gramas de 1.185.792 × 128 filas.

La relevancia es doble: por un lado sirve como referencia metodológica para estudiar la poda de MoE sin coste de entrenamiento; por otro, sus resultados negativos (las variantes en forma cerrada de la PLE compacta no superan la selección top-1, y la similitud coseno no correlaciona con la perplejidad) delimitan el techo alcanzable sin gradientes. No es un modelo para producción ni para conversación directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForCausalLM (`qwen4_moe_text`), Mixture-of-Experts con 40 capas y 48 expertos enrutados por capa, top-8 |
| Parametros totales | 8.999.892.131 (9,0B) |
| Parametros activos | ~3B por token (top-8 sobre 48 expertos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo; el autor menciona una conversion Q4_K_M (norm gate 154/154 PASS) y un tercero publica una version IQ1_S |
| Idiomas soportados | no disponible en la model card (el corpus de calibracion cubre EN, ES, codigo, etiquetas think y chat) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (5 shards, BF16, 17.999.784.472 bytes); existe conversion GGUF Q4_K_M |

## Arquitectura y entrenamiento

El modelo es un transformer MoE derivado del profesor Qwen4-35B-A3B. La poda reduce los expertos enrutados de 256 a 48 por capa, recortando las filas del router con los mismos índices y copiando los pesos de los expertos conservados byte a byte, sin recuantizar. El top-k de enrutamiento se mantiene en 8. Se eliminaron la torre de visión y las cabezas `mtp.*`. Los tensores se conservan en BF16 original, salvo tres buffers de n-gramas en I64.

La selección de expertos emplea el criterio C3b = REAP-total (suma sobre tokens enrutados de la puerta del router multiplicada por la norma L2 de la salida del experto), calculado sobre un corpus de calibración multidisciplinar de 98.304 tokens. La tabla PLE del profesor (unos 20.500 millones de parámetros) se sustituye por una tabla compacta de 1.185.792 × 128 filas con `ngram_vocab_size_base = 74000` (151,7 millones de parámetros); cada slot agrupa unas 26 filas del profesor y conserva el vector del n-grama colisionante más frecuente, con frecuencias extraídas de un corpus de 4,01 millones de tokens. No hay ningún paso de entrenamiento, RLHF ni DPO: es cirugía estructural pura sobre pesos preentrenados.

## Capacidades

- Generación de texto base: el modelo produce texto, pero el autor advierte que no es apto para chat directo (falla la puerta de coherencia).
- Razonamiento: el dominio de etiquetas think es el mejor recuperado (perplejidad 5,38 frente a 4,64 del profesor, 1,16×).
- Código: perplejidad de 14,1 frente a 3,36 del profesor en el dominio de código.
- Multilingüe: calibrado con corpus EN/ES; el inglés es el dominio más débil (5,9× el profesor en los chunks base).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo no supera la coherencia mínima.
- Capacidades especiales: ninguna; es un checkpoint de investigación para reproducir el paso de poda.
- Visión y audio: no soportados (torre de visión eliminada).

## Casos de uso

- Estudio de métodos de poda MoE: sirve como checkpoint de referencia exacto para reproducir la selección C3b y comparar contra otras estrategias (softmax mass, top-8 retention) bajo el mismo harness fp32 por capas.
- Reproducción de experimentos de PLE compacta: permite verificar que la selección top-1 por slot es el techo sin entrenamiento y que las variantes en forma cerrada (media ponderada, shrinkage, medias afiladas) no mejoran la perplejidad.
- Investigación sobre criterios de saliency: útil para contrastar REAP-total frente a alternativas y documentar que la retención de activaciones top-8 no predice la perplejidad final (27,16 vs 20,77 PPL base 8).
- Base para un healing pass: es el punto de partida exacto del proceso de curación que produce el modelo de la rama principal; un investigador puede aplicar sus propios pasos de gradiente y medir la mejora.
- Análisis de fidelidad de tablas n-grama: el checkpoint y sus ablaciones permiten estudiar cuánto aporta una tabla PLE compacta (solo el 12-30 % de las consultas devuelven el vector idéntico del profesor y aun así la tabla es fuertemente útil).
- Docencia y divulgación técnica: ejemplo real y medido de que la poda sin entrenamiento degrada la perplejidad 3× y rompe la coherencia, útil para explicar por qué el fine-tuning de reparación es necesario en pipelines de compresión de MoE.

## Benchmarks y rendimiento

Resultados del harness fp32 capa por capa, 16 chunks retenidos de 256 tokens, deduplicados contra el corpus de calibración (solapamiento de 8-gramas ≤ 0,02). Profesor = Qwen4-35B-A3B BF16 con su PLE exacta.

| Metrica | Profesor 35B-A3B | v1 (softmax mass) | v2 (este tag) | AGofficial/Qwen4-9b-Preview |
|---|---:|---:|---:|---:|
| PPL, 8 chunks base | 6,92 | 35,45 (5,1×) | 20,77 (3,0×) | no medido |
| PPL, 16 chunks | 7,45 | 63,12 | 34,15 (−46 % vs v1) | no medido |
| EN | 12,7 | 153,6 | 74,8 | no medido |
| ES | 11,6 | 31,3 | 32,7 | no medido |
| Codigo | 3,36 | 17,4 | 14,1 | no medido |
| Etiquetas think | 4,64 | 18,9 | 5,38 (1,16×) | no medido |
| Bateria greedy Q4_K_M (aciertos / bucles) | — | 4/12 / 6 | 6/12 / 4 | 7/12 / 5 (IQ1_S) |
| Puerta de coherencia (PPL ≤ 2,5×, ≥ 7/12, ≤ 2 bucles) | — | falla | falla (`COHERENT: false`) | falla |

Ablaciones de PLE (diagnóstico, no checkpoints):

| Variante | Resultado |
|---|---|
| v2 tal cual (PLE compacta, vector top-1 por slot) | PPL base 8: 20,77 (3,0×) |
| v2 con PLE exacta del profesor | PPL base 8: 15,73 (2,27×); 16 chunks: 25,53 |
| v1 con PLE de `layers.1` a cero | 186,8 vs 37,9 con su PLE compacta (≈5× peor) |
| v1 con PLE exacta del profesor | 35,9 vs 51,3 con la compacta (−30 %) |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: unos 18 GB solo de pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 24 GB para contexto corto.
- Cuantización Q4_K_M: reduce el peso a aproximadamente 5-6 GB, apto para GPUs de consumo con 8-12 GB.
- GPUs recomendadas: A100 40/80 GB o H100 para BF16 sin cuantizar; RTX 4090 (24 GB) para BF16 con contexto moderado; RTX 3090/4080 o superiores para Q4_K_M.
- Cabe en GPU de consumo: sí, en cuantización Q4_K_M en tarjetas de 8 GB o más; en BF16 requiere 24 GB o más.
- Opciones de despliegue: transformers (librería declarada), llama.cpp (existe conversión Q4_K_M validada con norm gate 154/154), vLLM y TGI no confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Qwen4-9B-A3B (este tag) | 9,0B / ~3B | no disponible | Apache 2.0 | Checkpoint de investigación, falla coherencia |
| Qwen/Qwen4-35B-A3B (profesor) | 35B / ~3B | no disponible | Apache 2.0 | Modelo base completo, PPL 6,92 en 8 chunks |
| AGofficial/Qwen4-9b-Preview | no disponible | no disponible | no disponible | Cirugía cero-entrenamiento sobre IQ1_S, 7/12 en batería greedy, solapamiento de expertos del 17,9 % con este modelo |
| Rama main de Theunixroot/Qwen4-9B-A3B (v3-healed) | 9,0B / ~3B | no disponible | Apache 2.0 | Versión curada con healing pass, coherente según el autor |

## Limitaciones y advertencias

- No es un modelo de chat: el autor lo declara explícitamente como artefacto de investigación y advierte de que falla la puerta de coherencia (`COHERENT: false`).
- Perplejidad 3,0× la del profesor en los chunks base y hasta 5,9× en inglés; 4 de 12 respuestas de la batería greedy caen en bucles de repetición.
- La tabla PLE compacta cuesta aproximadamente un 25 % de perplejidad (20,77 frente a 15,73 con la PLE exacta); incluso el techo con PLE exacta (2,27×) es la única variante que queda por debajo de la puerta de 2,5×.
- El inglés es el dominio más degradado; el español apenas mejora respecto a v1 (32,7 frente a 31,3).
- Riesgo elevado de alucinación y de degeneración en generaciones largas por los bucles de repetición observados.
- Sesgos conocidos: no documentados en la información disponible; hereda los del modelo base Qwen4-35B-A3B.
- Licencia Apache 2.0 permite uso comercial, pero el propio autor desaconseja su uso en producción; el uso comercial del checkpoint sin curar no es razonable por su falta de coherencia.
- La torre de visión y las cabezas `mtp.*` fueron eliminadas, por lo que no hay capacidades multimodales ni de predicción multi-token.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Enlaces

- Hugging Face (este tag v2): https://huggingface.co/Theunixroot/Qwen4-9B-A3B
- Rama principal con el modelo curado (tag v3-healed): https://huggingface.co/Theunixroot/Qwen4-9B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper del criterio REAP: https://arxiv.org/abs/2510.13999
- Modelo de referencia de terceros: AGofficial/Qwen4-9b-Preview (enlace no disponible en la información proporcionada)
