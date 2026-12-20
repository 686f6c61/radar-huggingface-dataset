# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r6

## Resumen

`gsm8k-su-s01c_language_medium-qwen35-2b-kto-r6` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimization) sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario sanggusti dentro de un estudio de investigación sobre ajuste de preferencias nativo en idiomas de bajos recursos. El objetivo concreto es mejorar el rendimiento en razonamiento aritmético en idioma sundanés (`su`), evaluado sobre una versión traducida del benchmark GSM8K.

El modelo se entrenó con un adaptador LoRA (r=16, alpha=32, todas las capas lineales) sobre un conjunto de 345 pares de preferencia derivados de `sanggusti/gsm8k-su-rft-pairs`, con 3 épocas, tasa de aprendizaje 5e-6 y longitud máxima de 3072 tokens. La evaluación reportada muestra una mejora de +8,72 puntos de precisión en sundanés (0,3313 frente a 0,2441 del base) y una mejora marginal de +0,83 puntos en inglés (0,7991 frente a 0,7908), sin degradación apreciable en el idioma de alta disponibilidad.

Es relevante porque documenta un caso reproducible de ajuste de preferencias con KTO para un idioma de bajos recursos usando un modelo de 2B parámetros, con resultados medidos y datos de evaluación públicos. Se trata de un artefacto de investigación, no de un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, arquitectura `qwen3_5_text`); adaptador LoRA sobre el modelo base |
| Parámetros totales | No disponible (el recuento no está verificado; no se infiere del tamaño del repo) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada; el entrenamiento usó `max_length` de 3072 |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Sundanés (`su`) como idioma objetivo; inglés evaluado como referencia de regresión |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B, un transformer de la familia Qwen3.5 con arquitectura de texto (`qwen3_5_text`). Sobre él se aplicó un adaptador LoRA con rango 16 y alpha 32, entrenando todas las capas lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, y las proyecciones `in_proj_*`/`out_proj` de las capas recurrentes del modelo base). El método de ajuste es KTO con `beta=0.1`, `loss_type=kto`, `train_on_inputs=True`, optimizador con scheduler coseno, warmup del 3 %, weight decay 0 y `max_grad_norm=1.0`.

El conjunto de entrenamiento es `sanggusti/gsm8k-su-rft-pairs` (revisión `3dd765e0`, 345 filas, cobertura 0.345), es decir, pares de preferencia generados a partir de respuestas de razonamiento en sundanés sobre problemas GSM8K. Se entrenó durante 3 épocas con batch efectivo de 4 (batch_size 4, gradient_accumulation_steps 2, per_device_batch_size 2), semilla 66. La evaluación se realizó con el scorer `numeric_match_locale`, decodificación greedy (temperatura 0.0) y hasta 2048 tokens de generación, con intervalos de confianza de Wilson al 95 %.

## Capacidades

- Generación de texto conversacional en sundanés e inglés, heredada del modelo base Qwen3.5-2B.
- Razonamiento aritmético de varios pasos orientado a problemas tipo GSM8K, con mejora medida en sundanés.
- Resolución de problemas matemáticos de nivel escolar (GSM8K) en el idioma objetivo.
- Conversación multi-turno (etiqueta `conversational` en los metadatos).
- Capacidad de regresión controlada en inglés: el ajuste no degrada el rendimiento en inglés (delta +0,83).
- No se documentan capacidades de tool calling, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Investigación en ajuste de preferencias para idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible para estudiar cómo KTO con LoRA afecta a un modelo de 2B en sundanés, con datos de evaluación públicos y semilla fija.
- Evaluación de técnicas de alineación: permite comparar KTO frente a DPO u otras variantes sobre el mismo conjunto de pares de preferencia, midiendo el delta en precisión por idioma.
- Tutoría matemática en sundanés: el modelo puede resolver problemas aritméticos escolares en sundanés con una precisión del 33 % en GSM8K-su, útil como base para experimentos de destilación o datos sintéticos.
- Generación de datos sintéticos de razonamiento en sundanés: las respuestas del modelo pueden filtrarse y usarse para ampliar conjuntos de entrenamiento en idiomas de bajos recursos.
- Estudio de transferencia entre idiomas: el par de métricas inglés/sundanés permite analizar cuánto conocimiento aritmético en inglés se transfiere al idioma objetivo tras el ajuste.
- Prototipado de asistentes conversacionales en sundanés sobre hardware modesto: al partir de un modelo de 2B, es viable ejecutarlo en GPU de consumo para demos de investigación.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura 0.0, máximo 2048 tokens, intervalos de Wilson al 95 %. Base de referencia: Qwen/Qwen3.5-2B evaluado sobre el mismo split.

| Eval | Condición | Precisión | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint KTO | 0,7991 [0,777; 0,820] | 1319 | 0,7908 | +0,83 |
| su | Checkpoint KTO nativo en sundanés | 0,3313 [0,306; 0,357] | 1319 | 0,2441 | +8,72 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repo es de 3,9 GB, pero el recuento de parámetros no está verificado y no se debe inferir de ese dato.
- GPU recomendadas: no disponible. Al tratarse de un ajuste sobre un modelo de 2B, cabría esperar viabilidad en GPU de consumo, pero no hay datos confirmados en la ficha.
- Cabe en GPU de consumo: no disponible (sin datos verificados).
- Opciones de despliegue: compatible con `transformers` (librería declarada) y con endpoints compatibles (`endpoints_compatible` en los tags). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K-su | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (KTO sobre Qwen3.5-2B) | No disponible (base 2B) | No disponible | 0,3313 (n=1319) | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B (según nombre del modelo) | No disponible | 0,2441 (n=1319) | No disponible en la ficha | Hugging Face |
| Otros checkpoints del estudio s01c_language_medium | No disponible | No disponible | No disponible | MIT (según serie) | Hugging Face |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como tal y remite a los informes del estudio para el alcance; no está validado para producción.
- Precisión baja en el idioma objetivo: 0,3313 en GSM8K-su, lejos de un uso fiable en aplicaciones reales de tutoría o cálculo.
- Riesgo de alucinación en razonamiento aritmético: al ser un modelo de 2B ajustado sobre solo 345 pares de preferencia, la fiabilidad de las cadenas de razonamiento es limitada.
- Cobertura de entrenamiento parcial: el conjunto de pares cubre el 0.345 del dataset fuente, lo que puede introducir sesgos hacia los subconjuntos incluidos.
- Idiomas: solo se documenta sundanés como idioma objetivo e inglés como referencia; no hay datos de otros idiomas.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe verificarse por separado antes de cualquier despliegue.
- Sin datos de cuantización ni de requisitos de hardware verificados; cualquier estimación de VRAM debe medirse empíricamente.
- Los intervalos de confianza son amplios (por ejemplo, [0,306; 0,357] en sundanés), lo que refleja la incertidumbre de la evaluación con n=1319.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluación en sundanés: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
