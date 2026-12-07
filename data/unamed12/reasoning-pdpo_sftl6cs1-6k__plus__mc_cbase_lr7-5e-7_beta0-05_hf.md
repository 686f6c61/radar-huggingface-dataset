# unamed12/reasoning-pdpo_sftl6cs1.6k__plus__mc_cbase_lr7.5e-7_beta0.05_hf

## Resumen

El modelo `unamed12/reasoning-pdpo_sftl6cs1.6k__plus__mc_cbase_lr7.5e-7_beta0.05_hf` es un ajuste fino completo (full fine-tuning) del modelo base Qwen/Qwen3-8B, publicado por el usuario unamed12 en Hugging Face. Se trata de un experimento de investigación centrado en el razonamiento, entrenado mediante una combinación de SFT (supervised fine-tuning) y DPO (direct preference optimization) sobre un dataset de preferencias derivado de respuestas ganadoras y rechazadas. El nombre del repositorio codifica los hiperparámetros clave: learning rate de 7.5e-7, beta de 0.05 para DPO y un checkpoint intermedio de SFT con 1.6k ejemplos.

El modelo hereda la arquitectura transformer de Qwen3-8B, con aproximadamente 8.200 millones de parámetros (el dato de 308.224 en safetensors corresponde a tensores del adaptador o metadatos, no al total del modelo base). El repositorio ocupa 16.4 GB, coherente con pesos en precisión bf16/fp16 del modelo completo. La licencia es "other", lo que impide asumir términos comerciales estándar sin consultar la licencia del modelo base Qwen3-8B.

La relevancia de esta ficha es limitada: se trata de un checkpoint de investigación con cero descargas y cero likes en el momento de la consulta, sin model card completada (secciones "More information needed") y sin resultados de benchmarks publicados. Es útil como referencia para quienes replican pipelines de DPO sobre Qwen3-8B con Llama Factory, pero no constituye un artefacto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | ~8.200 millones (heredados de Qwen3-8B); el campo safetensors reporta 308.224, probablemente metadatos o tensores parciales |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B, tipicamente 32.768 tokens, pero no confirmado para este checkpoint) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponibles |
| Licencia | other |
| Formato de pesos | safetensors |
| Framework de entrenamiento | Llama Factory (tags: llama-factory, full, generated_from_trainer) |
| Modelo base | Qwen/Qwen3-8B |
| Checkpoint SFT previo | saves/qwen3-8b/full/reasoning-sft_cbhint_c1.2k+mc_bs16_lr6e-7 |
| Dataset de entrenamiento | dmmc_dapo_m5k_dpo_reward_winners_sftsl6_8b_base_total_le8192_rejected_base_1651 |
| Version de Transformers | 4.57.0 |
| Version de PyTorch | 2.8.0+cu128 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B: un transformer decoder-only denso con atención causal estándar (no se trata de un modelo MoE ni híbrido SSM). El ajuste se realizó en modalidad "full", es decir, actualizando todos los pesos del modelo y no mediante LoRA o adaptadores. El entrenamiento se ejecutó con Llama Factory sobre 2 GPUs, con batch efectivo de 16 (batch 1 × 8 pasos de acumulación × 2 dispositivos), optimizador AdamW fused (betas 0.9/0.999, epsilon 1e-8), scheduler coseno con warmup del 10% y una única época.

El pipeline combina dos fases: primero un SFT sobre un checkpoint intermedio (reasoning-sft_cbhint_c1.2k+mc_bs16_lr6e-7, con ~1.2k ejemplos más datos "mc"), y después una fase DPO con beta 0.05 sobre un dataset de pares ganador/rechazado (dmmc_dapo_m5k..., con 5k ejemplos DPO y 1.651 rechazados del modelo base). El nombre del repositorio sugiere que el SFT final usó ~1.6k ejemplos. No se especifica el número total de tokens de entrenamiento, la composición del dataset ni si hubo etapas adicionales de RLHF más allá del DPO. No se documentan innovaciones técnicas propias (decodificación especulativa, atención lineal, etc.); el interés es puramente metodológico en la receta de alineamiento.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3-8B.
- Razonamiento orientado a problemas (el nombre del modelo indica un ajuste específico en "reasoning"), presumiblemente con etiquetas think heredadas de Qwen3.
- Generación de código y matemáticas: capacidades del modelo base, no verificadas en este checkpoint.
- Soporte de tool calling / function calling: presumiblemente heredado de Qwen3, pero no documentado ni validado por el autor.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este checkpoint.
- Capacidades multilingües: no disponibles (el autor no declara idiomas).
- Capacidades especiales (visión, audio, thinking mode): solo el modo de razonamiento implícito de Qwen3; sin visión ni audio.

## Casos de uso

- Investigación en alineamiento con DPO: el checkpoint sirve como referencia para estudiar el efecto de beta=0.05 y learning rate 7.5e-7 sobre Qwen3-8B en tareas de razonamiento, comparando contra el modelo base y el checkpoint SFT previo.
- Replicación de pipelines con Llama Factory: útil para validar recetas de full fine-tuning con DPO en 2 GPUs, dado que la model card documenta hiperparámetros completos y versiones de framework.
- Evaluación de degradación por sobreajuste: con una sola época sobre 1.6k ejemplos SFT y 5k DPO, es un caso de estudio para medir cuánto se desvía el modelo del base en benchmarks estándar.
- Generación de respuestas razonadas en dominios acotados: si el dataset de entrenamiento está sesgado a un dominio concreto (no especificado), el modelo puede usarse para prototipar asistentes especializados en ese dominio.
- Base para posteriores ajustes: al ser un full fine-tune, puede servir como punto de partida para nuevas rondas de SFT/DPO o para destilación.
- Análisis de preferencias: el par ganador/rechazado del dataset permite estudiar qué estilo de respuesta aprendió a preferir el modelo (concisión, formato, etc.).

## Benchmarks y rendimiento

El model-index del autor declara una entrada sin resultados (`"results": []`). No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: ~16-17 GB de pesos, más overhead de activaciones y KV cache; en la práctica se recomienda 24 GB o más para contexto largo.
- VRAM en cuantización de 8 bits: ~9-10 GB; en 4 bits: ~5-6 GB (estimaciones para un modelo denso de 8B, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en bf16; RTX 4090 (24 GB) para inferencia en bf16 con contexto moderado; RTX 3090/4080 para cuantizaciones 8/4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en bf16 y en GPUs de 12-16 GB con cuantización (si se generan pesos GGUF, no publicados).
- Opciones de despliegue: transformers (nativo), text-generation-inference (tag endpoints_compatible), vLLM; llama.cpp/Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3-8B + SFT + DPO) | ~8.2B | no disponible | sin benchmarks publicados | other | Hugging Face, 0 descargas |
| Qwen/Qwen3-8B (base) | ~8.2B | 32.768 tokens (según model card oficial) | benchmarks oficiales publicados por Qwen | Apache 2.0 (según versión) | Hugging Face, ampliamente usado |
| Llama 3.1 8B Instruct | ~8B | 128.000 tokens | benchmarks oficiales publicados por Meta | Llama 3.1 Community License | Hugging Face |
| Mistral 7B Instruct | ~7.2B | 32.000 tokens | benchmarks oficiales publicados por Mistral | Apache 2.0 | Hugging Face |

La comparación relevante es contra el propio Qwen3-8B base: este checkpoint no documenta mejoras medibles y su licencia "other" es más restrictiva que la del base.

## Limitaciones y advertencias

- Sin model card sustantiva: las secciones de descripción, usos previstos y datos de entrenamiento están marcadas como "More information needed".
- Sin benchmarks: no hay evidencia publicada de mejora sobre Qwen3-8B; el ajuste podría degradar capacidades generales por sobreajuste a 1.6k ejemplos SFT.
- Licencia "other": no se garantiza uso comercial; debe verificarse la licencia de Qwen3-8B y los términos del autor antes de cualquier despliegue.
- Idiomas no declarados: no se puede asumir cobertura multilingüe más allá de la del modelo base.
- Riesgo de alucinación: inherente a modelos de 8B; el ajuste DPO puede reforzar estilos de respuesta sin mejorar la veracidad.
- Sesgos: el dataset de preferencias (dmmc_dapo...) no está descrito, por lo que se desconocen sesgos introducidos por los anotadores o el modelo generador de rechazos.
- Reproducibilidad limitada: el checkpoint SFT previo referenciado en la model card apunta a una ruta local (`saves/qwen3-8b/...`) que no parece publicada en Hugging Face.
- Cero adopción: 0 descargas y 0 likes indican que no ha sido validado por la comunidad.
- No apto para producción sin evaluación propia: sin benchmarks ni pruebas de robustez, su uso en sistemas reales requiere validación exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/unamed12/reasoning-pdpo_sftl6cs1.6k__plus__mc_cbase_lr7.5e-7_beta0.05_hf
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Llama Factory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- Checkpoint SFT previo (referenciado, no verificado como público): https://huggingface.co/saves/qwen3-8b/full/reasoning-sft_cbhint_c1.2k+mc_bs16_lr6e-7
