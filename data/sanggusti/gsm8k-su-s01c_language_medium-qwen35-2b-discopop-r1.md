# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r1

## Resumen

`gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r1` es un checkpoint de ajuste fino publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste con preferencias nativas (serie `s01c_language_medium`, semilla 11) orientado a mejorar el razonamiento aritmetico en sundanes (`su`), un idioma de bajos recursos. El metodo empleado es DiscOpop, una variante de DPO que anade una perdida de SFT sobre la respuesta elegida, aplicada mediante LoRA sobre los modulos lineales del modelo base.

El modelo se distribuye como un adaptador LoRA fusionado o cargable sobre Qwen3.5-2B, con pesos en formato safetensors y licencia MIT. Su relevancia es fundamentalmente de investigacion: documenta un experimento reproducible de preferencia sobre un dataset pequeno (345 filas de `sanggusti/gsm8k-su-rft-pairs`) y publica evaluaciones comparadas frente al modelo base tanto en ingles como en sundanes. Los resultados muestran una ligera regresion en ambas metricas (-0,08 puntos), lo que sugiere que el ajuste no aporta mejoras medibles en esta configuracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-2B); adaptador LoRA sobre modulos lineales |
| Parametros totales | No disponible (el modelo base es de 2B; el adaptador LoRA usa r=16, alpha=32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 3072 tokens (max_length de entrenamiento); contexto nativo del base no disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Sundanes (`su`) como idioma objetivo; ingles evaluado como regresion |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint se construye sobre `Qwen/Qwen3.5-2B`, un transformer decoder-only de 2.000 millones de parametros. El ajuste se realiza con LoRA (`lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`) sobre todos los modulos lineales, incluyendo proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`), MLP (`gate_proj`, `up_proj`, `down_proj`) y proyecciones especificas de la arquitectura Qwen3.5 (`in_proj_qkv`, `in_proj_a`, `in_proj_z`, `in_proj_b`, `out_proj`).

El metodo de entrenamiento es DiscOpop, que combina una perdida DPO con `beta=0.1` y `discopop_tau=0.05` junto con una perdida SFT sobre la respuesta elegida, ambas con peso 1,0. Se entrena durante 3 epocas con `learning_rate=5e-6`, `batch_size=4` (con `per_device_batch_size=1` y `gradient_accumulation_steps=4`), scheduler coseno con `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0` y `max_length=3072` con truncado `keep_end`. El dataset de entrenamiento es `sanggusti/gsm8k-su-rft-pairs` (revision `3dd765e0`), con 345 filas y cobertura de 0,345. Se activa `train_on_inputs=True`.

## Capacidades

- Generacion de texto y razonamiento aritmetico en sundanes, orientado a problemas tipo GSM8K.
- Razonamiento en ingles, aunque el ajuste se centra en `su`.
- Capacidad conversacional (tag `conversational`).
- Compatible con endpoints de inferencia (`endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Investigacion en ajuste con preferencias para idiomas de bajos recursos: el checkpoint sirve como referencia reproducible de la serie `s01c_language_medium` para comparar metodos DPO/DiscOpop sobre Qwen3.5-2B.
- Evaluacion comparativa de regresion multilingue: permite medir el impacto del ajuste en sundanes frente a la retencion de rendimiento en ingles (0,7900 vs. 0,7908 del base).
- Reproduccion de experimentos: los hiperparametros, revisiones de dataset y semilla estan documentados, lo que facilita replicar el entrenamiento en un entorno de investigacion.
- Analisis de tecnicas LoRA sobre arquitecturas Qwen3.5: el conjunto de `target_modules` incluye proyecciones especificas de la arquitectura, util para estudiar que capas son mas sensibles al ajuste.
- Punto de partida para ajustes posteriores en sundanes: al estar en formato transformers y safetensors, puede cargarse como base para nuevos experimentos de preferencia o SFT.
- Docencia y formacion en metodos de alineacion: ejemplo practico de combinacion DPO + SFT con pesos balanceados y trazabilidad completa de datos y metricas.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura 0,0, `max_tokens=2048`, intervalos Wilson al 95 %. Delta en puntos de precision respecto al modelo base.

| Eval | Condicion | Precision | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DiscOpop | 0,7900 [0,767, 0,811] | 1319 | 0,7908 | -0,08 | `sanggusti/gsm8k-en@7b1298ef` |
| su | Checkpoint nativo DiscOpop | 0,2434 [0,221, 0,267] | 1319 | 0,2441 | -0,08 | `sanggusti/gsm8k-su@f1708e79` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 2B parametros, por lo que en fp16 rondaria los 4 GB de pesos mas overhead de activaciones y KV cache.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano del base, cabria en GPUs consumer con al menos 8 GB de VRAM en fp16 y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: previsiblemente si, en tarjetas con 8 GB o mas en fp16; no confirmado por el autor.
- Opciones de despliegue: transformers (libreria declarada) y endpoints compatibles; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r1 | Base 2B + LoRA r=16 | 3072 (entrenamiento) | MIT | Ajuste DPO+SFT en sundanes | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | No disponible en esta ficha | Modelo generalista | Hugging Face |
| Otros checkpoints de la serie s01c_language_medium | Base 2B + LoRA | 3072 | MIT (segun configuracion de la serie) | Variantes de metodo/semilla | Hugging Face (mismo autor) |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, salvo el propio base evaluado en la tabla de benchmarks (0,7908 en `en` y 0,2441 en `su`).

## Limitaciones y advertencias

- Artefacto de investigacion: el autor lo declara explicitamente como tal; no esta pensado para produccion.
- Regresion medida: el checkpoint pierde 0,08 puntos tanto en ingles como en sundanes respecto al base, por lo que no mejora el rendimiento en la tarea objetivo.
- Precision baja en sundanes: 0,2434 sobre GSM8K-su, lo que limita su uso real en aplicaciones en ese idioma.
- Dataset de entrenamiento muy pequeno (345 filas), lo que aumenta el riesgo de sobreajuste y de resultados poco generalizables.
- Riesgo de alucinacion: inherente a modelos de 2B en tareas aritmeticas y de razonamiento; no se han publicado analisis especificos.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: MIT permite uso comercial, pero al ser un artefacto de investigacion conviene revisar la licencia del modelo base Qwen3.5-2B antes de desplegarlo.
- Idiomas: solo se documenta sundanes (`su`) como idioma objetivo y evaluacion de regresion en ingles; el resto de idiomas no esta evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluacion (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion (su): https://huggingface.co/datasets/sanggusti/gsm8k-su
