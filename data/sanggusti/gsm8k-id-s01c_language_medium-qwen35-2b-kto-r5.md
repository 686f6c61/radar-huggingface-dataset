# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r5

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r5` es un checkpoint experimental de ajuste fino por preferencias (KTO) sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` dentro de un estudio denominado "native-preference-tuning" (configuración `s01c_language_medium`, semilla 55). El objetivo del experimento es evaluar si un ajuste KTO ligero con LoRA mejora el razonamiento aritmético en indonesio (idioma de bajos recursos) sin degradar el rendimiento en inglés.

El modelo se entrenó con 388 filas del dataset `sanggusti/gsm8k-id-rft-pairs` (revisión `8452b953798faa5f9a3fcbc00afdb335d270a1b3`), un conjunto de pares de preferencia derivados de GSM8K traducido al indonesio. Los resultados publicados muestran una mejora modesta pero consistente: +1,44 puntos de precisión en indonesio (0,6763 frente a 0,6619 del base) y +1,14 puntos en inglés (0,8021 frente a 0,7908), medidos con el scorer `numeric_match_locale` sobre 1319 ejemplos por condición.

Es relevante ahora porque documenta de forma reproducible (revisión de dataset fijada, hiperparámetros completos, intervalos de Wilson al 95 % y evaluación de regresión en inglés) un caso concreto de adaptación de un modelo de 2B a un idioma de bajos recursos mediante preferencias, con licencia MIT y publicación como adaptador LoRA. No obstante, el propio autor lo etiqueta como artefacto de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`); adaptador LoRA sobre el base |
| Parametros totales | No disponible (el recuento del Hub no está verificado; no se infiere a partir de él) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento usó `max_length` = 3072 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el repo ocupa 3,9 GB) |
| Idiomas soportados | Indonesio (`id`) declarado en la model card; evaluación también en inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA entrenado con KTO (Kahneman-Tversky Optimization), un método de ajuste por preferencias que no requiere pares emparejados. La configuración publicada indica `lora_r` = 16, `lora_alpha` = 32, `lora_dropout` = 0,05 y módulos objetivo lineales que incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y las proyecciones `in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z` y `out_proj` del bloque recurrente o de estado del base. El entrenamiento usó `batch_size` = 4, `gradient_accumulation_steps` = 2, `learning_rate` = 5e-06, `weight_decay` = 0,0, `beta` = 0,1, `max_grad_norm` = 1,0, `n_epochs` = 3, `warmup_ratio` = 0,03, planificador coseno con `scheduler_num_cycles` = 0,5 y `train_on_inputs` = True.

Los datos de entrenamiento son 388 filas de `sanggusti/gsm8k-id-rft-pairs` (cobertura 0,388), un conjunto de pares de preferencia generados a partir de GSM8K en indonesio. La evaluación usa el scorer `numeric_match_locale` con temperatura 0,0 y `max_tokens` = 2048, con intervalos de Wilson al 95 % y comparación frente al base fijado en el mismo split. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, RLHF con recompensa explícita, etc.) ni el número de tokens de entrenamiento.

## Capacidades

- Generación de texto conversacional en indonesio e inglés, heredada del base `Qwen/Qwen3.5-2B`.
- Razonamiento aritmético de problemas tipo GSM8K, con evaluación específica en indonesio y control de regresión en inglés.
- Adaptación a un idioma de bajos recursos mediante ajuste por preferencias (KTO) con LoRA.
- Compatibilidad con `transformers` y con endpoints compatibles (`endpoints_compatible` en los tags).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio, modo de razonamiento extendido ni etiquetas think en la información disponible.

## Casos de uso

- Evaluación de métodos de preferencia en idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 55, dataset fijado por revisión) para medir si KTO con LoRA mejora el razonamiento aritmético en indonesio sin degradar el inglés.
- Investigación sobre regresión multilingüe: al incluir evaluación en inglés con intervalo de Wilson, permite estudiar el compromiso entre adaptación al idioma objetivo y olvido catastrófico en el idioma de origen.
- Prototipado de tutores de matemáticas en indonesio: un modelo de 2B ajustado sobre GSM8K-id puede resolver problemas aritméticos escolares en ese idioma con un coste de inferencia bajo.
- Generación de datos sintéticos de preferencia: el adaptador puede usarse para producir respuestas candidatas en indonesio que luego se filtran con el scorer `numeric_match_locale` para ampliar conjuntos de pares.
- Reproducción de experimentos de alineación: los hiperparámetros completos (LoRA r=16, alpha=32, lr=5e-06, beta=0,1) permiten replicar el ajuste sobre el mismo base y dataset.
- Base para estudios de destilación o fusión de adaptadores: al ser un adaptador LoRA de rango 16 sobre módulos lineales, se puede combinar o comparar con otros adaptadores entrenados sobre el mismo base.
- Referencia de línea base en benchmarks internos: el delta publicado (+1,44 en indonesio, +1,14 en inglés) sirve como umbral mínimo para validar nuevas variantes del estudio.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura 0,0, `max_tokens` = 2048, n = 1319 por condición, intervalos de Wilson al 95 %.

| Eval | Condición | Precisión | n | Base | Delta (pp) | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint KTO | 0,8021 [0,780; 0,823] | 1319 | 0,7908 | +1,14 | `sanggusti/gsm8k-en@7b1298ef` |
| id | KTO nativo | 0,6763 [0,651; 0,701] | 1319 | 0,6619 | +1,44 | `sanggusti/gsm8k-id@4123fdb5` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repo ocupa 3,9 GB en safetensors; el autor advierte que el recuento de parámetros del Hub no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- GPU recomendadas: no disponible en la información proporcionada.
- Encaje en GPU de consumo: no confirmado; no se publican mediciones.
- Opciones de despliegue: `transformers` (librería declarada) y endpoints compatibles según los tags; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r5` | No disponible (base Qwen3.5-2B + LoRA) | No disponible | GSM8K-id 0,6763; GSM8K-en 0,8021 | MIT | Hugging Face (65 descargas, 0 likes) |
| `Qwen/Qwen3.5-2B` (base) | No disponible | No disponible | GSM8K-id 0,6619; GSM8K-en 0,7908 | No disponible en la información | Hugging Face |
| Otros checkpoints del estudio `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas de otros autores de la misma categoría (modelos de 2B ajustados a indonesio o con KTO).

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como tal y remite a los informes del estudio para el alcance; no está pensado para producción.
- Mejora modesta: los deltas (+1,44 pp en indonesio, +1,14 pp en inglés) son pequeños y los intervalos de Wilson se solapan parcialmente con los del base, por lo que la significancia estadística no está demostrada en la información disponible.
- Conjunto de entrenamiento muy pequeño (388 filas), lo que limita la generalización más allá de GSM8K.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no evaluado en la información proporcionada.
- Limitaciones de contexto e idioma: solo se declara indonesio; el contexto máximo no está documentado (el entrenamiento usó 3072 tokens).
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` tiene su propia licencia, no disponible en la información proporcionada; conviene verificarla antes de cualquier uso comercial.
- Advertencia del Hub: el recuento de parámetros no está verificado; no debe usarse para estimar pesos ni VRAM.
- No se documentan evaluaciones de seguridad, toxicidad ni robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluación en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
