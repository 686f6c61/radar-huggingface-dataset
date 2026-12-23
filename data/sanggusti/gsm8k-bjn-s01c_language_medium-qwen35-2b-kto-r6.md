# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r6

## Resumen

`gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r6` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimisation) publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de preference tuning nativo para lenguas de bajos recursos, en concreto el banjar (`bjn`), una lengua de Indonesia. El entrenamiento se realizó con LoRA (rango 16, alpha 32) sobre todos los módulos lineales y un dataset de 422 pares de preferencia derivados de GSM8K en banjar (`sanggusti/gsm8k-bjn-rft-pairs`).

El objetivo declarado es mejorar el rendimiento en razonamiento aritmético en banjar sin degradar el rendimiento en inglés, algo relevante porque la mayoría de los modelos multilingües tienen una cobertura muy desigual en lenguas de bajos recursos. La evaluación reportada muestra una mejora de +7,73 puntos de precisión en banjar (0,4223 frente a 0,3450 del base) y una mejora marginal de +0,83 puntos en inglés (0,7991 frente a 0,7908), lo que sugiere que el ajuste no provoca un olvido catastrófico en inglés.

Se trata de un artefacto de investigación con 87 descargas y sin likes, orientado a reproducir experimentos de alineación en lenguas de bajos recursos más que a un uso en producción. La licencia es MIT y el repo ocupa 3,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, tipo `qwen3_5_text`), ajuste fino con LoRA sobre el base |
| Parametros totales | No disponible (el modelo base es Qwen/Qwen3.5-2B; el recuento de parámetros del adaptador no se detalla) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Banjar (`bjn`) como idioma de entrenamiento; inglés (`en`) evaluado para regresión |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El checkpoint se obtiene aplicando LoRA (rango `r=16`, `lora_alpha=32`, `lora_dropout=0.05`) sobre todos los módulos lineales del modelo base `Qwen/Qwen3.5-2B`, incluyendo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y los módulos `in_proj_*`/`out_proj` propios de la arquitectura. El ajuste se realiza con KTO (`loss_type=kto`, `beta=0.1`), un método de optimización por preferencias derivado de la teoría prospectiva de Kahneman y Tversky que no requiere pares emparejados de respuestas, sino etiquetas binarias de deseabilidad.

Los hiperparámetros reportados incluyen `learning_rate=5e-06`, `batch_size=4` con `gradient_accumulation_steps=2` (`per_device_batch_size=2`), 3 épocas, scheduler coseno con `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0` y `train_on_inputs=True`. El dataset de entrenamiento es `sanggusti/gsm8k-bjn-rft-pairs` (revisión `ef600368...`), con 422 filas y una cobertura declarada de 0,422. La semilla es 66 y la configuración de serie es `s01c_language_medium`.

## Capacidades

- Generación de texto conversacional en banjar (`bjn`) e inglés.
- Razonamiento aritmético y resolución de problemas tipo GSM8K, evaluado con el scorer `numeric_match_locale`.
- Ajuste por preferencias orientado a alinear respuestas en una lengua de bajos recursos.
- Capacidad multilingüe heredada del base Qwen3.5-2B (el alcance exacto de idiomas no está documentado en esta ficha).
- No se documenta soporte explícito de tool calling, function calling, agentes, visión ni audio en la información disponible.
- No se documenta un modo de razonamiento extendido ni etiquetas think en esta ficha.

## Casos de uso

- Investigación en alineación de lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 66, configuración `s01c_language_medium`) para estudiar cómo KTO afecta a una lengua con poca cobertura, usando el delta medido frente al base como métrica.
- Evaluación de regresión multilingüe: al reportar simultáneamente precisión en banjar y en inglés, el modelo permite medir si el ajuste en una lengua de bajos recursos degrada el rendimiento en inglés, un análisis habitual en estudios de olvido catastrófico.
- Generación de respuestas aritméticas en banjar para prototipos educativos: con una precisión del 42,23 % en GSM8K-banjar, puede usarse en demos de tutoría matemática en banjar asumiendo una tasa de error alta y validación humana.
- Punto de partida para ajustes posteriores: al ser un adaptador LoRA sobre Qwen3.5-2B, puede combinarse o continuarse con otros datasets de preferencia en la misma serie experimental.
- Benchmarking de métodos de preferencia: comparar KTO frente a DPO u otras variantes sobre el mismo base y dataset, usando los intervalos de Wilson reportados (95 %) como referencia estadística.
- Análisis de cobertura de datasets: el campo `Coverage: 0.422` y la nota de que `bjn` es un idioma provisional (`LID below the 0.90 bar`) permiten estudiar el impacto de la calidad de la identificación de idioma en el ajuste.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura de decodificación 0,0 y máximo de 2048 tokens. Intervalos de confianza de Wilson al 95 %.

| Eval | Condición | Precisión | n | Base | Delta | Dataset de evaluación |
|---|---|---|---|---|---|---|
| bjn | Checkpoint KTO nativo | 0,4223 [0,396, 0,449] | 1319 | 0,3450 | +7,73 | `sanggusti/gsm8k-bjn@87328ed9` |
| en | Regresión en inglés, checkpoint KTO | 0,7991 [0,777, 0,820] | 1319 | 0,7908 | +0,83 | `sanggusti/gsm8k-en@675872dd` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha. El modelo base es Qwen/Qwen3.5-2B; el tamaño del repo es de 3,9 GB, lo que da una cota superior aproximada del espacio en disco de los pesos en safetensors (no se debe inferir VRAM exacta a partir de este dato).
- GPU recomendadas: no disponible. Por el tamaño del base (2B), cabría esperar ejecución en GPU consumer de gama media-alta, pero no hay datos confirmados en la información proporcionada.
- Cabe en GPU consumer: no confirmado en la información disponible.
- Opciones de despliegue: compatible con `transformers` (etiqueta `endpoints_compatible`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia estructural, el propio base `Qwen/Qwen3.5-2B` actúa como línea base en las evaluaciones reportadas (0,3450 en banjar y 0,7908 en inglés), pero no se ofrecen comparativas con otros checkpoints de la serie ni con modelos de otros autores.

| Modelo | Parametros | Contexto | bjn (GSM8K) | en (GSM8K) | Licencia |
|---|---|---|---|---|---|
| Este checkpoint (KTO, LoRA r16) | Base 2B + adaptador | No disponible | 0,4223 | 0,7991 | MIT |
| Qwen/Qwen3.5-2B (base) | 2B (según nombre) | No disponible | 0,3450 | 0,7908 | No disponible en esta ficha |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El idioma de entrenamiento `bjn` está marcado como provisional (`pool_exclude`, LID por debajo del umbral de 0,90), lo que implica que parte de los datos pueden estar mal etiquetados o mezclados con otras lenguas.
- La precisión en banjar es del 42,23 %, insuficiente para uso en producción sin supervisión humana en tareas aritméticas.
- El dataset de entrenamiento tiene solo 422 filas y una cobertura de 0,422, lo que limita la generalización.
- Riesgo de alucinación: no se reportan evaluaciones de fidelidad ni de tasas de alucinación; el ajuste por preferencias sobre un dataset pequeño puede aumentar la confianza en respuestas incorrectas.
- El modelo es un artefacto de investigación con 87 descargas y 0 likes; no hay evidencia de validación externa ni de uso en producción.
- La licencia MIT permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que no se detalla en esta ficha y debe verificarse antes de cualquier uso comercial.
- No se documentan restricciones de contexto más allá de `max_length=3072` durante el entrenamiento; la ventana efectiva de inferencia no está confirmada.
- No se documenta el comportamiento en otros idiomas distintos de banjar e inglés.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft-pairs
- Dataset de evaluación (banjar): https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluación (inglés): https://huggingface.co/datasets/sanggusti/gsm8k-en
