# stien95/Qwen4-35B-A3B-Uncensored-NVFP4

## Resumen
Qwen4-35B-A3B-Uncensored-NVFP4 es un checkpoint cuantizado en precisión mixta del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez deriva del Qwen/Qwen4-35B-A3B del equipo Qwen. Lo publica el usuario stien95 y su aportación principal no es un nuevo entrenamiento, sino una receta de cuantización post-entrenamiento (PTQ) generada con NVIDIA Model Optimizer 0.48.0 para GPUs Blackwell. Combina NVFP4 W4A4 en los expertos enrutados del MoE y FP8-E4M3 en la tabla de embeddings PLE n-gram, manteniendo en BF16 la atención híbrida, los routers, el módulo de visión y las cabezas MTP de decodificación especulativa.

El modelo base es un MoE multimodal de tipo image-text-to-text con arquitectura qwen4_moe, 56.823 millones de parámetros totales según safetensors (etiquetado comercialmente como 35B-A3B, es decir, 35B totales con unos 3B activos por token en el modelo original). La variante "Uncensored" elimina los filtros de rechazo del modelo original, lo que cambia por completo el perfil de riesgo para uso en producción.

Su relevancia actual es práctica: reduce el checkpoint de ~106 GB en BF16 a 46,86 GB en 8 shards safetensors (un ~59% menos), de modo que el modelo completo cabe en una única RTX PRO 6000 Blackwell de 96 GB con margen para caché KV FP8 de más de 2,17 millones de tokens. Es, por tanto, una pieza pensada para despliegue de inferencia a gran contexto en hardware Blackwell, no para entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con atención híbrida: 30 capas Gated DeltaNet (linear_attn) + 10 capas QSA (self_attn con indexer); hiperconexiones; cabezas MTP/NextN para decodificación especulativa |
| Parametros totales | 56.823.261.843 (según safetensors); etiquetado comercial 35B-A3B |
| Parametros activos | No disponible con precisión en la información proporcionada (el nombre A3B sugiere ~3B activos en el modelo original) |
| Longitud de contexto | No disponible explícitamente; la model card menciona capacidad de caché KV FP8 para >2,17M tokens en 96 GB, no el contexto máximo entrenado |
| Tipos de cuantizacion | NVFP4 W4A4 (group_size=16, escalas de bloque FP8-E4M3, weight_scale_2 FP32 e input_scale estático) en expertos enrutados; FP8-E4M3 weight-only en embedding PLE n-gram; BF16 en atención, routers, shared experts, embed_tokens, lm_head, normas, visión y MTP |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada del upstream) |
| Formato de pesos | safetensors (8 shards, 43,70 GiB / 46,86 GB); 124.267 tensores |

## Arquitectura y entrenamiento
El modelo base emplea una arquitectura MoE con 40 capas, 256 expertos por capa y tres proyecciones por experto (gate, up, down), lo que da 30.720 capas lineales cuantizadas en esta variante. La atención es híbrida: 30 capas de Gated DeltaNet (atención lineal) y 10 capas de QSA con indexer, lo que reduce el coste de contexto largo frente a un transformer denso convencional. Incluye además hiperconexiones y un módulo de visión (model.visual) que habilita la modalidad image-text-to-text. Las 31 tensores MTP/NextN se conservan en BF16 para mantener la decodificación especulativa nativa.

No hay entrenamiento adicional en este checkpoint: es PTQ puro sobre OpenUncensored/Qwen4-35B-A3B-Uncensored. La calibración usó el algoritmo local_hessian con fp8_scale_sweep sobre 512 secuencias empaquetadas de 2.048 tokens (1.048.576 tokens en total), con un 50% de HuggingFaceH4/ultrachat_200k y un 50% de nvidia/Nemotron-Post-Training-Dataset-v1 (code, math, stem, tool_calling y chat), codificadas con el encoder nativo tiktoken de Qwen4 y mapeando las etiquetas think a reasoning_content. La cobertura de expertos alcanzó 10.237 de 10.240 slots (99,97%); los tres expertos sin activaciones usan el comportamiento nativo _QuantFusedExperts de ModelOpt con escalas compartidas por capa, sin escalas inventadas. La auditoría de exportación reporta 0 tensores NaN/Inf y 0 escalas no positivas. El SQNR de reconstrucción es de 21,26 dB en gate_up_proj y 21,24 dB en down_proj (expertos muestreados), y 31,57 dB en la tabla PLE FP8.

## Capacidades
- Generación de texto y razonamiento multimodal: pipeline image-text-to-text, con módulo de visión conservado en BF16.
- Razonamiento explícito mediante etiquetas think, mapeadas a reasoning_content en el calibrado.
- Generación de código y matemáticas, reforzada por la composición del set de calibración (code, math, stem).
- Tool calling / function calling: presente en el dataset de calibración (tool_calling) y en el modelo base.
- Decodificación especulativa nativa vía cabezas MTP/NextN en BF16, que acelera la generación.
- Contexto largo: la arquitectura híbrida (atención lineal Gated DeltaNet) y la caché KV FP8 permiten ventanas muy extensas en hardware Blackwell.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo "uncensored": ausencia de filtros de rechazo heredada del fine-tune upstream; esto es una característica del modelo, no una capacidad técnica adicional.

## Casos de uso
- Despliegue de inferencia a gran contexto en una sola GPU Blackwell: con 44,4 GiB de pesos en VRAM y más de 2,17M tokens de caché KV FP8, encaja en una RTX PRO 6000 de 96 GB para servir documentos largos o repositorios completos sin sharding.
- Servicio con tensor parallelism en 2 GPUs: con la tabla PLE descargada a RAM host, el modelo ocupa 25,15 GiB en total (13,22 GiB por GPU a TP=2), lo que permite desplegarlo en dos aceleradores de 24-48 GB.
- Procesamiento de código a escala: la calibración incluyó code y la pérdida de perplejidad en código es mínima (+0,08%), por lo que es adecuado para autocompletado, revisión y generación en pipelines de CI/CD con tool calling.
- Asistentes de razonamiento con trazas auditables: el soporte de etiquetas think permite separar el razonamiento de la respuesta final, útil en agentes multi-paso y sistemas que registran cadenas de pensamiento.
- Análisis de documentos con imagen y texto: el módulo de visión en BF16 permite extraer información de capturas, diagramas y PDFs escaneados junto con el texto asociado.
- Investigación sobre cuantización: al publicar la receta completa (calibración, SQNR, cobertura de expertos), sirve como referencia reproducible para estudiar el impacto de NVFP4 en MoE multimodales.
- Fine-tuning o evaluación de modelos sin censura: para equipos que investigan comportamientos de rechazo o alineación, la variante Uncensored evita los sesgos de rechazo del modelo original.

## Benchmarks y rendimiento
La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K), sino métricas de perplejidad y de error de cuantización. Se recogen a continuación.

| Split (mismo backend, QDQ) | Tokens | PPL BF16 | PPL NVFP4+FP8 | ΔPPL | ΔPPL (%) | ΔNLL (nats) |
|---|---:|---:|---:|---:|---:|---:|
| WikiText-2 (test, 10 ventanas) | 20.470 | 6,2983 | 6,3905 | +0,0922 | +1,46% | +0,0145 |
| Código held-out (code-00001, 10 ventanas) | 20.470 | 2,2550 | 2,2567 | +0,0017 | +0,08% | +0,0007 |
| Combinado | 40.940 | 3,7687 | 3,7976 | +0,0289 | +0,77% | +0,0076 |

| Métrica de reconstrucción | Valor |
|---|---|
| SQNR gate_up_proj (120 expertos muestreados) | 21,26 dB (rel_L2 8,66%) |
| SQNR down_proj (120 expertos muestreados) | 21,24 dB (rel_L2 8,69%) |
| SQNR tabla PLE FP8 | 31,57 dB (RMSE 0,00651, rel_L2 2,64%) |
| Cobertura de expertos en calibración | 10.237 / 10.240 (99,97%) |

La model card menciona además una evaluación de perplejidad completa sobre 501.515 tokens (WikiText-2 test completo, 145×2048, y 100 ventanas de código Nemotron) con kernels nativos Blackwell en vLLM 0.34.0 frente a referencia BF16 en Transformers 5.26.0, pero el texto proporcionado se corta antes de mostrar esos resultados.

## Requisitos de hardware
- VRAM con modelo completo en GPU: 44,4 GiB de pesos, holgadamente dentro de una RTX PRO 6000 Blackwell de 96 GB, con espacio para más de 2,17M tokens de caché KV FP8.
- VRAM con PLE descargado a RAM host: 25,15 GiB totales, 13,22 GiB por GPU a TP=2.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) para una sola tarjeta; para TP=2, dos aceleradores con al menos 16-24 GB cada uno. El uso de NVFP4 requiere kernels Blackwell; en GPUs anteriores (Hopper, Ampere) no hay soporte nativo de FP4 y el checkpoint no es directamente utilizable.
- Cabe en GPU de consumo: no en las de 24 GB con el modelo completo; sí potencialmente con la tabla PLE en RAM y TP=2 en dos tarjetas de 24 GB, aunque el requisito de arquitectura Blackwell limita mucho las opciones consumer.
- Despliegue: vLLM 0.34.0 y SGLang están citados como backends compatibles; la cuantización se generó con nvidia-modelopt 0.48.0 y transformers 5.26.0.
- Latencia y throughput: no disponibles en la información proporcionada; la decodificación especulativa MTP en BF16 debería mejorar el throughput, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-NVFP4 | 56,8B totales (etiqueta 35B-A3B) | No disponible | NVFP4 + FP8 + BF16 mixto | Apache 2.0 | Hugging Face, 754 descargas |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (BF16) | 56,8B totales | No disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | 35B-A3B | No disponible | BF16 | Apache 2.0 | Hugging Face |

Las tres variantes comparten arquitectura y licencia; la diferencia está en la cuantización y en la eliminación de filtros de rechazo. No se dispone de benchmarks de tareas para comparar rendimiento entre ellas más allá de las perplejidades de la sección anterior.

## Limitaciones y advertencias
- Modelo "uncensored": no aplica filtros de rechazo, por lo que puede generar contenido dañino, ilegal o sensible sin restricción. No es apto para aplicaciones de cara al público sin una capa de moderación externa.
- Riesgo de alucinación: inherente al modelo base y no mitigado por la cuantización; la pérdida de precisión en expertos (SQNR ~21 dB) puede agravar ligeramente errores en dominios poco representados en la calibración.
- Dependencia de hardware: NVFP4 requiere GPUs Blackwell; no hay soporte práctico en Hopper, Ampere ni consumer antiguas.
- Cobertura de calibración limitada: 1,05M tokens y tres expertos sin activaciones; dominios muy alejados del set (idiomas no ingleses, código de nicho) pueden degradarse más de lo que indican las perplejidades publicadas.
- Idiomas soportados no declarados: no hay garantía documentada de rendimiento multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal por el contenido generado sin filtros recae en el desplegador.
- La model card está parcialmente truncada en la información disponible; los resultados completos de la evaluación a 501.515 tokens no se pudieron verificar.
- Fecha de creación del repositorio (2026-12-04) y del modelo base Qwen4: verificar la vigencia y el soporte de la versión de transformers 5.26.0 antes de integrar en producción.

## Enlaces
- Hugging Face del checkpoint: https://huggingface.co/stien95/Qwen4-35B-A3B-Uncensored-NVFP4
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de calibración (chat): https://huggingface.co/HuggingFaceH4/ultrachat_200k
- Dataset de calibración (post-entrenamiento): https://huggingface.co/nvidia/Nemotron-Post-Training-Dataset-v1
- Licencia: https://huggingface.co/stien95/Qwen4-35B-A3B-Uncensored-NVFP4/blob/main/LICENSE
- NVIDIA Model Optimizer: no disponible enlace directo en la información proporcionada
- vLLM: no disponible enlace directo en la información proporcionada
- SGLang: no disponible enlace directo en la información proporcionada
