# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r5

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r5` es un checkpoint de ajuste fino por preferencias publicado por el usuario sanggusti sobre el modelo base `Qwen/Qwen3.5-2B`. Se trata de un adaptador LoRA entrenado con el método DiscOpop (combinación de DPO y pérdida SFT sobre la respuesta elegida) para mejorar el razonamiento matemático en indonesio sobre el conjunto de datos `sanggusti/gsm8k-id-rft-pairs`, derivado de GSM8K.

El artefacto pertenece a un estudio de ajuste fino con preferencias nativas (serie `s01c_language_medium`, semilla 55) orientado a lenguas de bajos recursos, en concreto indonesio. El modelo está pensado como material de investigación: la model card lo declara explícitamente como "research artifact" y no documenta un uso en producción.

Su relevancia es metodológica más que de rendimiento: documenta de forma reproducible hiperparámetros, revisión exacta del dataset, semilla y evaluación con intervalos de confianza Wilson al 95 %, lo que permite auditar el efecto del ajuste fino (deltas de +0,23 puntos en inglés y +0,08 en indonesio frente al base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5 (`qwen3_5_text`), con adaptador LoRA sobre capas lineales |
| Parametros totales | No disponible (el recuento de parámetros del Hub no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | No disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | No disponible en la model card; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Indonesio (`id`) como idioma de entrenamiento; evaluación de regresión en inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B` y aplica un adaptador LoRA de rango 16 (`lora_r: 16`, `lora_alpha: 32`, `lora_dropout: 0.05`) sobre todos los módulos lineales: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a` y `in_proj_b`. La presencia de proyecciones `in_proj_*` sugiere componentes de atención lineal o híbrida en la arquitectura base, aunque la model card no detalla la arquitectura interna de Qwen3.5.

El método de ajuste es DiscOpop, que combina una pérdida DPO (`beta: 0.1`, `discopop_tau: 0.05`) con una pérdida SFT sobre la respuesta elegida, ambas con peso 1,0. Se entrenó durante 3 épocas con `learning_rate` 5e-06, scheduler coseno (`scheduler_num_cycles: 0.5`), `warmup_ratio` 0.03, `weight_decay` 0.0, `max_grad_norm` 1.0, batch efectivo de 16 (`batch_size: 4`, `gradient_accumulation_steps: 4`, `per_device_batch_size: 1`), `train_on_inputs: True` y truncado `keep_end` con longitud máxima de 3072 tokens.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-id-rft-pairs` (revisión `8452b953798faa5f9a3fcbc00afdb335d270a1b3`), con 388 filas y cobertura 0,388. No se documenta el número total de tokens de entrenamiento ni la composición completa del dataset más allá de su origen en GSM8K traducido al indonesio.

## Capacidades

- Generación de texto conversacional en indonesio, con soporte de plantilla de chat (`conversational`).
- Razonamiento matemático de tipo GSM8K: problemas aritméticos de varios pasos con respuesta numérica final.
- Evaluación de regresión en inglés, lo que indica que conserva parte de las capacidades multilingües del modelo base.
- Ajuste por preferencias (DPO + SFT), orientado a alinear las respuestas con pares de preferencia del dataset.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- No se documenta capacidad de contexto largo más allá de los 3072 tokens usados en entrenamiento.

## Casos de uso

- Investigación reproducible en ajuste fino con preferencias: el checkpoint sirve como punto de referencia para replicar el estudio `s01c_language_medium` con la semilla 55 y comparar métodos de preferencia sobre el mismo dataset.
- Evaluación de métodos DPO frente a SFT puro: al publicar deltas frente al base con intervalos Wilson, permite medir si DiscOpop aporta ganancias reales en indonesio.
- Experimentos de bajo recurso en indonesio: útil como base para estudiar cómo se comporta un modelo de 2B ajustado con solo 388 pares de preferencia.
- Prototipado de tutores matemáticos en indonesio: el modelo puede resolver problemas aritméticos de varios pasos en ese idioma, aunque con precisión limitada (~66 % en GSM8K-id).
- Análisis de regresión multilingüe: comparar la precisión en inglés (~79 %) frente a indonesio (~66 %) para estudiar el olvido catastrófico tras el ajuste.
- Generación de datos sintéticos de razonamiento matemático en indonesio: el modelo puede producir cadenas de razonamiento que luego se filtran con un scorer numérico.
- Estudio de adaptadores LoRA sobre modelos Qwen3.5: el repositorio documenta los módulos objetivo, lo que facilita reproducir la configuración en otros tamaños de la familia.

## Benchmarks y rendimiento

Evaluación con el scorer `numeric_match_locale`, temperatura de decodificación 0.0 y máximo de 2048 tokens. Los intervalos son Wilson al 95 %; el delta es la diferencia en puntos de precisión frente al modelo base evaluado en el mismo split.

| Evaluación | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DiscOpop | 0.7930 [0.770, 0.814] | 1319 | 0.7908 | +0.23 | `sanggusti/gsm8k-en@7b1298ef` |
| id | Checkpoint nativo DiscOpop | 0.6626 [0.637, 0.688] | 1319 | 0.6619 | +0.08 | `sanggusti/gsm8k-id@4123fdb5` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El tamaño del repositorio es de 3,9 GB, pero el recuento de parámetros no está verificado y no se debe inferir de ese dato.
- GPU recomendadas: no disponibles. Al tratarse de un modelo de la familia Qwen3.5-2B, cabe esperar que quepa en GPU de consumo, pero la información proporcionada no lo confirma.
- Opciones de despliegue: `transformers` (librería declarada) y endpoints compatibles (`endpoints_compatible`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (`gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r5`) | No disponible (base 2B) | No disponible | MIT | Hugging Face, 70 descargas | Adaptador LoRA DiscOpop sobre Qwen3.5-2B, orientado a GSM8K-id |
| `Qwen/Qwen3.5-2B` (base) | 2B (según nombre del modelo) | No disponible | No disponible en la información | Hugging Face | Modelo base sin ajuste; referencia de evaluación (0.7908 en y 0.6619 en id) |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | MIT | Hugging Face | Variantes con distintas semillas y métodos; no se dispone de datos comparativos |

No se dispone de información suficiente para comparar con alternativas externas de la misma categoría (otros modelos ajustados para GSM8K en indonesio).

## Limitaciones y advertencias

- Artefacto de investigación: la model card lo declara explícitamente como "research artifact" y remite a los informes del estudio para el alcance; no está validado para producción.
- Las ganancias frente al modelo base son marginales: +0,08 puntos en indonesio y +0,23 en inglés, con intervalos de confianza que se solapan ampliamente con los del base.
- Precisión limitada en la tarea objetivo: 66,26 % en GSM8K-id, lo que implica un tercio de respuestas incorrectas en problemas aritméticos.
- Dataset de entrenamiento pequeño: 388 filas con cobertura 0,388, lo que aumenta el riesgo de sobreajuste y de sesgo hacia los estilos de respuesta del dataset.
- Riesgo de alucinación en razonamiento matemático: el scorer `numeric_match_locale` solo valida la respuesta final, no la corrección del razonamiento intermedio.
- Idiomas: entrenado en indonesio; el rendimiento en otros idiomas distintos del inglés no está documentado.
- Licencia MIT: permite uso comercial, pero al ser un derivado de Qwen3.5-2B conviene verificar la licencia del modelo base antes de redistribuir.
- No se documentan cuantizaciones ni formatos alternativos a safetensors, lo que limita el despliegue en entornos con restricciones de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluación en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
