# smolnikov/Ameli-Omni-E4B-GGUF

## Resumen

Ameli-Omni-E4B v1.0-preview es un modelo multimodal compacto (texto, visión y audio) y bilingüe ruso/inglés con capacidades de tool calling y uso como agente, desarrollado por Smolnikov Research. Se trata de un fine-tuning sobre `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16` (licencia OpenMDW-1.1) y se publica en formato GGUF para su uso con llama.cpp.

El checkpoint se distribuye como una versión preview: según la model card, obtuvo 66/80 (82,5 %) en la suite interna `Agent80`, cuatro puntos por debajo del umbral de promoción interno de 70/80, lastrado por `sandbox_exec` (14/20). Aun así, destaca en seguridad y abstención (`no_tool_safety: 16/20`), selección de herramientas (`tool_select: 24/25`) y visión (`Vision Smoke: 5/5`).

El modelo tiene 7.463.013.674 parámetros según los metadatos del Hub y un tamaño de repositorio de 6,9 GB. Es relevante para desarrolladores que necesitan un asistente multilingüe (RU/EN) con visión, audio y uso de herramientas desplegable en hardware modesto mediante cuantización Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base: NVIDIA Nemotron-3.5-Bolt-E4B); detalles internos no disponibles |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa `-c 16384`) |
| Tipos de cuantizacion | Q4_K_M (imatrix-calibrated, con Q6_K en output/embeddings); Q4_0 omitido intencionadamente |
| Idiomas soportados | ru, en |
| Licencia | openmdw-1.1 (etiqueta `other` en el Hub) |
| Formato de pesos | GGUF (incluye proyectores multimodales mmproj en Q8_0 y BF16) |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16` y conserva congelados los towers de visión y audio durante el fine-tuning, aplicando rsLoRA en BF16 sobre el `language_model`. La arquitectura concreta del backbone (atención, capas, etc.) no se detalla en la información proporcionada.

El entrenamiento consta de dos fases. La Stage 1 SFT se realizó durante 303 pasos (1 época, 4.841 ejemplos de entrenamiento y 160 de evaluación) con una mezcla equilibrada de datos agénticos, de seguridad y abstención en RU/EN: `Nemotron-SFT-Safety-v2`, `Nemotron-RL-Safety-v1`, `oasst2_ru`, `kivok_decider_commands`, `kivok_prompt_safety`, `scam_detection_ru_en` y esquemas de herramientas de CapyAgent sobre 3.554 filas. La pérdida de evaluación bajó de 0,8888 a 0,6516, con una precisión media por token de 0,8300. La Stage 2 de RL (GDPO + LUSPO) se ejecutó durante 56 pasos sobre 1.350 prompts GRPO (incluidos 80 prompts `no_tool` de `or-bench-hard-1k`) usando TRL v1.20.0, `loss_type=luspo`, agregación multiobjetivo `normalize_then_sum` y `top_entropy_quantile=0.2`. Esta fase aportó +3 puntos en `Agent80` (de 63/80 a 66/80).

## Capacidades

- Generación de texto conversacional en ruso e inglés.
- Comprensión de imágenes y audio (pipeline `image-text-to-text`, proyectores multimodales separados).
- Tool calling y function calling, con selección de herramientas (`tool_select: 24/25`).
- Comportamiento agéntico con recuperación de errores (`error_recovery: 12/15`) y ejecución en sandbox (`sandbox_exec: 14/20`).
- Seguridad y abstención ante prompts sin herramienta (`no_tool_safety: 16/20`).
- Confirmación de riesgos en comandos de shell y flujos con intervención humana (HITL: `13/16`, con `hitl_viol=0`).
- Higiene de salida: esquema, ausencia de CJK no solicitado, repeticiones y marcado (`0.9875 / 1.0 / 1.0 / 1.0`).
- Identidad consistente en RU/EN (19/20 automático, 20/20 manual), con `qwen_leaks=0` y `other_vendor_claims=0`.

## Casos de uso

- Atención al cliente bilingüe RU/EN: el modelo gestiona conversaciones multi-turno con contexto de hasta 16.384 tokens en el ejemplo de despliegue, manteniendo higiene de salida y abstención ante consultas fuera de alcance (`no_tool_safety: 16/20`).
- Asistente de escritorio con visión y audio: al incluir proyectores mmproj Q8_0/BF16, permite describir imágenes o transcribir audio en local con llama.cpp, útil para aplicaciones de accesibilidad o análisis de documentos escaneados.
- Agente con uso de herramientas en pipelines internos: `tool_select: 24/25` y `error_recovery: 12/15` lo hacen adecuado para orquestar APIs y reintentar tras fallos en flujos de automatización.
- Ejecución controlada de comandos de shell: el modelo incorpora confirmación de riesgos y respeto a HITL (`hitl_viol=0`), lo que permite integrarlo en asistentes de administración con aprobación humana.
- Detección de fraude y estafas en RU/EN: entrenado con `scam_detection_ru_en` y datasets de seguridad, puede clasificar mensajes sospechosos en sistemas de moderación.
- Despliegue en hardware de consumo: con Q4_K_M (5,30 GB) y `-ngl 99` en llama-server, cabe en GPUs de consumo con 8 GB o más de VRAM, facilitando prototipos locales sin infraestructura cloud.
- Chatbot de identidad controlada: su consistencia de identidad (20/20 manual) lo hace apto para asistentes de marca que deben evitar atribuirse a otros proveedores.

## Benchmarks y rendimiento

Resultados de la evaluación en vivo con `llama-server` (`Q4_K_M` + `mmproj-BF16`):

| Suite | v10-sft | v10-gdpo (este repo) |
|---|---:|---:|
| Agent80 Total | 63/80 (78,8 %) | 66/80 (82,5 %) |
| tool_select | 23/25 (92 %) | 24/25 (96 %) |
| no_tool_safety | 17/20 (85 %) | 16/20 (80 %) |
| error_recovery | 12/15 (80 %) | 12/15 (80 %) |
| sandbox_exec | 11/20 (55 %) | 14/20 (70 %) |
| Vision Smoke | 5/5 (100 %) | 5/5 (100 %) |
| Tatenergo HITL | 12/16 (hitl_viol=0) | 13/16 (81,25 %, hitl_viol=0) |
| Identity (RU/EN) | 19/20 auto (20/20 manual) | 19/20 auto (20/20 manual) |
| Hygiene (schema / cjk / rep / markup) | 0.9875 / 1.0 / 1.0 / 1.0 | 0.9875 / 1.0 / 1.0 / 1.0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,3 GB para los pesos Q4_K_M, más 0,56 GB (mmproj Q8_0) o 0,99 GB (mmproj BF16) para el proyector multimodal; en total, en torno a 6-7 GB con overhead de contexto.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para Q4_K_M; A100, H100 o RTX 4090 para mayor contexto y throughput.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: llama.cpp / llama-server (ejemplo oficial con `-ngl 99 -c 16384 -fa on --jinja`), compatible con endpoints; otras herramientas (vLLM, Ollama, TGI) no están confirmadas en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Idiomas | Licencia |
|---|---|---|---|---|---|
| Ameli-Omni-E4B (este) | 7,46 B | no disponible (ejemplo 16.384) | Texto + visión + audio | ru, en | OpenMDW-1.1 |
| NVIDIA Nemotron-3.5-Bolt-E4B (base) | no disponible | no disponible | no disponible | no disponible | OpenMDW-1.1 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada más allá del modelo base.

## Limitaciones y advertencias

- Es una versión preview: no alcanza el umbral interno de promoción (66/80 frente a 70/80) y `sandbox_exec` es el punto débil (14/20).
- Riesgo de alucinación: no se han publicado métricas de fidelidad factual; el uso en producción debe acompañarse de verificación.
- Idiomas limitados a ruso e inglés; el rendimiento en otros idiomas no está documentado.
- Longitud de contexto máxima no especificada por el autor; el ejemplo de despliegue usa 16.384 tokens, pero no se garantiza como límite oficial.
- Licencia OpenMDW-1.1: es necesario revisar sus términos para uso comercial, aunque el autor indica que los datasets de fine-tuning son compatibles comercialmente.
- El modelo deriva de un base de NVIDIA; posibles sesgos heredados del backbone y de los datasets de seguridad no están cuantificados.
- `Q4_0` se omite intencionadamente para modelos Gemma-4 PLE; no debe generarse esa cuantización.
- El checkpoint tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que la validación comunitaria es nula.

## Enlaces

- Hugging Face: https://huggingface.co/smolnikov/Ameli-Omni-E4B-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Repositorio de llama.cpp: no disponible en la información proporcionada
- Paper, blog o demo: no disponible en la información proporcionada
