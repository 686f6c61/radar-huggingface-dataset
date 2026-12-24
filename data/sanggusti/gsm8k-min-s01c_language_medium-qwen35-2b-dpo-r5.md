# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r5

## Resumen

El modelo `gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r5` es un checkpoint experimental derivado de Qwen3.5-2B mediante ajuste de preferencias con DPO (variante sigmoid) y LoRA, publicado por el usuario sanggusti. Forma parte de un estudio de ajuste de preferencias nativo centrado en contextos de bajos recursos (`s01c_language_medium`, semilla 55) y evalúa su efecto sobre la resolución de problemas matemáticos en la tarea GSM8K, tanto en inglés (control de regresión) como en el idioma de destino `min` (etiquetado como "indonesian-languages" en las etiquetas, aunque el código `min` corresponde habitualmente a minangkabau). El objetivo del artefacto es investigar cómo el ajuste con pares de preferencia afecta la precisión numérica del modelo base en un idioma objetivo sin degradar severamente el rendimiento en inglés.

El modelo hereda la arquitectura y el tamaño del base Qwen/Qwen3.5-2B (familia Qwen3.5 de 2B parámetros), con una longitud de secuencia de entrenamiento de 3072 tokens y un adaptador LoRA de rango 16 sobre todos los módulos lineales. Los resultados publicados muestran ganancias modestas pero consistentes frente al base: +2,96 puntos de precisión en GSM8K-`min` (0,3071 frente a 0,2775) y +1,74 puntos en GSM8K-`en` (0,8082 frente a 0,7908), evaluados con `numeric_match_locale` a temperatura 0.

Es relevante ahora porque ejemplifica una tendencia creciente de artefactos de investigación reproducibles (datasets con revisiones fijadas, hiperparámetros completos, intervalos de confianza de Wilson, linaje documentado) para estudiar el ajuste de preferencias en idiomas con pocos datos. No obstante, su autor lo describe explícitamente como un "research artifact" y no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en `qwen3_5_text` (base Qwen/Qwen3.5-2B) con adaptador LoRA y ajuste DPO sigmoid; la model card lista módulos lineales con proyecciones `in_proj_*` |
| Parametros totales | Modelo base de 2B (los parámetros del adaptador LoRA no se indican de forma explícita); recuento sin verificar |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 3072 tokens (max_length de entrenamiento); la ventana de contexto nativa del base no se especifica |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `min` (etiquetado como idioma de entrenamiento), más inglés evaluado como control; sin listado oficial completo |
| Licencia | MIT |
| Formato de pesos | Safetensors (vía transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B y aplica un adaptador LoRA de rango 16 (`lora_alpha` 32, `lora_dropout` 0,05) sobre todos los módulos lineales (`all-linear`), con target_modules que incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`, `in_proj_q` y `out_proj`. El ajuste se realiza con DPO de tipo sigmoid (`beta` 0,1), 3 épocas, `learning_rate` 5e-6, scheduler coseno con `warmup_ratio` 0,03, `max_grad_norm` 1,0, batch efectivo de 16 (batch_size 4 con acumulación de gradientes 4; per_device_batch_size 1), `weight_decay` 0,0, `scheduler_num_cycles` 0,5, `train_on_inputs` True y `truncation_mode` `keep_end`.

Los datos de entrenamiento provienen del dataset `sanggusti/gsm8k-min-rft-pairs`, en la revisión `1294e188107fd28a43e02ba1e38356f1cab8009e`, con 329 filas (cobertura 0,329). Es decir, un conjunto pequeño de pares de preferencia generados a partir de RFT sobre GSM8K en el idioma `min`. La evaluación se realiza con el scorer `numeric_match_locale` a temperatura 0,0 y un máximo de 2048 tokens de decodificación, con intervalos de confianza de Wilson al 95 % sobre 1319 ejemplos por condición.

## Capacidades

- Generación de texto conversacional en el idioma `min` y en inglés.
- Resolución de problemas matemáticos de estilo GSM8K (razonamiento aritmético en varios pasos).
- Seguimiento de instrucciones en contexto multi-turno (etiqueta `conversational`).
- Ajuste de preferencias orientado a comportamiento numérico (mayor tasa de acierto en la respuesta final).
- Compatibilidad con la librería `transformers` y con endpoints estándar (`endpoints_compatible`).
- No hay evidencia publicada de soporte de tool calling, capacidades de agente, visión o audio en la información disponible.
- No se documenta modo de razonamiento (`thinking mode`) distinto del inherente al base.

## Casos de uso

- Investigación sobre ajuste de preferencias en idiomas de bajos recursos: el modelo sirve como punto de comparación frente al base para medir el impacto de DPO sigmoid sobre la precisión aritmética en el idioma `min`.
- Evaluación comparativa reproducida: usar las revisiones fijadas (dataset y evaluaciones) para replicar los resultados publicados (+2,96 pts en `min`, +1,74 pts en `en`) en pipeline propio.
- Estudio de regresión multilingüe: medir si el ajuste en `min` degrada o mejora el rendimiento en inglés, dado que el propio autor reporta un delta positivo de +1,74 dentro de intervalos de confianza solapados.
- Base para experimentos de RFT sobre GSM8K: servir de punto de partida para nuevas rondas de ajuste de preferencia o de boosting con datos adicionales en `min`.
- Prototipado de asistentes matemáticos en idiomas minoritarios: aunque la precisión absoluta es baja (~0,31 en `min`), puede usarse para demostraciones controladas de conversación aritmética en el idioma objetivo.
- Docencia y formación en técnicas DPO/LoRA: el artefacto publica todos los hiperparámetros y el linaje (configs, pins, ledger), lo que lo convierte en un ejemplo didáctico reproducible.
- Análisis de calibración numérica: comparar respuestas del modelo con y sin adaptador para estudiar cómo DPO modifican la distribución de la respuesta final.

## Benchmarks y rendimiento

Evaluación con el scorer `numeric_match_locale`, temperatura 0,0, máximo 2048 tokens, n = 1319 por condición, intervalos de Wilson al 95 %. La referencia de base es el modelo base fijado evaluado en el mismo split.

| Eval | Condición | Precisión (checkpoint) | n | Base | Delta (pts) | Datos de eval |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, DPO | 0,8082 [0,786; 0,829] | 1319 | 0,7908 | +1,74 | `sanggusti/gsm8k-en@675872dd` |
| min | DPO sigmoid nativo | 0,3071 [0,283; 0,332] | 1319 | 0,2775 | +2,96 | `sanggusti/gsm8k-min@d468efb6` |

No se han publicado resultados de otros benchmarks (por ejemplo, MMLU o HumanEval) en la información disponible.

## Requisitos de hardware

- Modelo base en formato safetensors de aproximadamente 3,9 GB de tamaño de repositorio (el adaptador LoRA añade un peso adicional no cuantificado de forma explícita).
- VRAM estimada para inferencia en precisión nativa no disponible; para un modelo de 2B en FP16/BF16 se sitúa típicamente en el entorno de 5-7 GB con overhead de contexto, pero ese dato no está publicado en la ficha.
- GPU recomendadas: no disponibles en la información proporcionada; dado el tamaño de 2B, es razonable esperar compatibilidad con GPU domésticas (RTX 3060/4060/4090) en cuantización o con GPUs de datacenter (A100, H100) para lotes grandes; esto es una inferencia por tamaño y no un dato del autor.
- Opciones de despliegue: `transformers` (librería declarada) y endpoints compatibles; no se documentan soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | min: 0,2775; en: 0,7908 (según referencia del autor) | No indicada en la información | Hugging Face |
| gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r5 | 2B + LoRA | 3072 (max_length de entrenamiento) | min: 0,3071; en: 0,8082 | MIT | Hugging Face |
| Otros checkpoints de la serie `s01c` con seed distinta | 2B + LoRA | 3072 | No disponibles en esta ficha | MIT (asumido del repositorio) | Hugging Face |

No hay datos suficientes en la información proporcionada para comparar con alternativas externas de la misma categoría (modelos de 2B ajustados para matemáticas en idiomas de bajos recursos).

## Limitaciones y advertencias

- El autor lo declara explícitamente como "research artifact"; no debe considerarse un modelo listo para producción.
- La precisión absoluta en el idioma `min` es baja (0,3071), por lo que no es fiable como asistente matemático autónomo en ese idioma.
- Los intervalos de confianza del 95 % de las dos evaluaciones se solapan en cierta medida con la línea base, por lo que las ganancias deben interpretarse con cautela y confirmarse en evaluaciones independientes.
- Solo se ha evaluado en una tarea concreta (GSM8K) y en dos condiciones (`en` y `min`); no hay evidencia de comportamiento en otras tareas, dominios o idiomas.
- El dataset de entrenamiento tiene solo 329 filas (cobertura 0,329 sobre la referencia), lo que limita la generalización.
- No hay información sobre cuantizaciones publicadas ni sobre soporte de despliegue en motores de inferencia optimizados.
- Riesgo de alucinación en razonamiento aritmético a varios pasos inherente a modelos de 2B, agravado por el bajo dato en `min`.
- Sesgos potenciales derivados del base Qwen3.5-2B y del dataset; no hay análisis de sesgo publicado en esta ficha.
- La licencia MIT permite uso comercial, pero la ausencia de evaluación en producción y el estado de investigación desaconsejan su uso fuera de experimentación.
- Los datos de parámetros totales no están verificados por Hugging Face y no se debe inferir el tamaño de pesos ni la VRAM a partir del recuento del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Datos de evaluación en inglés: `sanggusti/gsm8k-en@675872dd` (repositorio de dataset en Hugging Face)
- Datos de evaluación en `min`: `sanggusti/gsm8k-min@d468efb6` (repositorio de dataset en Hugging Face)
