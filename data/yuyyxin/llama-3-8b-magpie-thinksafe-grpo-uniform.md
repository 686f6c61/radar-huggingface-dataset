# Yuyyxin/Llama-3-8B-Magpie-ThinkSafe-GRPO-Uniform

## Resumen

Yuyyxin/Llama-3-8B-Magpie-ThinkSafe-GRPO-Uniform es un ajuste fino derivado de Magpie-Align/Llama-3-8B-Magpie-Align-v0.1, un modelo de 8.030.261.248 parametros (8B) basado en la arquitectura Llama 3. El autor (Yuyyxin) ha aplicado entrenamiento mediante Group Relative Policy Optimization (GRPO) sobre prompts de seguridad de ThinkSafe, usando Qwen3Guard-Gen-8B como modelo de recompensa. Se trata de un experimento de alineamiento orientado a la seguridad conductual del modelo.

La rama principal (`step-2032`) contiene los pesos fusionados en BF16 tras 2032 actualizaciones de GRPO con adaptadores LoRA de rango 128 y alpha 256. El objetivo es evaluar si el refuerzo con recompensa basada en seguridad produce mejoras medibles en la gestión de peticiones potencialmente nocivas sin degradar la utilidad conversacional. El modelo no se distingue por tamaño o contexto (heredados de Llama 3, 8K tokens), sino por el procedimiento de entrenamiento y sus ramas reproducibles.

Es relevante para investigadores en RSF (reinforcement learning from safety feedback) que necesitan checkpoints intermedios comparables y reproducibles: el repositorio expone ramas `step-0`, `step-100`, `step-1000` y `step-2032`, permitiendo seguir la evolución del alineamiento a lo largo del entrenamiento. Con solo 82 descargas y 0 likes, su uso principal es experimental, no de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3) |
| Parametros totales | 8.030.261.248 (~8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion (heredada de Llama 3, 8.192 tokens segun la especificacion de la arquitectura base) |
| Tipos de cuantizacion | no disponible en el repo principal; pesos en BF16 |
| Idiomas soportados | no disponibles (heredados del modelo base Llama 3 / Magpie-Align, sin declarar) |
| Licencia | llama3 (Meta Llama 3 Community License) |
| Formato de pesos | safetensors (BF16 fusionado en ramas step-100, step-1000, step-2032; PEFT adapters en ramas intermedias) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3 8B: transformer decoder-only con normalizacion RMSNorm, atención con RoPE y activación SwiGLU, 32 capas y 8 cabeceras de atención (arquitectura estándar de la familia). Sobre esta base se construyó primero Magpie-Align/Llama-3-8B-Magpie-Align-v0.1, checkpoint de partida (`revision f5f3f015...`), y sobre el mismo se aplicó GRPO con LoRA (rango 128, alpha 256). Cada actualización emplea 16 prompts con 8 respuestas por prompt; el microbatch de entrenamiento es 8. A partir de la actualización 1201, el batching de generación agrupa dos grupos mientras puntúa cada grupo por separado.

El sistema de recompensa combina los prompts de seguridad de ThinkSafe con Qwen3Guard-Gen-8B como modelo evaluador. La plantilla de diálogo de entrenamiento usa el token de fin de turno (id 128009). El repositorio no incluye estados del optimizador, prompts de entrenamiento ni respuestas generadas. No se reportan datos sobre el corpus de entrenamiento (número de tokens, composición) ni sobre técnicas adicionales como RLHF o DPO más allá del propio GRPO.

## Capacidades

- Generacion de texto conversacional multirronda, heredada de Llama 3 8B y del ajuste Magpie-Align.
- Razonamiento de un solo paso; no se documenta modo de razonamiento extendido ni etiquetas think en la model card.
- Generacion de codigo y matematicas basicas, segun las capacidades estandar de Llama 3 8B.
- Soporte de tool calling / function calling: no documentado en la model card.
- Soporte de agentes y multi-step reasoning: no documentado.
- Capacidades multilingues: no declaradas explicitamente; el modelo base Llama 3 soporta ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes segun la documentacion de Meta.
- Capacidad especial: alineamiento orientado a seguridad mediante GRPO con recompensa de Qwen3Guard-Gen-8B; ramas reproducibles por paso de entrenamiento.

## Casos de uso

- Investigacion en seguridad de LLM: evaluar el efecto de GRPO con recompensa de Qwen3Guard-Gen-8B comparando las ramas step-0, step-100, step-1000 y step-2032 en benchmarks de seguridad (p. ej. jailbreak, toxicidad) y de utilidad (MMLU, MT-Bench).
- Estudio de trade-off seguridad/utilidad: medir con prompts adversarios si el entrenamiento con recompensa de seguridad reduce la utilidad conversacional en el modelo fusionado.
- Reproducibilidad de experimentos RL: usar las ramas PEFT intermedias (step-N) para analizar la evolucion del ajuste LoRA sin reentrenar.
- Generacion de datos sinteticos anotados: emplear el modelo como generador para construir datasets de conversaciones con anotaciones de seguridad.
- Prototipado de asistentes conversacionales en entornos controlados, con un 8B en BF16 (16-17 GB de VRAM) apto para GPU consumer de 24 GB como la RTX 4090.
- Experimentos de fusion de adaptadores: usar los pesos BF16 fusionados como punto de partida para nuevos ajustes LoRA o alineamientos con otras recompensas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: ~16.1 GB para pesos mas activaciones; ~17-18 GB en inferencia con secuencia corta.
- Cuantizacion en int8 (bitsandbytes): ~9-10 GB; en int4: ~5-6 GB. No hay GGUF oficiales en el repo, pero pueden generarse con llama.cpp a partir de los safetensors.
- GPU recomendadas: A100 40/80 GB, H100, L40S 48 GB para BF16; L40S o RTX 4090 24 GB con cuantizacion o BF16 con `device_map="auto"` y flash attention.
- Compatible con GPU consumer de 24 GB (RTX 3090, 4090) en cuantizacion o BF16 con offload parcial.
- Opciones de despliegue: transformers + TGI (etiqueta text-generation-inference), vLLM, llama.cpp, Ollama (mediante conversión GGUF), endpoints compatibles por tags.
- Latencia y throughput estimados: no disponible (no se reportan mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yuyyxin/Llama-3-8B-Magpie-ThinkSafe-GRPO-Uniform | 8.03B | 8.192 (heredado) | GRPO + LoRA (r128/a256) con Qwen3Guard-Gen-8B | llama3 | HF (82 descargas) |
| Magpie-Align/Llama-3-8B-Magpie-Align-v0.1 | 8.03B | 8.192 | Magpie alignment sobre Llama 3 | llama3 | HF (publico) |
| Meta-Llama-3-8B-Instruct | 8.03B | 8.192 | SFT + RLHF (DPO) | llama3 | HF (publico) |
| Qwen3Guard-Gen-8B (modelo recompensa) | 8B | no disponible | guardrails generativos | no disponible | HF |

## Limitaciones y advertencias

- Los autores advierten explicitamente de que las recompensas de entrenamiento no garantizan seguridad en entradas no vistas; es obligatorio evaluar el checkpoint para el uso previsto.
- El autor no documenta sesgos conocidos ni evaluaciones demograficas; se heredan los del modelo base Magpie-Align y Llama 3.
- Riesgo de alucinacion: propio de un modelo de 8B sin RLHF de preferencias humanas documentado; el GRPO con recompensa de guardrails puede incrementar rechazos en consultas benignas.
- Longitud de contexto limitada (8.192 tokens en la arquitectura base, no declarada en la model card).
- Licencia llama3 (Meta Llama 3 Community License): restringe el uso a >700 millones de usuarios activos mensuales sin licencia separada, requiere mantener las menciones de "Built with Meta Llama 3" y cumplir la política aceptable de uso.
- Repositorio de 88.4 GB por la multitud de ramas PEFT; no incluye estados de optimizador, prompts ni respuestas generadas, lo que impide reproducir exactamente el entrenamiento.
- Modelo experimental con 0 likes y 82 descargas: sin validacion comunitaria, no apto como base de produccion sin evaluacion propia.
- No se proporcionan idiomas declarados; el multilingue es heredado de la arquitectura y no verificado tras el ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/Yuyyxin/Llama-3-8B-Magpie-ThinkSafe-GRPO-Uniform
- Ramas del repositorio: https://huggingface.co/Yuyyxin/Llama-3-8B-Magpie-ThinkSafe-GRPO-Uniform/refs
- Modelo base: https://huggingface.co/Magpie-Align/Llama-3-8B-Magpie-Align-v0.1 (revision `f5f3f0151b3841898b82ebd2138b5bf2f86e8ac3`)
- Politica de uso de Meta Llama 3: `USE_POLICY.md` dentro del repositorio
- Licencia: `LICENSE` dentro del repositorio (Meta Llama 3 Community License)
