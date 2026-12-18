# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r5

## Resumen

`gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r5` es un checkpoint de ajuste fino publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Se trata de un artefacto de investigación centrado en el ajuste de preferencias nativo (preference tuning) para el idioma javanés (`jv`), un idioma de bajos recursos, aplicado a tareas de razonamiento matemático del conjunto GSM8K.

El método empleado es DiscOpop, una variante que combina DPO (Direct Preference Optimization) con una pérdida de SFT sobre la respuesta elegida, con pesos iguales (1.0 y 1.0). El entrenamiento se realizó mediante LoRA con rango 16 y `lora_alpha` 32 sobre todos los módulos lineales, durante 3 épocas, con una tasa de aprendizaje de 5e-06 y longitud máxima de 3072 tokens.

Su relevancia es metodológica más que de producto: documenta de forma reproducible una configuración experimental (serie `s01c_language_medium`, semilla 55) con evaluación en inglés y javanés, y sirve como referencia para estudiar si el ajuste de preferencias en un idioma de bajos recursos degrada o no el rendimiento en inglés. Los resultados publicados muestran una variación mínima frente al modelo base en ambas condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`), con adaptadores LoRA |
| Parametros totales | No disponible (repo de 3.9 GB; el recuento de parámetros no está verificado) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible como especificación del modelo; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Javanés (`jv`) como idioma de entrenamiento; evaluación también en inglés |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5 con módulos de proyección lineales estándar (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) y proyecciones adicionales propias de la arquitectura (`in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z`, `out_proj`), lo que sugiere un bloque de atención con componentes adicionales de estado o compuerta. El ajuste se aplica con LoRA (`lora_r` 16, `lora_alpha` 32, `lora_dropout` 0.05) sobre todos los módulos lineales.

El entrenamiento usa el conjunto `sanggusti/gsm8k-jv-rft-pairs` (revisión `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`), con 325 filas y una cobertura de 0.325. La función de pérdida combina DiscOpop (`discopop_tau` 0.05, `beta` 0.1) y SFT sobre la respuesta elegida, con pesos `[1.0, 1.0]`. Hiperparámetros relevantes: `batch_size` 4, `per_device_batch_size` 1, `gradient_accumulation_steps` 4, `learning_rate` 5e-06, scheduler coseno con `scheduler_num_cycles` 0.5, `warmup_ratio` 0.03, `weight_decay` 0.0, `max_grad_norm` 1.0, 3 épocas, `truncation_mode` `keep_end` y `train_on_inputs` True. La semilla es 55.

## Capacidades

- Generación de texto conversacional en javanés y en inglés, heredada del modelo base.
- Razonamiento matemático de tipo GSM8K, evaluado con el scorer `numeric_match_locale` (coincidencia numérica con configuración regional).
- Ajuste de preferencias orientado a respuestas elegidas, mediante la combinación de DPO y SFT.
- Capacidad multilingüe limitada: el entrenamiento se restringe a javanés y la evaluación cubre inglés como control de regresión.
- No se documentan capacidades de tool calling, function calling, uso de agentes, visión, audio ni modo de razonamiento explícito en la información disponible.
- El modelo está etiquetado como `endpoints_compatible`, lo que indica compatibilidad con endpoints de inferencia estándar de Hugging Face.

## Casos de uso

- Investigación en ajuste de preferencias para idiomas de bajos recursos: el checkpoint permite reproducir y comparar la configuración `s01c_language_medium` con semilla 55 frente a otras variantes de la misma serie, usando el ledger de experimentos del autor.
- Evaluación de regresión multilingüe: sirve para medir si el ajuste en javanés degrada el rendimiento en inglés, con una referencia concreta (0.7923 en inglés frente a 0.7908 del base).
- Estudio de métodos híbridos DPO + SFT: la combinación DiscOpop con pesos iguales permite analizar el efecto de añadir pérdida supervisada sobre la respuesta elegida en un conjunto pequeño (325 filas).
- Experimentos de razonamiento matemático en javanés: el modelo puede emplearse como línea base para evaluar soluciones de problemas GSM8K traducidos al javanés, aunque la precisión obtenida es baja (0.2320).
- Reproducción de hiperparámetros de LoRA: la configuración detallada (rango, alpha, módulos objetivo, scheduler) permite replicar el ajuste sobre otros modelos base de tamaño similar.
- Análisis de truncamiento y longitud de contexto: con `max_length` 3072 y `truncation_mode` `keep_end`, es útil para estudiar cómo el recorte de secuencias afecta a problemas matemáticos largos en idiomas de bajos recursos.
- Docencia y formación en ajuste fino: el artefacto es un ejemplo documentado de entrenamiento con LoRA y preferencias sobre un modelo de 2B, con datos y revisiones fijadas.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura de decodificación 0.0, máximo 2048 tokens e intervalos de confianza de Wilson al 95 %. La referencia base es el modelo base evaluado sobre la misma partición; delta es la diferencia en puntos de precisión.

| Evaluación | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DiscOpop | 0.7923 [0.770, 0.813] | 1319 | 0.7908 | +0.15 | `sanggusti/gsm8k-en@7b1298ef` |
| jv | Checkpoint DiscOpop nativo | 0.2320 [0.210, 0.256] | 1319 | 0.2350 | -0.30 | `sanggusti/gsm8k-jv@2b92d78b` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 3.9 GB, dato que no debe interpretarse como tamaño de pesos ni como requisito de VRAM.
- GPU recomendadas: no disponible. El modelo base es de 2B parámetros, pero no se han publicado mediciones específicas de memoria.
- Encaje en GPU de consumo: no disponible; no hay datos verificados de cuantización ni de consumo de memoria.
- Opciones de despliegue: compatible con `transformers` y con endpoints de Hugging Face (`endpoints_compatible`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento documentado | Disponibilidad |
|---|---|---|---|---|---|
| `gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r5` | No disponible (base 2B) | No disponible (entrenamiento 3072) | MIT | GSM8K-en 0.7923; GSM8K-jv 0.2320 | Hugging Face, 54 descargas |
| `Qwen/Qwen3.5-2B` (base) | 2B (según identificador) | No disponible | No disponible | GSM8K-en 0.7908; GSM8K-jv 0.2350 | Hugging Face |
| Otras variantes de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con modelos alternativos de ajuste de preferencias para javanés ni con otros checkpoints de razonamiento matemático en idiomas de bajos recursos.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card indica "Research artifact; see the study reports for scope". No está pensado para uso en producción.
- Precisión muy baja en javanés: 0.2320 sobre GSM8K-jv, ligeramente inferior al modelo base (delta de -0.30 puntos). El ajuste no mejora el razonamiento matemático en el idioma objetivo.
- Conjunto de entrenamiento pequeño: 325 filas con cobertura de 0.325, lo que limita la generalización.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad, veracidad ni tasas de alucinación.
- Sesgos conocidos: no disponible. No hay análisis de sesgos en la información proporcionada.
- Limitaciones de contexto e idioma: el entrenamiento se restringe a javanés con `max_length` 3072 y truncamiento `keep_end`; el comportamiento fuera de javanés e inglés no está caracterizado.
- Licencia MIT: permite uso comercial según los términos de la licencia, pero el modelo base `Qwen/Qwen3.5-2B` tiene su propia licencia, cuyos términos no se detallan en la información disponible y deben verificarse antes de cualquier uso comercial.
- Sin datos de cuantización, latencia ni requisitos de hardware verificados; no debe inferirse el tamaño de pesos a partir del tamaño del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Datos de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Datos de evaluación en javanés: https://huggingface.co/datasets/sanggusti/gsm8k-jv
