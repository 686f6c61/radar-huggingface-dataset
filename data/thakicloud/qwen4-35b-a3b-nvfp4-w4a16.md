# ThakiCloud/Qwen4-35B-A3B-NVFP4-W4A16

## Resumen

ThakiCloud/Qwen4-35B-A3B-NVFP4-W4A16 es una cuantización de solo pesos (W4A16) del modelo Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con capacidad de entrada imagen-texto y salida de texto. La cuantización aplica NVFP4 únicamente a los pesos de los expertos enrutados (40 capas × 256 expertos × gate/up/down = 30.720 lineales), mientras que la atención, los expertos compartidos, el router, los embeddings, el `lm_head`, la tabla de embeddings N-gram (PLE), la cabeza MTP y la torre de visión permanecen en BF16.

El checkpoint ocupa 67,4 GB en disco, pero la memoria de pesos en GPU medida al cargar es de 23,2 GiB (frente a 66,29 GiB en BF16), ya que la tabla PLE en BF16 (~41 GB) no reside en la GPU en la configuración del autor. El modelo está publicado como "Research Preview v0.1" y el autor no reclama no-inferioridad estadística ni evaluación independiente a gran escala. Es relevante ahora porque demuestra una receta reproducible de cuantización NVFP4 para MoE con soporte en vLLM, incluyendo decodificación especulativa nativa mediante cabeza MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con torre de visión y cabeza MTP; cuantización de solo pesos |
| Parametros totales | 40.717.134.483 (metadatos del Hub) |
| Parametros activos | 35B-A3B según el modelo base (valor exacto de activos no disponible en la información) |
| Longitud de contexto | No especificada en la model card; la configuración de servicio verificada usa `--max-model-len 16384` |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, grupo 16, escala FP8) en expertos enrutados; resto en BF16; KV cache en NVFP4 |
| Idiomas soportados | en, ko, ja, zh, ar |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, `nvfp4-pack-quantized`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas y 256 expertos por capa en las capas enrutadas, además de expertos compartidos, router, embeddings, `lm_head`, una tabla de embeddings N-gram (PLE) y una cabeza MTP para decodificación especulativa. También incluye una torre de visión, lo que habilita la entrada imagen-texto. La cuantización se realizó con el preset NVFP4 de `llmcompressor` (`QuantizationModifier`), en modo weight-only sin calibración, aplicando FP4 E2M1 con grupo 16 y escala FP8 a los 30.720 tensores lineales de los expertos enrutados. El autor indica explícitamente que se trata de una reproducción de métodos existentes, no de un algoritmo nuevo.

No se dispone de datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada. La cuantización no requirió calibración para W4A16; el autor menciona que su variante W4A4 usó 489 muestras de calibración (FineWeb-2, FineWeb-Edu, FineMath, Dolly-15k, GSM8K y muestras generadas por un Qwen3.8-27B interno), datos que no se redistribuyen. El kernel MoE observado en el servidor es `MarlinExperts [w=nvfp4, a=none]`, ruta weight-only. La configuración de cuantización incluye `re:^mtp\..*` en `quantization_config.ignore` para que la cabeza MTP en BF16 cargue en vLLM.

## Capacidades

- Generación de texto y razonamiento con modo de razonamiento (parser `qwen4` en vLLM).
- Entrada imagen-texto (pipeline `image-text-to-text`), con torre de visión en BF16.
- Tool calling / function calling nativo (flags `--enable-auto-tool-choice --tool-call-parser qwen4`).
- Decodificación especulativa nativa mediante cabeza MTP incluida en el checkpoint (`--speculative-config '{"method":"mtp","num_speculative_tokens":1}'`).
- Capacidades multilingües en inglés, coreano, japonés, chino y árabe.
- Uso en agentes y razonamiento multi-paso (el conjunto de desarrollo interno del autor es "knowledge-choice and tool-call heavy").
- Compatible con endpoints (`endpoints_compatible` en los tags del Hub).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar sistemas internos; la ventana de servicio verificada es de 16.384 tokens y el autor recomienda evaluar el comportamiento en contexto largo antes de producción.
- Generación de código en producción: el soporte de tool calling y el parser `qwen4` permiten integrarlo en pipelines de CI/CD como agente que invoca herramientas; la cuantización W4A16 reduce la memoria de pesos en GPU de 66,29 GiB a 23,2 GiB, lo que facilita el despliegue.
- Agentes de razonamiento multi-paso: la cabeza MTP nativa acelera la generación (428 tokens/s a concurrencia 1 frente a 294 sin MTP en el benchmark del autor en B200), útil en bucles de agente con muchas llamadas cortas.
- Procesamiento de documentos con imágenes: al aceptar entrada imagen-texto, sirve para extracción de información de capturas, formularios o diagramas combinada con salida estructurada mediante tool calling.
- Despliegue multilingüe en mercados asiáticos y de Oriente Medio: cubre inglés, coreano, japonés, chino y árabe, aunque el autor advierte que la calidad por idioma no se validó por separado más allá del desglose del conjunto de desarrollo.
- Servicio de alto rendimiento con vLLM: con KV cache en NVFP4 y MTP activado, el autor midió 5.653 tokens/s de salida a concurrencia 64 en una B200, adecuado para cargas de inferencia con muchas peticiones concurrentes.
- Evaluación e investigación de cuantización NVFP4 en MoE: el checkpoint es una referencia reproducible (shards byte-idénticos al checkpoint evaluado, con un cambio de una línea en `config.json`) para estudiar el impacto de FP4 weight-only en modelos de mezcla de expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks públicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo reporta una evaluación interna de 965 ítems (knowledge-choice y tool-call heavy, multilingüe), no un benchmark público:

| Configuración | Precisión | Delta vs BF16 | Nota |
|---|---|---|---|
| BF16 | 84,56 % | — | Referencia |
| W4A16 | 84,46 % | -0,10 pp | Pares discordantes 28 vs 27; indistinguible en este conjunto, no es un resultado de no-inferioridad |

Rendimiento medido en una NVIDIA B200 (driver 580.65.06), prompts DEV, prefix caching desactivado, mediana de 3 ejecuciones (dispersión ≤ 3 %), tokens de salida por segundo:

| Configuración | c=1 | c=8 | c=64 |
|---|---|---|---|
| BF16 | 352 | 1.507 | 4.162 |
| W4A16 | 294 | 1.459 | 4.195 |
| BF16 + MTP1 | 471 | 1.972 | 5.552 |
| W4A16 + MTP1 | 428 | 2.018 | 5.653 |

Advertencias del autor: las ramas BF16 y W4A16 se ejecutaron seguidas en el mismo pod, pero MTP-off y MTP-on fueron trabajos separados (mismo modelo de GPU, nodo físico no registrado); las salidas DEV son cortas y pueden no representar otras cargas; la preservación de calidad con MTP solo se comprobó a concurrencia ≤ 13. El truncado a 8.192 tokens afectó a la comparación de precisión (no contabilizado por separado). Las diferencias por idioma están dentro del ruido de muestra pequeña. La degradación a nivel de logits es real pero pequeña: KL_topk ≈ 0,0099 y acuerdo top-1 del 98,1 % entre dos ejecuciones BF16.

## Requisitos de hardware

- VRAM de pesos en GPU medida al cargar: 23,2 GiB en W4A16 frente a 66,29 GiB en BF16. El uso de memoria host no se midió; la tabla PLE en BF16 (~41 GB) no reside en GPU en la configuración del autor.
- GPU recomendada: NVIDIA B200 (única GPU en la que se midió). El autor no reporta pruebas en otras GPU.
- Cabe en GPU de consumo: no disponible; no hay mediciones en RTX 4090 ni similares, y el tamaño de pesos en GPU (23,2 GiB) más KV cache y activaciones hace dudoso su encaje en GPU de 24 GB, pero no está verificado.
- Despliegue: verificado solo con la imagen `vllm/vllm-openai@sha256:63a160daa7b2c7eac713d2097c6d84d52d4ccf9a935788acdd610a563d39d286` (reporta `0.1.dev26393+gf247de72b`). No se probaron otras builds de vLLM; si la build carece de soporte Qwen4 NVFP4 MoE puede fallar al cargar. No se mencionan llama.cpp, Ollama ni TGI.
- Flags de servicio verificadas: `--trust-remote-code --tensor-parallel-size 1 --max-model-len 16384 --kv-cache-dtype nvfp4 --attention-config.indexer_kv_dtype fp8 --reasoning-parser qwen4 --enable-auto-tool-choice --tool-call-parser qwen4`.
- Throughput medido en B200: 294 tokens/s a concurrencia 1 en W4A16 (352 en BF16); 4.195 tokens/s a c=64 (4.162 en BF16); con MTP1, 428 a c=1 y 5.653 a c=64.
- Capacidad de KV cache: 4,62 M tokens en BF16 con 1 token MTP, que baja a 3,67 M tokens al activar MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThakiCloud/Qwen4-35B-A3B-NVFP4-W4A16 | 40,7B totales (base 35B-A3B) | No especificada (servicio verificado a 16.384) | NVFP4 weight-only en expertos, resto BF16 | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | No disponible en la información | BF16 | Apache-2.0 | Hugging Face |
| Variantes FP8/NVFP4-PLE de terceros | No disponible | No disponible | PLE cuantizada (archivos más pequeños) | No disponible | Mencionadas por el autor, sin enlace |

El autor indica que existen variantes FP8/NVFP4-PLE publicadas por otros con archivos más pequeños que este checkpoint (que mantiene la PLE en BF16, ~41 GB), pero no proporciona identificadores ni enlaces. No hay datos de benchmarks públicos para comparar el rendimiento con alternativas.

## Limitaciones y advertencias

- Research Preview: sin no-inferioridad estadística y sin evaluación independiente a gran escala. No debe describirse como "lossless".
- Rendimiento medido en una sola B200 con salidas cortas; el comportamiento en contexto largo y con presión de KV cache no está probado.
- MTP reduce la capacidad de KV cache (de 4,62 a 3,67 M tokens con 1 token MTP); 3 tokens MTP cargan pero reducen aún más la capacidad, y 1 token es la configuración recomendada.
- La tabla de embeddings N-gram se mantiene en BF16, por lo que el archivo (67,4 GB) es mayor que las variantes FP8/NVFP4-PLE de otros.
- Checkpoint probado con una única build de vLLM; otras builds pueden fallar al cargar si carecen de soporte Qwen4 NVFP4 MoE.
- La calidad con KV cache en BF16 no se midió; todos los números usan KV cache NVFP4.
- Idiomas: los mismos que el modelo base (en, ko, ja, zh, ar); la calidad por idioma no se validó por separado más allá del desglose del conjunto de desarrollo.
- Riesgo de alucinación y sesgos: no se reportan análisis específicos en la información disponible.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de la licencia; el autor remite a `LICENSE` y no ofrece garantía.
- Las ratios de throughput como "W4A16 + MTP1 es 1,36× BF16 a c=64" son ratios observados, no un experimento emparejado estricto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThakiCloud/Qwen4-35B-A3B-NVFP4-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tarjeta en coreano: https://huggingface.co/ThakiCloud/Qwen4-35B-A3B-NVFP4-W4A16/blob/main/MODEL_CARD.ko.md
- Imagen de vLLM verificada: `vllm/vllm-openai@sha256:63a160daa7b2c7eac713d2097c6d84d52d4ccf9a935788acdd610a563d39d286`
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la búsqueda web.
