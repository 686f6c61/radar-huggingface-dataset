# swarmagents/Qwen4-35B-A3B-Bonsai-GGUF

## Resumen

Qwen4-35B-A3B-Bonsai-GGUF es una cuantización GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario swarmagents bajo licencia Apache 2.0. No se trata de una conversión convencional: el autor ha aplicado una poda estructural REAP-25 sobre el modelo base, reduciendo los expertos enrutados de 256 a 192 en cada una de las 41 capas (incluida la capa MTP `blk.40`), y ha rebanado los pesos byte a byte desde una versión intermedia denominada `Qwen4-35B-A3B-Pro.gguf` para evitar distorsión por recuantización.

El resultado es un GGUF monolítico (sin sharding) de 36,44 GiB en disco, con 16,16 GiB de pesos activos y una tabla `per_layer_token_embd` en Q8_0 embebida que tanto Ollama como `llama-server` pueden mapear en memoria desde SSD, manteniendo solo el backbone activo en VRAM. Según las mediciones del autor, conserva el 95% del rendimiento del modelo de referencia (38/40 en su suite de evaluación) con una penalización de perplejidad de +0,1525 y un KLD medio de 0,14080 frente a la referencia.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de compresión MoE (REAP estructural con calibración amplia) que va más allá de la cuantización clásica; por otro, el modelo base Qwen4-35B-A3B y su arquitectura exacta no están descritos en la información disponible, por lo que varias especificaciones deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con 41 capas y capa MTP; detalles completos no disponibles |
| Parametros totales | 48.116.926.336 (según safetensors del modelo base) |
| Parametros activos | no disponible (el modelo base se denomina A3B, pero no se confirma el número exacto) |
| Longitud de contexto | 65.536 tokens (configuración recomendada `num_ctx 65536` en Ollama y `-c 65536` en llama-server) |
| Tipos de cuantizacion | GGUF con expertos supervivientes a 4/5 bits y tabla `per_layer_token_embd` en Q8_0; KV cache recomendada en q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF monolítico (single-file, unsharded), 36,44 GiB en disco |

## Arquitectura y entrenamiento

El modelo es un MoE transformer con 41 capas, cada una con expertos enrutados (originalmente 256, reducidos a 192) y una capa MTP (multi-token prediction) adicional en `blk.40`. La poda se realizó con REAP-25 estructural sobre todas las capas, puntuando los expertos con una métrica `reap_blend` que combina un 40% del ranking REAP clásico y un 60% del ranking REAP-flow. La calibración empleó un conjunto amplio (`calib_qwen4_balanced_512`, con hash SHA-256 documentado en el bundle de reproducibilidad).

El corte se hizo byte a byte desde `Qwen4-35B-A3B-Pro.gguf`, preservando los expertos supervivientes a su precisión original de 4/5 bits y sin recuantizar. La tabla Engram (`per_layer_token_embd`) se mantiene en Q8_0 y se mapea desde SSD, de modo que solo el backbone activo (16,16 GiB) reside en GPU o memoria unificada. El autor incluye decodificación especulativa con borrador MTP (`--spec-type draft-mtp --spec-draft-n-max 2`) y una variante `Modelfile.nomtp` para ejecuciones con RAM ajustada. No se dispone de información sobre el dataset de entrenamiento original del modelo base, volumen de tokens, ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno, con ventana de contexto de 65.536 tokens.
- Razonamiento y matemáticas: la suite del autor otorga 10/10 en matemáticas y 9/10 en coding para la variante Bonsai.
- Generación de código: 9/10 en la evaluación de coding del informe, con soporte para agentes de programación vía `ollama launch claude` y `ollama launch opencode`.
- Tool calling / function calling: 10/10 en la evaluación de herramientas del autor.
- Razonamiento multi-paso y uso como agente: compatible con flujos de agentes a través de Ollama y llama-server con plantilla Jinja (`--jinja`).
- Decodificación especulativa con borrador MTP integrado, que acelera la generación en configuraciones con suficiente memoria.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no confirmado en la documentación disponible (la model card no menciona etiquetas think).
- Visión y audio: no disponibles; el modelo se declara explícitamente text-only.

## Casos de uso

- Agentes de programación en local: el modelo se integra con Claude Code y OpenCode mediante `ollama launch`, y su puntuación de 9/10 en coding y 10/10 en tools lo hace adecuado para tareas de edición de código con llamadas a herramientas en un portátil o estación con 16-20 GiB de memoria disponible.
- Asistente conversacional de contexto largo: con 65.536 tokens de ventana puede mantener conversaciones multi-turno sobre documentación extensa o historiales de soporte sin truncar, usando `num_ctx 65536` y KV cache en q8_0.
- Automatización de atención al cliente: el soporte de tool calling permite conectar el modelo a APIs de ticketing o CRM; la licencia Apache 2.0 facilita su despliegue comercial sin restricciones de atribución adicionales.
- Razonamiento matemático y análisis técnico: la evaluación interna de 10/10 en matemáticas sugiere uso en resolución de problemas cuantitativos, verificación de cálculos y generación de explicaciones paso a paso.
- Despliegue en hardware de consumo: con 16,16 GiB de pesos activos y mapeo de la tabla Engram desde SSD, cabe en GPUs de 24 GB (RTX 4090, RTX 3090) y en Macs con memoria unificada de 24 GB o más, manteniendo el resto del GGUF en disco.
- Servidor de inferencia ligero: `llama-server` con `--lazy-mode auto -fa on --jinja` permite exponer el modelo como endpoint compatible con la API de OpenAI para prototipos y entornos de desarrollo.
- Experimentación con poda MoE: el bundle de reproducibilidad (keep set, calibración, Modelfile) sirve como referencia para investigadores que quieran replicar o extender la técnica REAP estructural sobre otros modelos.

## Benchmarks y rendimiento

Datos verbatim del `EVAL_REPORT.md` del autor, medidos sobre 25 chunks retenidos frente a `qwen4-pro` (referencia de 20,50 GiB):

| Variante | Pesos activos | GGUF total (SSD) | RAM/RSS medida | Decode / Prefill (tok/s) | Mean KLD | Top-1 Match | PPL Delta | Coding | Tools | Math | LongCtx/Know | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qwen4-pro` (referencia) | 20,50 GiB | 40,78 GiB | 20,36 GiB | 57,9 / 771,0 | 0,00000 | 100,00% | +0,0000 | 10/10 | 10/10 | 10/10 | 10/10 | 40/40 (100,0%) |
| `qwen4-bonsai` (esta ficha) | 16,16 GiB | 36,44 GiB | 16,86 GiB | 58,0 / 791,6 | 0,14080 | 92,66% | +0,1525 | 9/10 | 10/10 | 10/10 | 9/10 | 38/40 (95,0%) |
| `qwen4-lite` (OptiQ) | 16,18 GiB | 36,46 GiB | 16,89 GiB | 60,0 / 819,5 | 0,08460 | 92,96% | -0,0092 | 9/10 | 10/10 | 10/10 | 10/10 | 39/40 (97,5%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; los datos anteriores son evaluaciones internas del autor contra su propia referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16,16 GiB de pesos activos más KV cache; con KV cache q8_0 y contexto de 65.536 tokens, el consumo total puede situarse en torno a 18-20 GiB, aunque el autor no publica una cifra exacta de VRAM pico.
- Almacenamiento: 36,44 GiB en SSD para el GGUF completo; el autor recomienda explícitamente mantener el almacén de modelos de Ollama en SSD para el mapeo de la tabla Engram.
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) para carga completa del backbone activo; A100 o H100 para servir a varios usuarios en paralelo; Macs con memoria unificada de 24 GB o más como alternativa.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB; en tarjetas de 16 GB requeriría offloading parcial y el rendimiento caería de forma notable.
- Opciones de despliegue: Ollama (>= 0.40.21, con `OLLAMA_KV_CACHE_TYPE=q8_0` y `OLLAMA_FLASH_ATTENTION=1`), `llama-server` con `--lazy-mode auto -fa on --jinja`, y variantes `Modelfile` / `Modelfile.nomtp` para importación local.
- Latencia y throughput: 58,0 tok/s de decodificación y 791,6 tok/s de prefill según la medición del autor en su hardware (no especificado); el prefill es ligeramente superior al de la referencia pese a tener menos pesos activos.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Pesos activos | Contexto | Calidad relativa (suite del autor) | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Bonsai (esta ficha) | 48,1 B (base) | 16,16 GiB | 65.536 | 38/40 (95,0%) | Apache 2.0 |
| Qwen4-35B-A3B-Pro (referencia del autor) | 48,1 B (base) | 20,50 GiB | no disponible | 40/40 (100,0%) | Apache 2.0 |
| Qwen4-35B-A3B-Lite (OptiQ) | 48,1 B (base) | 16,18 GiB | no disponible | 39/40 (97,5%) | Apache 2.0 |
| Modelos MoE de ~30-50 B de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con alternativas externas no está disponible en la información proporcionada; las tres variantes listadas derivan del mismo modelo base y comparten licencia.

## Limitaciones y advertencias

- La poda REAP-25 elimina 64 expertos por capa (de 256 a 192); aunque el autor reporta una retención del 95% en su suite, es esperable una degradación en dominios poco representados en el conjunto de calibración.
- El PPL Delta de +0,1525 y un Top-1 Match del 92,66% implican que aproximadamente 1 de cada 13 tokens predichos difiere del modelo de referencia; en tareas de alta precisión (código crítico, matemáticas formales) conviene validar las salidas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad ni de sesgos en la información disponible.
- El modelo es text-only y no soporta visión ni audio, lo que limita casos de uso multimodales.
- Los idiomas soportados no están documentados; no se puede garantizar un rendimiento homogéneo fuera del inglés y el chino sin evaluación adicional.
- Requiere Ollama >= 0.40.21 y un SSD para el mapeo de la tabla Engram; en discos mecánicos o almacenamiento en red el rendimiento puede degradarse de forma severa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y las fechas de creación (2026-12-11) no son verificables; se recomienda tratar las métricas del autor como no auditadas de forma independiente.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener términos adicionales que conviene revisar antes de desplegar en producción.

## Enlaces

- Hugging Face: https://huggingface.co/swarmagents/Qwen4-35B-A3B-Bonsai-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Bundle de reproducibilidad (referenciado en la model card): `Modelfile`, `Modelfile.nomtp`, `reap192_keep_set.json`, `calib_qwen4_balanced_512.sha256`
- Paper de REAP: no disponible en la información proporcionada
- Blog o demo del autor: no disponible en la información proporcionada
