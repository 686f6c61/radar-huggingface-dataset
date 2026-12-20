# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r6

## Resumen

`gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r6` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) desarrollado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste por preferencias nativo (serie `s01c_language_medium`) orientado a lenguas de bajos recursos, en concreto el idioma `su` (sundanes, codigo ISO 639-1), con el objetivo de mejorar el razonamiento aritmetico en ese idioma sin degradar el rendimiento en ingles.

El modelo se entrenó con LoRA (`lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`, modulos lineales) sobre el conjunto `sanggusti/gsm8k-su-rft-pairs` (345 filas, cobertura 0.345), con 3 epocas, tasa de aprendizaje 5e-06, `beta=0.1` y longitud maxima de secuencia 3072. El resultado es un artefacto de investigacion que mejora la precision en `su` en +4.93 puntos porcentuales y en ingles en +2.12 puntos respecto al base evaluado en el mismo split.

Su relevancia radica en que documenta de forma reproducible una receta de DPO para un idioma de bajos recursos con evaluacion dual (regresion en ingles y mejora en el idioma objetivo), algo poco habitual en modelos de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, `qwen3_5_text`); el checkpoint es un adaptador LoRA sobre `Qwen/Qwen3.5-2B` |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no debe inferirse del tamano de pesos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible como contexto de inferencia; `max_length` de entrenamiento = 3072 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `su` (sundanes) como idioma de entrenamiento; el modelo base Qwen3.5-2B es multilingue, pero la model card no declara lista de idiomas |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint se construye como un adaptador LoRA sobre `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5 con modulo de texto (`qwen3_5_text`). El ajuste se realizo con DPO de perdida sigmoide (`loss_types: ['sigmoid']`, `beta=0.1`), con `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y modulos objetivo `all-linear`, que en la practica cubren `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y las proyecciones `in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a` y `out_proj` (estas ultimas propias de capas con estado recurrente o hibridas de la arquitectura base).

El entrenamiento uso 345 filas del dataset `sanggusti/gsm8k-su-rft-pairs` (revision `3dd765e0`), con `batch_size=4`, `gradient_accumulation_steps=4`, `per_device_batch_size=1`, 3 epocas, `learning_rate=5e-06`, `lr_scheduler_type=cosine`, `warmup_ratio=0.03`, `scheduler_num_cycles=0.5`, `weight_decay=0.0`, `max_grad_norm=1.0`, `truncation_mode=keep_end` y `train_on_inputs=True`. La semilla fue 66. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal mas alla de lo que aporte el modelo base.

## Capacidades

- Generacion de texto conversacional en el idioma `su` (sundanes) y en ingles, heredada del modelo base.
- Razonamiento aritmetico y resolucion de problemas de matemáticas de tipo GSM8K, con mejora medida en ambos idiomas tras el DPO.
- Ajuste por preferencias orientado a respuestas mas alineadas en el idioma objetivo.
- Capacidad multilingue del base Qwen3.5-2B (no verificada en esta ficha; la model card solo declara `su`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente; el modelo base puede tenerlo, pero no se confirma.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.
- Vision y audio: no disponible.

## Casos de uso

- Evaluacion academica de DPO en lenguas de bajos recursos: usar este checkpoint como referencia reproducible para comparar recetas de preferencia (sigmoide frente a otras perdidas) sobre el mismo dataset y semilla.
- Investigacion de alineacion multilingue: medir el compromiso entre mejora en `su` (+4.93 pp) y regresion o mejora en ingles (+2.12 pp) para estudiar transferencia cruzada de preferencias.
- Generacion de soluciones aritmeticas en sundanes: servir respuestas paso a paso a problemas de tipo GSM8K en `su`, utiles para construir corpus sinteticos de matematicas en ese idioma.
- Punto de partida para ajustes posteriores: al ser un adaptador LoRA ligero sobre Qwen3.5-2B, se puede fusionar o continuar el entrenamiento con nuevos pares de preferencia sin partir de cero.
- Docencia y divulgacion: ejemplo practico de pipeline completo (dataset de pares RFT, DPO con LoRA, evaluacion con `numeric_match_locale` e intervalos de Wilson) para cursos de ajuste fino.
- Validacion de pipelines de evaluacion: el scorer `numeric_match_locale` con temperatura 0.0 y 2048 tokens maximos sirve para comprobar la reproducibilidad de harness de evaluacion en entornos de investigacion.
- Prototipado de asistentes educativos en sundanes: a pesar de la precision limitada (0.2934), puede usarse en demos internas de tutoria matematica en `su` con supervision humana.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura 0.0, max tokens 2048, intervalos de Wilson al 95 %. La referencia base es el modelo base fijado evaluado en el mismo split; delta en puntos de precision.

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0.8120 [0.790, 0.832] | 1319 | 0.7908 | +2.12 | `sanggusti/gsm8k-en@7b1298ef` |
| su | Checkpoint DPO-sigmoide nativo | 0.2934 [0.269, 0.319] | 1319 | 0.2441 | +4.93 | `sanggusti/gsm8k-su@f1708e79` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. No debe inferirse del tamano del repo (3.9 GB) ni del recuento de parametros sin verificar.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se distribuye en formato `transformers` con safetensors y es compatible con endpoints (`endpoints_compatible`). No se documentan recetas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r6` | No disponible (adaptador LoRA sobre Qwen3.5-2B) | No disponible (entrenamiento a 3072) | en 0.8120; su 0.2934 | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | No disponible en la informacion | No disponible | en 0.7908; su 0.2441 (mismo split) | No disponible en la informacion | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas de otros autores de la misma categoria (modelos de ~2B ajustados para lenguas de bajos recursos).

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como tal y remite a los informes del estudio para el alcance; no esta pensado como modelo de produccion.
- Precision baja en el idioma objetivo: 0.2934 en `su` (frente a 0.8120 en ingles), lo que implica una tasa de error muy alta para uso autonomo.
- Riesgo de alucinacion: no se han publicado analisis especificos; el modelo base y el ajuste con solo 345 filas de preferencia no permiten descartarlo.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Cobertura de datos limitada: el dataset de entrenamiento tiene 345 filas y una cobertura de 0.345, lo que puede provocar sobreajuste a ese subconjunto.
- Licencia MIT: permite uso comercial, pero al ser un adaptador sobre `Qwen/Qwen3.5-2B` conviene verificar la licencia del modelo base antes de redistribuir o desplegar.
- Idiomas: la model card solo declara `su`; el comportamiento en otros idiomas distintos de `en` y `su` no esta evaluado.
- No se documentan cuantizaciones ni recetas de despliegue, por lo que el coste real de inferencia debe medirse en el entorno objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluacion en `su`: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluacion en `en`: https://huggingface.co/datasets/sanggusti/gsm8k-en
