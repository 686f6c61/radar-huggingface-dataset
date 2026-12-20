# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r8

## Resumen

`sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r8` es un checkpoint experimental de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimization) con adaptadores LoRA sobre el modelo base `Qwen/Qwen3.5-2B`. Lo publica el usuario `sanggusti` como parte de un estudio de "native preference tuning" orientado a lenguas de bajos recursos, en concreto el sundanés (`su`), una lengua hablada principalmente en Java Occidental (Indonesia).

El modelo no es un modelo de propósito general, sino un artefacto de investigación: se entrena sobre 345 pares de preferencia derivados del conjunto `sanggusti/gsm8k-su-rft-pairs` para mejorar el razonamiento aritmético en sundanés sin degradar el rendimiento en inglés. La evaluación reportada muestra una mejora de +8,49 puntos de precisión en sundanés (de 0,2441 a 0,3290) y de +2,35 puntos en inglés (de 0,7908 a 0,8143) respecto al modelo base, lo que sugiere que el ajuste transfiere parcialmente entre idiomas.

Su relevancia radica en dos aspectos: por un lado, documenta una receta reproducible de KTO con LoRA sobre un modelo pequeño (2B) para una lengua de bajos recursos; por otro, proporciona un punto de referencia cuantitativo sobre cuánto puede mejorar un modelo de 2B en matemáticas elementales en un idioma minoritario con apenas unos cientos de ejemplos de preferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, texto) con adaptadores LoRA; el model card menciona módulos de proyección tipo `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`, `out_proj`, compatibles con atención con estado recurrente o lineal |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; el tamaño del repo es de 3,9 GB) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada; el entrenamiento usó `max_length` de 3072 tokens |
| Tipos de cuantizacion | No disponible (no se publican versiones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Sundanés (`su`) declarado en el model card; evaluación también en inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo se construye como un ajuste fino con LoRA (r=16, alpha=32, dropout=0,05) sobre todos los módulos lineales de `Qwen/Qwen3.5-2B`. El método de optimización es KTO (`loss_type: kto`) con `beta=0.1`, una variante de ajuste por preferencias que no requiere pares emparejados de respuesta elegida/rechazada, sino señales de utilidad positivas y negativas independientes. El entrenamiento se realizó durante 3 épocas con tasa de aprendizaje 5e-6, scheduler coseno con `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0`, batch efectivo de 8 (batch_size 4 con `gradient_accumulation_steps` 2) y `train_on_inputs=True`.

Los datos provienen de `sanggusti/gsm8k-su-rft-pairs` (revisión `3dd765e0`), con 345 filas y una cobertura de 0,345. La evaluación se realiza con el scorer `numeric_match_locale`, decodificación greedy (`temperature=0.0`) y un máximo de 2048 tokens generados, con intervalos de confianza de Wilson al 95 % sobre 1319 ejemplos por condición. La configuración de la serie es `s01c_language_medium` y la semilla es 88.

## Capacidades

- Generación de texto conversacional en sundanés e inglés, heredada del modelo base Qwen3.5-2B.
- Razonamiento aritmético elemental orientado a problemas tipo GSM8K, con mejora medida en sundanés (+8,49 puntos) e inglés (+2,35 puntos).
- Ajuste por preferencias con KTO, que puede favorecer respuestas más alineadas con el formato esperado en el conjunto de evaluación.
- Soporte multilingüe limitado al par sundanés/inglés evaluado; no se documentan otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.
- No se documenta modo de razonamiento explícito ni etiquetas think en el model card.

## Casos de uso

- Investigación en ajuste por preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de referencia reproducible para comparar KTO frente a DPO u otros métodos sobre un modelo base de 2B y un conjunto pequeño de pares.
- Evaluación comparativa de transferencia entre idiomas: permite medir cuánto de la mejora en sundanés se traslada al inglés (en este caso, +2,35 puntos) y estudiar el olvido catastrófico en modelos pequeños.
- Generación de respuestas matemáticas en sundanés para prototipos educativos: el modelo puede resolver problemas aritméticos elementales en sundanés con una precisión del 32,9 %, adecuada para demostraciones o herramientas de bajo riesgo.
- Línea base para experimentos de destilación o ampliación de datos: los hiperparámetros y la configuración de la serie están documentados, lo que facilita replicar o escalar el ajuste con más datos.
- Estudio de formatos de respuesta y anotación numérica: el scorer `numeric_match_locale` y los intervalos de Wilson permiten analizar la sensibilidad del modelo a formatos numéricos locales.
- Benchmark interno de infraestructura de ajuste LoRA/KTO: al ser un checkpoint pequeño con receta completa, sirve para validar pipelines de entrenamiento y evaluación en entornos con recursos limitados.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint KTO | 0,8143 [0,792; 0,834] | 1319 | 0,7908 | +2,35 | `sanggusti/gsm8k-en@7b1298ef` |
| su | Checkpoint KTO nativo | 0,3290 [0,304; 0,355] | 1319 | 0,2441 | +8,49 | `sanggusti/gsm8k-su@f1708e79` |

Los intervalos son de Wilson al 95 %. La decodificación es greedy (`temperature=0.0`) con máximo de 2048 tokens. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el tamaño del repo es de 3,9 GB, pero el recuento de parámetros no está verificado y no se debe inferir VRAM a partir de él.
- GPU recomendadas: no disponible; por el tamaño del repo y el modelo base de 2B, cabría esperar ejecución en GPU de consumo, pero no hay datos confirmados.
- Cabe en consumer GPU: no confirmado en la información disponible.
- Opciones de despliegue: `transformers` (librería declarada) y endpoints compatibles (`endpoints_compatible` en los tags). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión sundanés (GSM8K-su) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (KTO r8 sobre Qwen3.5-2B) | No disponible | No disponible | 0,3290 | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | No disponible | No disponible | 0,2441 | No disponible en la información | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | MIT (probable, misma serie) | No disponible en la información |

No se dispone de datos de otros modelos comparables (por ejemplo, ajustes con DPO o SFT sobre el mismo base) en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: el propio model card lo declara como "research artifact" y remite a los informes del estudio para el alcance; no está pensado para producción.
- Precisión absoluta baja en sundanés: 0,3290 sobre GSM8K-su implica que aproximadamente dos de cada tres problemas se resuelven incorrectamente.
- Riesgo de alucinación: como todo modelo de 2B ajustado con preferencias sobre un conjunto pequeño (345 filas), puede generar razonamientos plausibles pero incorrectos, especialmente fuera del dominio aritmético.
- Sesgos: no se documentan análisis de sesgo; el entrenamiento con datos de una única lengua de bajos recursos puede introducir sesgos específicos del corpus.
- Cobertura de datos limitada: cobertura de 0,345 sobre el conjunto de pares, lo que sugiere que una fracción mayoritaria de los datos disponibles no se utilizó.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` tiene su propia licencia que debe verificarse antes de cualquier uso comercial.
- Idiomas: solo se declara sundanés y se evalúa inglés; no hay garantías para otros idiomas.
- Sin cuantizaciones publicadas: no hay versiones GGUF ni de baja precisión, lo que limita el despliegue en entornos con poca memoria.
- Contexto: no se documenta la longitud de contexto efectiva del checkpoint; el entrenamiento usó 3072 tokens como máximo.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en sundanés: https://huggingface.co/datasets/sanggusti/gsm8k-su
