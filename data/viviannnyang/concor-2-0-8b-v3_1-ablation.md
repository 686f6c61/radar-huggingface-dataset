# Viviannnyang/ConCor-2-0.8B-v3_1-ablation

## Resumen

ConCor-2-0.8B-v3_1-ablation es un repositorio de checkpoints de ablación publicados por el usuario Viviannnyang sobre el modelo base Qwen/Qwen3.5-0.8B. No es un modelo entrenado desde cero ni un ajuste final destinado a uso directo: se trata de un conjunto de tres variantes experimentales derivadas del checkpoint `step40000` del proyecto ConCor-2-0.8B (originalmente en `UWGZQ/ConCor-2-0.8B-ckpts`), diseñadas para estudiar si las neuronas del backbone que más cambiaron durante el entrenamiento concentran la capacidad de "grounding" del modelo.

El experimento compara tres condiciones sobre las mismas matrices de pesos: ablación de un 5 % de filas seleccionadas por consenso entre tres ejecuciones de entrenamiento (v3_1, v5 y v6), ablación de un 5 % de filas aleatorias como control emparejado por deciles de norma inicial, y conservación exclusiva de ese 5 % seleccionado mientras el resto de matrices vuelve a los valores de Qwen3.5-0.8B. Cada variante mantiene exactamente los 542 tensores, dtypes y formas del checkpoint original, de modo que puede evaluarse sustituyendo únicamente la ruta del checkpoint.

Su relevancia es metodológica: permite aislar qué subconjunto de parámetros concentra una habilidad concreta (grounding) en un modelo de 0,8B con torre de visión, merger y cabezas específicas de grounding, presencia y acción. El repositorio ocupa 5,3 GB e incluye scripts de construcción y verificación, listas de filas seleccionadas y resúmenes JSON con comprobaciones de integridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.5-0.8B (capas de atención lineal, atención completa, MLP, torre de visión y merger; cabezas de grounding, presencia y acción) |
| Parametros totales | 0,8B (según el nombre del modelo base Qwen3.5-0.8B; no se detalla el desglose exacto) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los checkpoints se distribuyen en `model.pt` con dtypes originales, presumiblemente bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model.pt` con 542 tensores; `train/rank0.pt` copiado sin cambios) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5-0.8B, un transformer multimodal con capas de atención lineal y atención completa, bloques MLP, una torre de visión con merger y cabezas adicionales de grounding, presencia y acción. El checkpoint de partida es `step40000` de la ejecución `co_full_v3_1_packed_balign_actbalign_meanpool_textw2_acttextw2_scratch_45k`, entrenada durante 45k pasos; no se proporcionan detalles sobre el número de tokens, la composición del dataset ni si hubo RLHF o DPO.

La innovación técnica del repositorio es el propio protocolo de ablación. Se define una "fila" como una neurona de salida de una matriz de pesos 2-D del backbone (layout PyTorch `(out, in)`), junto con su entrada de sesgo correspondiente cuando existe. Se consideran elegibles las matrices 2-D de las capas del modelo de lenguaje (atención lineal, atención completa, MLP) y de la torre de visión y el merger, con al menos 40 filas; quedan excluidos `embed_tokens`, todos los parámetros 1-D (normas, `A_log`, `dt_bias`, sesgos fuera de filas seleccionadas), los kernels de convolución y todas las cabezas de grounding, presencia y acción. La selección se realiza por matriz: para cada ejecución se calcula el residuo de `log ‖ΔW_row‖` regresado sobre `log ‖W0_row‖` y sobre la proporción de elementos con `|w0| < 2⁻⁹` (pesos que bf16 aún puede mover a ese learning rate); la puntuación es el rango medio del residuo entre las tres ejecuciones y se conserva el 5 % superior de filas. Las tres variantes son: `v3_1_ablate_top_5pct` (filas seleccionadas reseteadas a los valores de Qwen3.5-0.8B), `v3_1_ablate_random_5pct` (control con el mismo número de filas por matriz, muestreadas al azar y emparejadas por deciles de norma inicial) y `v3_1_keep_top_only_5pct` (todas las matrices elegibles vueltas a Qwen3.5-0.8B salvo el 5 % seleccionado, que conserva los valores de v3_1). El repositorio incluye `selected_rows_5pct.pt`, `ablation_summary_5pct.json`, `scripts/make_ablation_ckpts.py` y `scripts/verify_ablation.py`, con comprobaciones de claves, dtypes, formas, tensores atados y valores en las 201 matrices afectadas.

## Capacidades

- El modelo base Qwen3.5-0.8B es multimodal (torre de visión y merger), por lo que las variantes heredan entrada de texto e imagen.
- Cabezas específicas de grounding, presencia y acción, orientadas a tareas de localización y decisión sobre entradas visuales.
- Capacidad de generación de texto y razonamiento propia del backbone Qwen3.5-0.8B (no se detallan habilidades concretas en la información disponible).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.
- Las variantes están pensadas para evaluación comparativa de grounding, no para uso en producción.

## Casos de uso

- Estudio de interpretabilidad de grounding: cargar `v3_1_ablate_top_5pct` y `v3_1_ablate_random_5pct` con el mismo código de evaluación (cambiando solo `CKPT=`) y comparar métricas de grounding; si la ablación dirigida degrada claramente más que la aleatoria, las neuronas de consenso concentran la actualización de grounding.
- Validación de hipótesis de concentración de habilidad: usar `v3_1_keep_top_only_5pct` para comprobar si conservar solo el 5 % de filas seleccionadas retiene una fracción grande del rendimiento, lo que respalda la hipótesis de concentración.
- Auditoría de reproducibilidad de experimentos: los ficheros `selected_rows_5pct.pt`, `ablation_summary_5pct.json` y los SHA-256 de `model.pt` permiten verificar que las variantes son idénticas al checkpoint original fuera de las filas seleccionadas.
- Investigación de métodos de poda o edición selectiva: el protocolo de selección por residuo de `log ‖ΔW_row‖` sobre `log ‖W0_row‖` y proporción de pesos sub-umbral bf16 sirve como referencia para diseñar criterios de selección de neuronas en modelos pequeños.
- Desarrollo de pipelines de evaluación multimodal: las tres variantes comparten layout y formato con el checkpoint original, por lo que pueden integrarse en el mismo arnés de evaluación sin cambios de código.
- Análisis de la interacción entre torre de visión, merger y capas del LM: al incluir matrices de visión y merger entre las elegibles (con al menos 40 filas), el repositorio permite estudiar qué parte de la actualización de grounding ocurre en la parte visual frente a la textual.
- Referencia para entrenamientos posteriores: los resultados de la ablación pueden informar qué filas congelar o inicializar desde el modelo base en futuras ejecuciones de ConCor-2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del modelo base (0,8B) y el tamaño del repositorio (5,3 GB para tres checkpoints más metadatos), cada checkpoint individual en bf16 ocuparía aproximadamente 1,6 GB de pesos, más overhead de activaciones y de la torre de visión.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; por el tamaño de 0,8B es plausible en GPUs de consumo con suficiente VRAM, pero no se aporta dato verificado.
- Opciones de despliegue: los checkpoints se distribuyen en PyTorch (`model.pt`) y no se mencionan exportaciones a GGUF, safetensors ni integraciones con vLLM, llama.cpp, Ollama o TGI. El código de evaluación del proyecto original es el mecanismo de carga previsto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConCor-2-0.8B-v3_1-ablation (este) | 0,8B | no disponible | Checkpoints de ablación de neuronas sobre Qwen3.5-0.8B | no disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-0.8B | 0,8B | no disponible | Modelo base multimodal | no disponible | Hugging Face |
| UWGZQ/ConCor-2-0.8B-ckpts | 0,8B | no disponible | Checkpoints originales de ConCor-2 sin ablación | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de licencias para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un modelo para uso en producción: son checkpoints de ablación con filas deliberadamente reseteadas a los valores del modelo base, lo que degrada o altera el comportamiento respecto al checkpoint v3_1 original.
- Licencia no disponible: no se especifica si el uso comercial está permitido; debe consultarse con el autor antes de cualquier uso más allá de la investigación.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingüe más allá de la del modelo base.
- Longitud de contexto no disponible: no se puede planificar el despliegue en tareas de contexto largo sin verificar la configuración del modelo base.
- Riesgo de alucinación: no evaluado en la información proporcionada; el modelo base es de 0,8B, tamaño en el que los errores factuales son frecuentes.
- Sesgos conocidos: no documentados en la información disponible.
- Dependencia del código de evaluación original: los checkpoints usan `model.pt` con 542 tensores y un layout específico; no hay garantía de compatibilidad con frameworks estándar de inferencia sin adaptación.
- Los datos de ablación (listas de filas, resúmenes JSON) son parte esencial para interpretar los resultados; sin ellos, las variantes no son comparables entre sí.
- El repositorio no incluye métricas de evaluación: cualquier conclusión sobre la concentración de grounding requiere ejecutar el arnés de evaluación del proyecto original.

## Enlaces

- Hugging Face: https://huggingface.co/Viviannnyang/ConCor-2-0.8B-v3_1-ablation
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Checkpoints originales de ConCor-2: https://huggingface.co/UWGZQ/ConCor-2-0.8B-ckpts
- Paper, blog, repositorio de código o demo: no disponible en la información proporcionada.
