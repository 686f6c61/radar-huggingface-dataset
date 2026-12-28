# shima-ai/Tamaki-3B-FP8

## Resumen

Tamaki-3B v1.0 FP8 es la variante cuantizada en FP8 del modelo de razonamiento Tamaki-3B de Shima AI, derivado de Nanbeige4.3-3B. Se trata de un modelo de 3B parámetros (4.170.589.184 pesos según los metadatos del Hub) orientado a razonamiento con contexto largo, con una arquitectura de KV cache rediseñada que reduce el consumo de memoria en un factor de 4,4× respecto al modelo base (de 24,75 GiB a 5,68 GiB en `q4_0` a 512K de contexto).

La aportación técnica principal es el esquema `10G_loopshare_8KV`: atención de ventana deslizante híbrida (`W=4096, S=256`), compartición de KV entre bucles (loop-KV sharing) y solo 10 slots globales únicos en lugar de los 44 del modelo original. Esto permite inferencia completa en BF16 con 128K de contexto en una única GPU de consumo de 16 GB (RTX 5060 Ti, 13,26 GiB de VRAM pico).

La variante FP8 es una cuantización weight-only E4M3FN por fila mediante `torchao` (`Float8WeightOnlyConfig`), con 4,85 GiB en disco y 5,23 GiB de VRAM. Es relevante ahora porque demuestra que el ajuste por RL (LoRA-GRPO en BF16) y la destilación on-policy se pueden ejecutar en hardware de consumo, abriendo la puerta a modelos de razonamiento de contexto largo entrenados fuera de clústeres de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención de ventana deslizante híbrida y compartición de KV entre bucles (loop-KV sharing); config `10G_loopshare_8KV` |
| Parametros totales | 4.170.589.184 (metadatos del Hub; etiquetado como 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 512K en la configuración de KV (evaluado en RULER a 32K / 64K / 128K) |
| Tipos de cuantizacion | FP8 weight-only E4M3FN por fila (`torchao`); variantes BF16, INT4 y NVFP4 disponibles por separado |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 10,4 GB; 4,85 GiB en disco para FP8) |

## Arquitectura y entrenamiento

El modelo parte de Nanbeige/Nanbeige4.3-3B, que tiene 44 capas lógicas con KV cache bucleada. Tamaki-3B comprime esa KV cache 4,4× mediante tres mecanismos combinados: atención de ventana deslizante con ventana `W=4096` y paso `S=256` (23 slots deslizantes), compartición de KV entre bucles (11 slots compartidos, con mapeo `24←2, 26←4, 27←5, 28←6, 29←7, 30←8, 31←9, 32←10, 33←11, 34←12, 35←13`), y solo 10 slots globales únicos en las posiciones `[1, 2, 6, 8, 9, 10, 11, 15, 38, 39]`. Con 8 cabezas de KV, el resultado son 5,68 GiB de KV a 512K en `q4_0` frente a los 24,75 GiB del stock.

El entrenamiento se estructuró en fases. Las etapas 1 y 2 fueron destilación offline (caché de top-32 profesores) y destilación online en A100, produciendo el checkpoint `S2v2` con 50/50 de validez JSON/XML y 91,7% en RULER. La etapa 3A v2 aplicó destilación on-policy durante 15M de tokens con una receta anti-colapso: Teacher Top-K Local Support Matching (`K=64`), divergencia híbrida rKL/fKL (`fkl_weight=0.20`), `trunc_weight=0.0`, `unclosed_weight=0.25`, enmascarado de colas de repetición y Muon con momento cero (`adjust_lr_fn="match_rms_adamw"`). La fase 3B ejecutó LoRA-GRPO en BF16 durante 144 pasos y 6,01M de tokens de rollout: LoRA de rango 32 (`r=32, α=64`, 47,9M de parámetros entrenables), `β=0.03`, `G=8`, `B=4`, longitud de secuencia 8208, con pico de 14,1 / 16,3 GiB de VRAM en una RTX 5060 Ti.

## Capacidades

- Generación de texto y razonamiento en modo thinking (con etiquetas think) con parámetros recomendados `T=0.6`, `top_p=0.95`, `top_k=20`.
- Razonamiento matemático y de dominio científico: evaluado en GPQA-Diamond y AIME 2026.
- Contexto largo con retención medida en RULER (32K / 64K / 128K).
- Salida estructurada JSON/XML validada al 50/50 tras la etapa de destilación S2v2.
- Plantilla de chat vía `apply_chat_template` con roles converse de tipo `user`.
- Capacidad multilingüe limitada al inglés según la model card.
- No se mencionan tool calling, function calling, visión ni audio en la información disponible.

## Casos de uso

- Razonamiento matemático largo con presupuesto de tokens acotado: usar AIME o problemas de competición con límite de finalización explícito (`@48K`) para aprovechar el modo thinking sin exceder la ventana prevista. Es adecuado porque el modelo está entrenado y evaluado específicamente con topes de finalización.
- Razonamiento científico de preguntas tipo GPQA: para preguntas de opción múltiple de dominio físico, químico o biológico, aprovechando 16K de presupuesto en modo thinking.
- Procesamiento de documentos de hasta 128K tokens en una GPU de 16 GB: registrar una instancia RTX 5060 Ti con BF16 y `q4_0` en la KV cache (13,26 GiB pico validado) para tareas de resumen y QA sobre contexto largo, donde RULER marca 100% / 86,7% / 100%.
- Generación de salida estructurada JSON/XML: el checkpoint S2v2 reporta 50/50 de validez en ambos formatos, útil para extracción de campos y respuestas de API tipada en pipelines sin post-procesado complejo.
- Fine-tuning local con RL: la receta LoRA-GRPO de la fase 3B cabe en 16 GB de VRAM (pico 14,1 GiB en RTX 5060 Ti), lo que permite iterar recompensas de razonamiento o tareas de QA/matemáticas sobre el modelo propio.
- Inferencia por lotes en un único equipo de consumo: a B=8 el modelo BF16 rinde 163,6 tok/s con 12,39 GiB, adecuado para laboratorios que procesan colas de razonamiento sin acceso a A100/H100.
- Despliegue cuantizado para inferencia en producción de baja concurrencia: la variante FP8 ocupa 5,23 GiB de VRAM y se ejecuta con `transformers` + `torchao`, sin los 24,75 GiB de KV del modelo base.

## Benchmarks y rendimiento

| Modelo | Params | KV @ 512K (q4_0) | GPQA-Diamond | AIME 2026 | RULER (32K / 64K / 128K) |
|---|---:|---:|---:|---:|---:|
| Nanbeige4.3-3B (base) | 3B | 24,75 GiB (44G) | 89,40% | 95,08% | — |
| Spark X2.6-4B | 4B | — | 77,10% | 89,30% | — |
| MiniCPM5-2B | 2B | — | 70,20% | 86,50% | — |
| Qwen3-4B-Thinking-2507 | 4B | — | 65,80% | 81,30% (AIME25) | — |
| LFM3-1.7B | 1,7B | — | 63,37% | 68,33% | — |
| Tamaki-3B v1.0 (raw, capped) | 3B | 5,68 GiB (10G) | 57,07% (113/198 @16K) | 33,33% (10/30 @48K) | 100,0% / 86,7% / 100,0% (media 95,6%) |
| Tamaki-3B v1.0 (finished only) | 3B | 5,68 GiB (10G) | 69,53% (89/128; 35,4% trunc.) | 66,67% (10/15; 50,0% trunc.) | 100,0% / 86,7% / 100,0% (media 95,6%) |

Notas de la model card: RULER se evaluó a longitudes tokenizadas reales (32.768 / 65.536 / 131.072) con 5 ensayos por tarea (43/45 = 95,6%); el caso de 128K se ejecutó en BF16 completo sobre una RTX 5060 Ti de 16 GB con 15/15 = 100%. En un seguimiento parcial de AIME a 128K sobre 7 ítems truncados, un ítem (idx=5) se resolvió en 4.001 tokens (11/30 = 36,67%) y 0/6 trazas por encima de 48K recuperaron la respuesta correcta.

Velocidad de decodificación local (RTX 5060 Ti 16 GB, BF16, 512p+256g):

- `B=1`: 26,8 tok/s (8,37 GiB)
- `B=4`: 93,7 tok/s (10,08 GiB)
- `B=8`: 163,6 tok/s (12,39 GiB)

## Requisitos de hardware

- VRAM estimada: 5,23 GiB para el peso FP8 (más la KV cache según contexto); en BF16, 13,26 GiB de pico con B=1 y 128K de contexto; 8,37 GiB con 512p+256g a B=1.
- GPU recomendadas: RTX 5060 Ti 16 GB para despliegue y fine-tuning LoRA-GRPO validados; A100 usada en la fase de destilación online; el modelo base no requiere H100.
- Cabe en GPU de consumo: sí, en RTX 5060 Ti de 16 GB (confirmado por el autor), con margen para 128K en BF16 y para FP8 con 5,23 GiB.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y `torchao` obligatorio para la variante FP8; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 26,8 tok/s a B=1, 93,7 tok/s a B=4 y 163,6 tok/s a B=8 en BF16 sobre RTX 5060 Ti 16 GB; rendimiento de la variante FP8 no publicado.

## Comparativa con modelos similares

| Modelo | Params | Contexto | GPQA-Diamond | AIME 2026 | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Tamaki-3B v1.0 (FP8) | 3B | Hasta 512K (KV), evaluado 128K | 57,07% raw / 69,53% finished | 33,33% raw / 66,67% finished | Apache-2.0 | Hugging Face (shima-ai) |
| Nanbeige4.3-3B | 3B | 44 slots KV, 512K | 89,40% | 95,08% | no disponible en la información | Hugging Face (Nanbeige) |
| Qwen3-4B-Thinking-2507 | 4B | No especificado | 65,80% | 81,30% (AIME25) | no disponible en la información | Hugging Face (Qwen) |
| MiniCPM5-2B | 2B | No especificado | 70,20% | 86,50% | no disponible en la información | Referenciado en la model card |
| Spark X2.6-4B | 4B | No especificado | 77,10% | 89,30% | no disponible en la información | Referenciado en la model card |

La ventaja diferencial de Tamaki-3B FP8 está en la KV cache (5,68 GiB frente a 24,75 GiB del base a 512K) y en que el entrenamiento RL cabe en 16 GB; su desventaja es el descenso en GPQA-Diamond y AIME frente al base y a Qwen3-4B-Thinking-2507 cuando se aplican topes de finalización.

## Limitaciones y advertencias

- El propio autor indica que no reclama paridad con el Nanbeige4.3-3B stock de 44 capas de KV; el modelo se posiciona en la frontera de Pareto de 3B–4B con KV 4,4× menor, no como sustituto equivalente en calidad.
- El truncado de trazas es la brecha principal: 35,4% de truncamiento en GPQA @16K y 50,0% en AIME @48K, lo que hunde las puntuaciones "raw" (57,07% y 33,33%).
- Riesgo de alucinación en razonamiento largo: en el seguimiento de AIME a 128K, 0/6 trazas por encima de 48K recuperaron la respuesta correcta.
- Idiomas: solo inglés declarado en la model card; no hay evaluación multilingüe.
- La variante FP8 depende de `torchao` y de `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Nanbeige4.3-3B, que no aparece en la información proporcionada.
- El modelo tiene un historial mínimo de uso (12 descargas, 0 likes en el momento de la ficha) y fue publicado el 24 de diciembre de 2026, por lo que la validación comunitaria es escasa.
- Roadmap pendiente (v1.1): nuevo LoRA con reinicio de LR, recompensas verificables de agentes de código y tool-use en sandboxes tipo OpenCode, y sustitución de la mezcla de matemáticas/QA; estas capacidades no están presentes en v1.0.

## Enlaces

- Modelo FP8: https://huggingface.co/shima-ai/Tamaki-3B-FP8
- Variante BF16: https://huggingface.co/shima-ai/Tamaki-3B
- Variante INT4: https://huggingface.co/shima-ai/Tamaki-3B-INT4
- Variante NVFP4: https://huggingface.co/shima-ai/Tamaki-3B-NVFP4
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Modelo comparado Qwen3-4B-Thinking-2507: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
