# wrlengo/looplm-depth-rotation

## Resumen

Looplm-depth-rotation es un repositorio de artefactos de investigación publicado por el usuario wrlengo en Hugging Face. No contiene un modelo completo, sino dos adaptadores LoRA de 50 pasos de entrenamiento sobre el modelo base Ouro-2.6B-Thinking, diseñados como control experimental para el artículo *Depth as a Unified Knob: Hidden-State Rotation Co-Governs Reasoning and Safety in Loop LMs*. El objetivo es aislar el efecto de la asignación de crédito en modelos con bucles recurrentes (Loop LMs), comparando dos objetivos de entrenamiento distintos (GRPO frente a RLTT) con idéntico presupuesto, datos y modelo base.

El modelo base subyacente, Ouro-2.6B-Thinking, es un transformer con 4 bucles recurrentes y estado oculto de 2048 dimensiones, lo que lo sitúa en la familia de modelos con profundidad de cómputo adaptativa. Los adaptadores permiten reconstruir los pesos fusionados (`merged-50`) empleados en el artículo para las tareas de probing y generación, evitando una descarga separada de 5 GB. El repositorio ocupa 0,5 GB e incluye configuración LoRA, tokenizador y pesos en formato safetensors.

La relevancia es estrictamente investigadora: se trata de un test controlado para refutar la hipótesis de que los efectos geométricos de rotación del estado oculto sobre razonamiento y seguridad son un artefacto de la receta de entrenamiento. No es un modelo para producción ni está alineado para seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 4 bucles recurrentes (Loop LM) sobre Ouro-2.6B-Thinking; adaptadores LoRA |
| Parametros totales | 2,6 mil millones (modelo base); adaptadores LoRA de rango 32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptadores LoRA); GGUF no disponible |

## Arquitectura y entrenamiento

El modelo base Ouro-2.6B-Thinking emplea una arquitectura de transformer con 4 bucles recurrentes y un estado oculto de 2048 dimensiones, con una compuerta de salida temprana (`early_exit_gate`) que permite leer el resultado en distintos pasos de profundidad (`exit_at_step = 1..4`). Sobre esta base se entrenan dos adaptadores LoRA con rango 32, alpha 64 y dropout 0, aplicados a las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y `early_exit_gate`.

Ambos brazos comparten modelo base, datos y un presupuesto idéntico de 50 pasos de optimizador. La diferencia está en el objetivo: `cfg_A` usa GRPO con lectura a profundidad 4, mientras que `cfg_C` usa RLTT (Reinforcement Learning with Token-level Targets, según la nomenclatura del artículo) con supervisión profunda uniforme. El resultado reportado es que ambos brazos producen perfiles de profundidad casi idénticos, lo que respalda que el efecto geométrico de rotación no depende de la receta de asignación de crédito. Los adaptadores se pueden fusionar de forma determinista con `merge_and_unload()` para reproducir los pesos `merged-50`.

## Capacidades

- Generación de texto y razonamiento multi-paso sobre el modelo base Ouro-2.6B-Thinking.
- Razonamiento con profundidad adaptativa mediante la compuerta de salida temprana (`exit_at_step` de 1 a 4).
- Reproducción de experimentos de asignación de crédito (GRPO frente a RLTT) en modelos con bucles recurrentes.
- Reconstrucción determinista de pesos fusionados para probing y generación.
- Auditoría de configuración de entrenamiento mediante `adapter_config.json`.
- Soporte de tool calling: no disponible.
- Capacidades multimodales (visión, audio): no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Reproducción del control de perfil de profundidad: cargar cualquiera de los dos adaptadores sobre Ouro-2.6B-Thinking y evaluar `exit_at_step = 1..4` para verificar que ambos brazos producen perfiles casi idénticos, tal como reporta el artículo.
- Reconstrucción de pesos fusionados: ejecutar `merge_and_unload()` sobre el adaptador para obtener los pesos `merged-50` usados en probing y generación, evitando descargar 5 GB adicionales.
- Auditoría de recetas de entrenamiento: inspeccionar `adapter_config.json` y `README.trainer.md` para verificar la configuración LoRA exacta y la ruta del modelo base original.
- Investigación en asignación de crédito: usar los dos brazos como base para experimentos que comparen GRPO y RLTT con presupuestos de 50 pasos y datos idénticos.
- Estudio de seguridad en Loop LMs: emplear los adaptadores para analizar cómo la rotación del estado oculto afecta tanto al razonamiento como a la seguridad en modelos con profundidad recurrente.
- Validación de metodología: servir como referencia para otros grupos que quieran replicar el protocolo de control experimental con modelos de bucles recurrentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 2,6 mil millones de parámetros; en precisión completa (fp16) requiere aproximadamente 5,2 GB solo para pesos, más overhead de activaciones y KV cache. Los adaptadores LoRA añaden una huella mínima (0,5 GB de repo).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, una GPU con 8-16 GB de VRAM sería suficiente para fp16, y 4-6 GB en cuantización de 4 bits.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares, aunque no se confirma en la información disponible.
- Opciones de despliegue: la model card solo documenta el uso con `transformers` y `peft` (carga del adaptador y `merge_and_unload()`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (Loop LMs con adaptadores de control experimental) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No es un modelo de producción: la propia model card lo describe como artefacto de investigación para aislar la asignación de crédito, no como modelo alineado para seguridad.
- Licencia no especificada: la ausencia de licencia impide determinar si el uso comercial está permitido; debe consultarse con el autor antes de cualquier uso fuera de investigación.
- Idiomas no declarados: no hay información sobre cobertura lingüística, por lo que no se puede garantizar calidad en castellano ni en otros idiomas.
- Contexto no documentado: se desconoce la longitud máxima de contexto del modelo base.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo base de 2,6 B sin alineación declarada, cabe esperar tasas de alucinación no despreciables.
- Sesgos: no documentados.
- Dependencia del modelo base: los adaptadores solo funcionan sobre Ouro-2.6B-Thinking con `trust_remote_code=True`, lo que implica ejecutar código remoto del autor del modelo base.
- Sin benchmarks publicados: no hay métricas de MMLU, HumanEval, GSM8K ni similares que permitan evaluar su calidad objetiva.
- Fecha de creación futura (2026-12-07): conviene verificar la integridad y procedencia del repositorio antes de usarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wrlengo/looplm-depth-rotation
- Código, datos y PDF del artículo: https://github.com/wrlengo/looplm-rotation
- Archivos de checkpoints completos con estados de optimizador: https://github.com/wrlengo/looplm-rotation/releases/tag/v0.1-checkpoints
