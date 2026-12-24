# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r8

## Resumen

El modelo `gsm8k-su-s01c_language_medium-qwen35-2b-kto-r8` es un adapter LoRA derivado del modelo base Qwen/Qwen3.5-2B, entrenado mediante KTO (Kahneman-Tversky Optimization) sobre el dataset `sanggusti/gsm8k-su-rft-pairs`. Lo publica el usuario sanggusti dentro de un estudio de preference tuning nativo de bajo coste experimental (`s01c_language_medium`, seed 88), con el objetivo de mejorar el razonamiento aritmetico en un idioma de bajos recursos (`su`, indonesio) sin degradar el rendimiento en ingles.

El checkpoint cierra una brecha notable en tarea `su`: parte de una base de 0.2441 de accuracy y alcanza 0.3290 (+8.49 puntos) medido con un scorer de `numeric_match_locale`. En paralelo mejora ligeramente el rendimiento en ingles (+2.35 puntos, hasta 0.8143), lo que sugiere que el ajuste no penaliza la capacidad multilingue del modelo base. Es un artefacto d e investigacion publicado en Hugging Face con licencia MIT, etiquetas de region US y compatibilidad con endpoints, orientado a reproducir configuraciones de tuning.

Problema que resuelve: mejorar el razonamiento matematico multilingue de un modelo de 2B en un idioma de bajos recursos usando solo 345 pares de entrenamiento. Su relevancia ahora radica en que documenta de forma transparente hiperparametros, revisiones del dataset y evaluaciones con intervalos de confianza, lo que lo convierte en un punto de partida reproducible para trabajos de preference tuning en idiomas poco representados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adapter LoRA sobre Qwen/Qwen3.5-2B, tipo `qwen3_5_text`); configuracion completa del backbone no disponible en la model card |
| Parametros totales | No disponible (tamano de pesos no verificado; no se debe inferir a partir del recuento de parametros) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 3072 (max_length de entrenamiento; contexto nativo del backbone no disponible) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `su` (idioma de entrenamiento); regresion evaluada tambien en `en` |
| Licencia | MIT |
| Formato de pesos | safetensors (compatible con transformers) |

## Arquitectura y entrenamiento

El modelo es un adapter LoRA sobre Qwen/Qwen3.5-2B, un modelo de lenguaje de tipo `qwen3_5_text` con 2 mil millones de parametros y pipeline de generacion de texto. El adapter se entreno con el metodo KTO con `beta=0.1`, `loss_type=kto` y un rank LoRA de `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y dimensiones lineales completas. Los modulos objetivo incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y los proyectores internos del backbone (`in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`, `out_proj`), lo que indica una adaptacion que cubre tanto capas de atencion como proyecciones internas del bloque.

Los datos consisten en 345 filas extraidas de la revision `3dd765e0105497c49c4352713cac1dffc24f576e` de `sanggusti/gsm8k-su-rft-pairs`, un dataset de pares de preferencia para razonamiento aritmetico en indonesio. El entrenamiento usa `batch_size=4`, `gradient_accumulation_steps=2`, `per_device_batch_size=2`, `learning_rate=5e-06`, `lr_scheduler_type=cosine` con `min_lr_ratio=0.0`, `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0`, `n_epochs=3`, `scheduler_num_cycles=0.5` y `train_on_inputs=True`. No se indica si el backbone base fue congelado en su totalidad; la model card indica que el estudio es un artefacto de investigacion.

La evaluacion se realizo con el scorer `numeric_match_locale` y decodificacion greedy (`temperature=0.0`, `max_tokens=2048`), con intervalos de confianza Wilson al 95% y comparacion contra la base fijada evaluada en el mismo split.

## Capacidades

- Generacion de texto en indonesio (`su`) y respuesta multilingue con regresion positiva en ingles.
- Razonamiento aritmetico y resolucion de problemas de matematicas estilo GSM8K (awaiting numeros de accuracy mas abajo).
- Formato conversacional (`conversational`) y generacion de texto via transformers.
- Compatibilidad con endpoints (`endpoints_compatible`) y uso como adapter aplicado sobre el modelo base Qwen/Qwen3.5-2B.
- Mejora de preferencias mediante KTO (objetivo de utilidad Kahneman-Tversky) aplicada a la usabilidad y calidad de las respuestas.
- No se documenta soporte de tool calling, function calling, agentes o capacidades multimodales.
- No se documenta modo de razonamiento extendido (`thinking`) ni manejo especial de etiquetas think.

## Casos de uso

- Evaluacion de preference tuning en idiomas de bajos recursos: el adapter se puede aplicar sobre Qwen/Qwen3.5-2B para medir sistematicamente el efecto de KTO en la accuracy de GSM8K en `su` frente a la base, replicando el protocolo `numeric_match_locale` con intervalos Wilson.
- Pipeline de investigacion reproducible: dado que la model card documenta hiperparametros, revisiones del dataset y configuracion de serie (`configs/series/s01c_language_medium.yaml`), sirve como punto de partida para estudios comparativos sobre metodos (KTO, DPO, RFT) en el mismo tamano.
- Tutor de matematicas en indonesio de bajo coste: desplegado sobre el backbone de 2B como adapter, puede generar pasos de resolucion aritmetica en `su` para entornos con recursos computacionales limitados o ejecucion local.
- Generacion asistida de soluciones para bancos de problemas escolares: el modelo puede redactar respuestas numericas explicadas dado un enunciado, aprovechando la ventana de entrenamiento de 3072 tokens para problemas largos.
- Benchmark local de adaptadores LoRA: por su compatibilidad con transformers y safetensors, se puede cargar en servicios de evaluacion o gateways de inferencia para comparativas de adapters sobre el mismo backbone.
- Deteccion de regresiones multilingues: dado que se mide accuracy en `en` con delta positivo, se puede usar como caso control en pipelines que vigilan el olvido catastrofico al ajustar adapters en idiomas de bajos recursos.
- Fine-tuning de comparacion con pares de preferencia: el adapter es util para estudiar la sensibilidad de KTO a `beta=0.1`, `lora_r=16` y 345 filas de datos, permitiendo ablation facil sin reentrenar el backbone.

## Benchmarks y rendimiento

| Eval | Condicion | Accuracy | n | Base | Delta | Datos de evaluacion |
|---|---|---:|---:|---:|---:|---|
| en | Regresion en ingles, KTO checkpoint | 0.8143 [0.792, 0.834] | 1319 | 0.7908 | +2.35 | `sanggusti/gsm8k-en@675872dd` |
| su | KTO nativo | 0.3290 [0.304, 0.355] | 1319 | 0.2441 | +8.49 | `sanggusti/gsm8k-su@f1708e79` |

Scorer `numeric_match_locale`, decodificacion `temperature=0.0` y `max_tokens=2048`. Intervalos Wilson al 95%.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explicitamente en la informacion proporcionada; no se debe inferir del recuento de parametros.
- GPU recomendadas: no disponibles; el modelo se sirve via transformers y es compatible con endpoints.
- Cabe en GPU de consumo: no confirmado; depende del backbone Qwen/Qwen3.5-2B y del formato de carga.
- Opciones de despliegue soportadas: transformers (biblioteca indicada), safetensors; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI aunque el tag `endpoints_compatible` sugiere despliegue gestionado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy su | Accuracy en | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Qwen/Qwen3.5-2B (base) | 2B (segun model card del base) | No disponible | 0.2441 | 0.7908 | No disponible en la informacion | Hugging Face (base) |
| Este checkpoint (KTO LoRA r8) | No disponible | 3072 (entrenamiento) | 0.3290 | 0.8143 | MIT | Hugging Face |
| Otros tuneos del estudio s01c | No disponible | No disponible | No disponible | No disponible | MIT | No disponibles en la informacion |

No se han encontrado en la informacion proporcionada otros modelos comparables de la misma serie (por ejemplo, variantes con otros ranks o metodos) con datos publicados.

## Limitaciones y advertencias

- Accuracy limita en el idioma nativo: 0.3290 (IC 95% [0.304, 0.355]) en `su`, muy inferior al rendimiento en ingles (0.8143); no debe emplearse en produccion donde se exija correccion aritmetica alta en indonesio.
- Entrenado con solo 345 pares (cobertura 0.345 respecto al dataset completo), lo que limita la generalizacion fuera de la distribucion de GSM8K en `su`.
- Modelo de investigacion (research artifact): la model card remite a los informes del estudio para el alcance; no hay garantias de robustez en produccion.
- Riesgo de alucinacion y de errores de calculo: el entrenamiento con KTO no garantiza consistencia aritmetica ni verificacion de resultados.
- Sesgos: no se reportan auditorias de sesgo; la model card no documenta contramedidas adicionales.
- Idiomas: solo `su` esta documentado; no hay evidencia de generalizacion a otros idiomas indonesios aunque la etiqueta `indonesian-languages` este presente.
- Licencia MIT: permite uso comercial, pero el backbone base Qwen/Qwen3.5-2B tiene su propia licencia; hay que verificar ambas antes de produccion.
- Compatibilidad: aunque la model card indica `transformers`, se recomienda fijar versiones del backbone y del adapter, dado que la arquitectura `qwen3_5_text` puede no estar disponible en versiones antiguas.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluacion en `su`: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluacion en `en`: https://huggingface.co/datasets/sanggusti/gsm8k-en
