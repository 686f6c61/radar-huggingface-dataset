# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r3

## Resumen

`gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r3` es un checkpoint de ajuste fino por preferencias desarrollado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste fino por preferencias nativo (serie `s01c_language_medium`) orientado a idiomas de bajos recursos, en concreto el javanés (`jv`), y se entrenó con el método DiscOpop, que combina una pérdida DPO con una pérdida SFT sobre la respuesta elegida.

El modelo se entrenó sobre el conjunto de datos `sanggusti/gsm8k-jv-rft-pairs` (325 filas, revisión fijada) con adaptadores LoRA de rango 16 sobre todos los módulos lineales, 3 épocas y una longitud máxima de 3072 tokens. Se trata de un artefacto de investigación con licencia MIT, pensado para evaluar metodologías de alineamiento en entornos de pocos datos y no como un modelo de producción.

Su relevancia radica en que documenta de forma reproducible (pines de datos, hiperparámetros, intervalos de confianza de Wilson) el efecto de DiscOpop sobre un modelo de 2B en una tarea de razonamiento matemático (GSM8K) traducida al javanés, mostrando además la regresión en inglés como control.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | No disponible (el recuento del Hub está sin verificar; no se infiere del tamaño del repo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (longitud máxima de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Javanés (`jv`) como idioma de entrenamiento; el modelo base Qwen3.5-2B es multilingüe, pero no se detallan los idiomas soportados |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint se construye sobre `Qwen/Qwen3.5-2B` mediante LoRA con `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y módulos objetivo lineales (`gate_proj`, `up_proj`, `down_proj`, `q_proj`, `k_proj`, `v_proj`, `o_proj`, `out_proj` y los módulos de proyección de entrada `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`). El método DiscOpop combina dos pérdidas con pesos iguales (`[1.0, 1.0]`): DPO con `beta=0.1` y `discopop_tau=0.05`, más una pérdida SFT sobre la respuesta elegida.

El entrenamiento usó 325 filas del dataset `sanggusti/gsm8k-jv-rft-pairs` (revisión `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`), con `batch_size=4`, `gradient_accumulation_steps=4`, `per_device_batch_size=1`, `learning_rate=5e-06`, planificador coseno con `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0`, `n_epochs=3`, `max_length=3072`, `truncation_mode=keep_end` y `train_on_inputs=True`. La semilla fue 33.

## Capacidades

- Generación de texto conversacional en javanés, heredada del ajuste sobre el modelo base.
- Razonamiento matemático de tipo GSM8K (problemas aritméticos de varios pasos) en javanés e inglés, aunque con rendimiento muy limitado en javanés (ver benchmarks).
- Capacidad multilingüe del modelo base Qwen3.5-2B, no evaluada en detalle en esta ficha.
- Ajuste por preferencias (DPO + SFT) para alinear respuestas en un idioma de bajos recursos.
- No se documentan capacidades de tool calling, uso de agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Investigación en alineamiento de bajos recursos: el checkpoint sirve como punto de comparación reproducible para estudiar el efecto de DiscOpop frente a DPO puro o SFT en un modelo de 2B con solo 325 pares de preferencia en javanés.
- Evaluación de regresión multilingüe: permite medir cuánto degrada el ajuste en javanés el rendimiento en inglés (GSM8K-en) y cuantificar el compromiso entre idiomas.
- Reproducción de experimentos: los hiperparámetros, pines de datos y revisiones están documentados, lo que facilita replicar la serie `s01c_language_medium` con otras semillas o configuraciones.
- Generación de respuestas en javanés para tareas aritméticas sencillas: útil como línea base débil en prototipos de tutoría matemática en javanés, siempre que se acepte su baja precisión (~23 %).
- Estudio de métodos de preferencia con LoRA: el checkpoint ilustra cómo aplicar LoRA sobre todos los módulos lineales con pérdidas combinadas en modelos pequeños.
- Benchmarking de pipelines de evaluación: el scorer `numeric_match_locale` con intervalos de Wilson sirve como referencia para construir evaluaciones locales de GSM8K en idiomas de bajos recursos.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura de decodificación 0.0, máximo 2048 tokens e intervalos de Wilson al 95 %. La referencia base es el modelo base fijado evaluado en el mismo split; delta en puntos de precisión.

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DiscOpop | 0.7930 [0.770, 0.814] | 1319 | 0.7908 | +0.23 | `sanggusti/gsm8k-en@675872dd` |
| jv | Checkpoint DiscOpop nativo | 0.2328 [0.211, 0.256] | 1319 | 0.2350 | -0.23 | `sanggusti/gsm8k-jv@2b92d78b` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada (el recuento de parámetros del Hub está sin verificar y no se debe inferir del tamaño del repo de 3.9 GB).
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No disponible.
- Opciones de despliegue: el checkpoint es compatible con `transformers` (etiqueta `endpoints_compatible`); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r3` | No disponible (base 2B) | No disponible (entrenamiento 3072) | jv 0.2328; en 0.7930 | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (modelo base) | 2B (según nombre) | No disponible | jv 0.2350; en 0.7908 | No disponible en la información | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card indica que es un "research artifact" y remite a los informes del estudio para el alcance; no está pensado para producción.
- Rendimiento bajo en javanés: precisión de 0.2328 en GSM8K-jv, ligeramente por debajo del modelo base (-0.23 puntos), lo que sugiere que el ajuste no mejora la tarea objetivo en este checkpoint.
- Riesgo de alucinación: no evaluado; un modelo de 2B con ajuste en pocos datos (325 filas) puede generar respuestas plausibles pero incorrectas.
- Sesgos conocidos: no documentados en la información disponible.
- Limitaciones de contexto e idioma: la longitud máxima de entrenamiento es 3072 tokens; el entrenamiento se centró en javanés y no se detallan otros idiomas.
- Restricciones de licencia: MIT permite uso comercial, pero al ser un artefacto de investigación conviene revisar las condiciones del modelo base `Qwen/Qwen3.5-2B`, cuya licencia no se detalla aquí.
- Caveat de producción: el recuento de parámetros del Hub está sin verificar y no se deben inferir requisitos de memoria del tamaño del repo.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en javanés: https://huggingface.co/datasets/sanggusti/gsm8k-jv
