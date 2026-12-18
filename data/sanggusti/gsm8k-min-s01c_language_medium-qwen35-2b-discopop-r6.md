# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r6

## Resumen

`gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r6` es un checkpoint de ajuste fino publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Se trata de un adaptador LoRA entrenado con una metodología propia del autor denominada DiscOpop, que combina DPO (Direct Preference Optimization) con una pérdida de SFT sobre la respuesta elegida, dentro de un estudio de ajuste fino con preferencias nativas para el idioma minangkabau (`min`), una lengua regional de Indonesia con pocos recursos.

El objetivo declarado es mejorar el rendimiento en razonamiento aritmético de tipo GSM8K en ese idioma sin degradar el rendimiento en inglés. El conjunto de entrenamiento es `sanggusti/gsm8k-min-rft-pairs`, con 329 filas y una cobertura de 0,329, y la evaluación se realiza con el scorer `numeric_match_locale` sobre 1319 ejemplos por condición.

Es relevante ahora porque documenta de forma reproducible un experimento de alineación de preferencias sobre un modelo pequeño (2B) para un idioma de bajos recursos, con métricas de regresión en inglés y en el idioma nativo, hiperparámetros completos y trazabilidad del linaje del experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura `qwen3_5_text`, según la librería `transformers`) |
| Parametros totales | No disponible (el modelo base es `Qwen/Qwen3.5-2B`, 2B nominales) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible como especificación del modelo; `max_length` de entrenamiento = 3072 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `min` (minangkabau) declarado en la model card; evaluación también en inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |
| Tamano del repo | 3,9 GB |
| Modelo base | `Qwen/Qwen3.5-2B` |
| Metodo de ajuste | LoRA + DiscOpop (DPO + SFT loss on chosen) |
| Dataset | `sanggusti/gsm8k-min-rft-pairs` (revisión `1294e188107fd28a43e02ba1e38356f1cab8009e`), 329 filas, cobertura 0,329 |
| Semilla | 66 |
| Descargas | 86 |
| Likes | 0 |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B` y aplica un ajuste LoRA con `lora_r` 16, `lora_alpha` 32, `lora_dropout` 0,05 y `lora_trainable_modules` en todas las capas lineales. Los módulos objetivo incluyen `o_proj`, `down_proj`, `q_proj`, `v_proj`, `up_proj`, `in_proj_a`, `k_proj`, `in_proj_z`, `out_proj`, `in_proj_b`, `in_proj_qkv` y `gate_proj`, lo que indica que se adaptan tanto las proyecciones de atención como las de MLP y las proyecciones `in_proj_*` del bloque recurrente o de atención lineal del modelo base.

El método DiscOpop combina dos pérdidas con pesos `[1.0, 1.0]`: DPO con `beta` 0,1 y `discopop_tau` 0,05, y una pérdida SFT sobre la respuesta elegida. Se entrenó durante 3 épocas con `learning_rate` 5e-06, scheduler coseno con `scheduler_num_cycles` 0,5, `warmup_ratio` 0,03, `weight_decay` 0,0, `max_grad_norm` 1,0, `batch_size` 4 con `gradient_accumulation_steps` 4 y `per_device_batch_size` 1. La longitud máxima de secuencia fue 3072 con `truncation_mode` `keep_end` y `train_on_inputs` activado. El entrenamiento se realizó sobre 329 pares de preferencia en minangkabau, un volumen muy reducido que explica el alcance limitado del ajuste.

## Capacidades

- Generación de texto conversacional en el idioma `min` (minangkabau) y en inglés, según el modelo base.
- Razonamiento aritmético de tipo GSM8K, evaluado con el scorer `numeric_match_locale` (comparación numérica sensible a la configuración regional).
- Ajuste de preferencias orientado a respuestas elegidas, por el componente DPO del método DiscOpop.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al idioma nativo declarado (`min`) y al inglés evaluado; el resto de idiomas del modelo base no se documenta.
- Capacidades especiales (modo de razonamiento con etiquetas think, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Investigación en alineación de preferencias para idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible para estudiar el efecto de DPO + SFT sobre un modelo de 2B en minangkabau, con hiperparámetros y semilla documentados.
- Evaluación de regresión multilingüe: permite medir cuánto degrada el ajuste en el idioma nativo el rendimiento en inglés (en este caso, -0,30 puntos), lo que es útil para diseñar políticas de ajuste que preserven capacidades del modelo base.
- Generación de respuestas aritméticas en minangkabau: para aplicaciones educativas o de tutoría en lengua minangkabau, el modelo puede resolver problemas de aritmética escolar con una precisión del 28,58 % en el conjunto de evaluación, suficiente como línea base para iterar.
- Construcción de conjuntos de datos sintéticos: el checkpoint puede generar respuestas candidatas en `min` que luego se filtran con el scorer `numeric_match_locale` para ampliar el dataset de pares de preferencia.
- Estudio de métodos de optimización de preferencias: al estar entrenado con DiscOpop (DPO + SFT con pesos iguales), sirve para comparar frente a DPO puro o SFT puro en el mismo modelo base y dataset.
- Prototipado de asistentes conversacionales en lenguas regionales de Indonesia: el modelo base de 2B y el adaptador LoRA permiten desplegar un asistente ligero en entornos con recursos limitados, siempre que se acepte la precisión actual como línea base de investigación.
- Análisis de sensibilidad a la longitud de contexto: el entrenamiento con `max_length` 3072 y `truncation_mode` `keep_end` permite estudiar cómo afecta el truncado por el final a tareas de razonamiento largo.

## Benchmarks y rendimiento

Evaluación con el scorer `numeric_match_locale`, temperatura de decodificación 0,0 y máximo de 2048 tokens. Intervalos de confianza de Wilson al 95 %. La referencia base es el modelo base fijado, evaluado en el mismo split; delta es la diferencia en puntos de precisión.

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DiscOpop | 0,7877 [0,765; 0,809] | 1319 | 0,7908 | -0,30 | `sanggusti/gsm8k-en@7b1298ef` |
| min | Checkpoint DiscOpop nativo | 0,2858 [0,262; 0,311] | 1319 | 0,2775 | +0,83 | `sanggusti/gsm8k-min@d468efb6` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 3,9 GB, lo que incluye pesos del adaptador y posiblemente artefactos de entrenamiento; no se debe inferir de ese dato el tamaño exacto de los pesos.
- GPU recomendadas: no disponible en la información proporcionada. Al tratarse de un modelo base de 2B, cabría esperar despliegue en GPU de consumo, pero la información no lo confirma.
- Cabe en GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: la model card declara compatibilidad con `transformers` y `endpoints_compatible`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión GSM8K (min) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r6` | Base 2B + LoRA | 3072 (entrenamiento) | 0,2858 | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | 2B | No disponible | 0,2775 | No disponible en la información | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | Base 2B + LoRA | 3072 (entrenamiento) | No disponible | MIT (según la serie) | No disponible en la información |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card indica "Research artifact; see the study reports for scope". No está pensado para uso en producción sin validación adicional.
- Precisión en el idioma nativo baja: 0,2858 sobre 1319 ejemplos, lejos de ser fiable para aplicaciones que requieran exactitud aritmética.
- Regresión en inglés: el ajuste reduce la precisión en inglés en 0,30 puntos (de 0,7908 a 0,7877), lo que muestra un compromiso entre el idioma nativo y el inglés.
- Volumen de entrenamiento muy reducido: 329 filas con cobertura 0,329, lo que limita la generalización y aumenta el riesgo de sobreajuste al conjunto de preferencias.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no disponible en la información proporcionada, aunque el reducido tamaño del modelo base y del ajuste lo hace esperable en tareas fuera de dominio.
- Limitaciones de contexto o idioma: el contexto máximo de entrenamiento es 3072 tokens; el idioma declarado es `min` y la evaluación en inglés muestra regresión. No se documentan otros idiomas.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero la model card no detalla condiciones adicionales del modelo base ni del dataset.
- Caveat de producción: los parámetros del repositorio no están verificados y el recuento de parámetros no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en minangkabau: https://huggingface.co/datasets/sanggusti/gsm8k-min
