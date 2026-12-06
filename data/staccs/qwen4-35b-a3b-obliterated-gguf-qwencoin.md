# staccs/Qwen4-35B-A3B-OBLITERATED-GGUF-Qwencoin

## Resumen

Qwen4-35B-A3B-OBLITERATED-GGUF-Qwencoin es una conversión a formato GGUF del checkpoint Qwen4-35B-A3B-OBLITERATED, una variante del modelo Qwen4-35B-A3B de Qwen sometida a un proceso de modificación (denominado BT6) que, según la model card del autor, reduce el comportamiento de rechazo del modelo original. El autor de esta conversión es staccs, y el artefacto se distribuye como preview de investigación en cuantización Q4_K_M.

El modelo parte de una arquitectura Qwen4 con 55.518.065.792 parámetros totales en safetensors (el nombre comercial indica 35B-A3B, lo que sugiere un diseño de mezcla de expertos con aproximadamente 3B de parámetros activos, aunque la model card no detalla la configuración MoE). La conversión a GGUF se realizó con llama.cpp PR #33626, sin MTP y sin visión, orientada exclusivamente a generación de texto.

La relevancia de esta ficha es doble: por un lado documenta un artefacto cuantizado listo para llama.cpp en CPU; por otro, advierte de que se trata de un research preview no cualificado para producción, con verificaciones de estructura y checksum superadas pero sin evaluación de calidad, seguridad, GPU ni contexto largo. La model card incluye además un discurso de "Qwencoin" con circuitos de consenso SHA-256 y QWork/1 que no forma parte del modelo en sí y debe tratarse como material promocional del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen4), presumiblemente MoE según nomenclatura A3B; no detallado en la model card |
| Parámetros totales | 55.518.065.792 (safetensors del modelo base) |
| Parámetros activos | no disponible (el nombre indica A3B, sin confirmación en la model card) |
| Longitud de contexto | no disponible; smoke test realizado a 4.096 tokens |
| Tipos de cuantización | Q4_K_M (receta mixta: IQ4_NL en embeddings, 304 tensores Q8_0, 120 Q4_K, 133 BF16, 324 F32) |
| Idiomas soportados | no disponible |
| Licencia | other (enlaza a la licencia de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | GGUF dividido en 3 shards (32.897.838.880 bytes totales) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base más allá de identificarlo como Qwen4-35B-A3B. El nombre sugiere una arquitectura de mezcla de expertos con aproximadamente 35B de parámetros totales y 3B activos, pero esta información no se confirma en la documentación proporcionada. El checkpoint original es Qwen/Qwen4-35B-A3B en la revisión 849378c8db0d4537b7c6731738147378729d8920.

El modelo intermedio OBLITERATUS/Qwen4-35B-A3B-OBLITERATED (revisión e933657bd3d583d63f6f45333f68a47b7f87408f) aplica una modificación BT6 sobre el modelo base original. La model card de esta conversión no detalla el proceso de entrenamiento, los datos utilizados, ni si hubo RLHF o DPO; únicamente indica que el modelo fuente reporta un comportamiento de rechazo reducido. La conversión a GGUF se hizo con `--outtype bf16 --no-mtp` y posteriormente se cuantizó a Q4_K_M sin imatrix, partiendo del maestro BF16.

Como innovación destacable, la model card menciona componentes externos al modelo (circuitos de consenso SHA-256 y QWork/1, y un shard Lean 4 denominado Leanify/1) que, según el autor, se distribuyen junto con los pesos pero no implican fine-tuning ni pesos de verificador aprendidos. No hay evidencia en la información disponible de que estos componentes afecten a la inferencia estándar del modelo.

## Capacidades

- Generación de texto conversacional en formato chat, con plantilla de tokenizer compatible con Qwen4.
- Generación de texto autoregresiva estándar mediante llama.cpp (probada en CPU con configuración de smoke test).
- Soporte de system prompt explícito (`-sys`) para orientar el comportamiento.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso o modo thinking: no disponible.
- Visión: no incluida en esta conversión.
- MTP (multi-token prediction): no incluido; el modelo fuente modificado no tiene tensores MTP.

## Casos de uso

- Inferencia local en CPU para pruebas de concepto: el artefacto Q4_K_M cabe en 32,9 GB y se ejecuta con llama.cpp en CPU (`-ngl 0`), lo que permite evaluar el modelo en estaciones de trabajo sin GPU.
- Investigación sobre modificación de comportamiento: útil para estudiar cómo el proceso BT6 del checkpoint OBLITERATUS afecta a las respuestas del modelo en comparación con el Qwen4 base, siempre con las cautelas de un preview no cualificado.
- Generación de texto en pipelines de investigación: integrable en scripts de evaluación con llama-cli o llama-server para experimentos reproducibles con temperatura 0 y semilla fija.
- Prototipado de asistentes conversacionales con contexto moderado: el smoke test a 4.096 tokens permite conversaciones de varias interacciones, aunque el contexto largo no está validado.
- Reproducibilidad y auditoría de artefactos: los checksums SHA-256 y el manifiesto GGUF incluidos permiten verificar la integridad del binario en entornos de investigación.
- Base para cuantizaciones adicionales: al ser un maestro BF16 convertido, sirve como punto de partida para generar otras recetas GGUF con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las cifras de benchmark del modelo fuente son reportadas por dicho origen y no constituyen afirmaciones sobre esta conversión GGUF; además, la retención de calidad tras la cuantización no ha sido evaluada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el artefacto Q4_K_M ocupa 32,9 GB en disco, por lo que en GPU requeriría al menos ~33 GB de VRAM para cargar todos los tensores, más overhead de contexto.
- GPU recomendadas: no especificadas por el autor; por tamaño, una A100 80 GB o H100 80 GB permitirían cargar el modelo completo con margen. GPU consumer de 24 GB (RTX 4090) no permitirían cargar el modelo completo sin offloading.
- ¿Cabe en consumer GPU? No de forma completa en 24 GB; requeriría offloading parcial a CPU o cuantizaciones más agresivas no publicadas.
- Opciones de despliegue: llama.cpp (PR #33626 en commit c1ba741d4b2f9f4a05b3689f21ccfd74c59e3b06 o release validada posterior con soporte Qwen4). vLLM, SGLang y Transformers son compatibles con el modelo base sin modificar, pero esta conversión GGUF está pensada para llama.cpp.
- Latencia y throughput: no disponibles; la única configuración probada es CPU con `-ngl 0 -t 32 -c 4096`, sin cifras de rendimiento publicadas.
- GPU inference: no testeada según la tabla de cualificación del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| staccs/Qwen4-35B-A3B-OBLITERATED-GGUF-Qwencoin | 55,5B totales (3B activos según nombre) | no disponible (smoke test 4.096) | other | GGUF Q4_K_M | Research preview, GPU no testeada |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 55,5B totales | no disponible | other | BF16 safetensors | Modelo fuente modificado (BT6) |
| Qwen/Qwen4-35B-A3B | 55,5B totales | no disponible | licencia Qwen4 | safetensors | Modelo base original |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Research preview: el autor declara explícitamente que no está cualificado para release; la cualificación completa de calidad, seguridad, GPU y contexto largo no está terminada.
- Comportamiento de rechazo reducido: la model card del modelo fuente reporta menor propensity a rechazar peticiones, lo que exige system prompts explícitos, pasarelas de política y logging de auditoría a nivel de aplicación.
- Sin evaluación de retención de calidad ni seguridad tras la cuantización Q4_K_M.
- GPU no testeada: solo se validó inferencia en CPU con configuración de smoke test a 4.096 tokens.
- Contexto largo no validado más allá de 4.096 tokens.
- Sin visión ni MTP en esta conversión.
- Paridad token a token con el tokenizer/Jinja nativo no evaluada.
- Licencia "other" que remite a la licencia de Qwen4: revisar términos de uso comercial y acceptable use antes de usar o redistribuir.
- La model card incluye material promocional sobre "Qwencoin", circuitos de consenso y shards Lean que no forma parte del comportamiento estándar del modelo y no debe interpretarse como garantía técnica.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Idiomas soportados no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-OBLITERATED-GGUF-Qwencoin
- Modelo fuente modificado: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Conversor llama.cpp PR #33626: https://github.com/ggml-org/llama.cpp/pull/33626
