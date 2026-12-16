# sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r5

## Resumen

`sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r5` es un checkpoint de ajuste fino supervisado (SFT) mediante LoRA sobre `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `sanggusti` como parte de un estudio de "native-preference-tuning" orientado a lenguas con pocos recursos. El modelo está especializado en la resolución de problemas aritméticos de tipo GSM8K en lengua sundanés (`su`), con un conjunto de entrenamiento de 390 filas del dataset `sanggusti/gsm8k-su-rft`.

Se trata de un artefacto de investigación más que de un modelo de producción: el autor lo etiqueta explícitamente como "research artifact" y no publica detalles sobre la composición del dataset, el proceso de filtrado ni el pipeline completo de generación de preferencias. Su relevancia radica en documentar sistemáticamente el efecto del ajuste fino con LoRA (r=16, alpha=32) sobre un modelo base de 3 mil millones de parámetros en una tarea concreta de razonamiento matemático multilingüe.

El checkpoint se distribuye en formato `safetensors` con un tamaño de repositorio de 6,5 GB, lo que sugiere que contiene los pesos completos del modelo fusionado (no solo el adaptador LoRA), aunque el autor no lo especifica de forma explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct, base) |
| Parametros totales | No disponible (el recuento no está verificado; el modelo base Llama 3.2 3B tiene ~3,2 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Llama 3.2 3B Instruct, ~128k tokens segun la documentacion oficial del base, no confirmada en la model card) |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors sin cuantizar; puede cuantizarse a posteriori con herramientas estandar) |
| Idiomas soportados | `su` (sundanés) segun la model card; el base soporta multilingue pero no se detalla |
| Licencia | MIT (segun frontmatter de la model card) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de la familia Llama 3.2 con atención causal estandar. Sobre esa base se aplicó un ajuste fino supervisado (SFT) con LoRA de rango 16 (`lora_r=16`), `lora_alpha=32`, `lora_dropout=0.05` y modulos objetivo `['down_proj', 'v_proj', 'up_proj', 'q_proj', 'gate_proj', 'o_proj', 'k_proj']` (todas las proyecciones lineales del bloque transformer). El entrenamiento se realizó durante 3 epocas con `batch_size=4`, `learning_rate=0.0002`, scheduler coseno con `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0` y `train_on_inputs=True`.

Los datos de entrenamiento provienen del dataset `sanggusti/gsm8k-su-rft` (revision `aea949aa550a4a515552406caf98c40807848b02`), con 390 filas y una cobertura declarada de 0,390. El nombre del experimento (`gsm8k-su-s01c_language_medium-llama32-3b-sft-r5`) sugiere que forma parte de una serie de configuraciones variando el idioma y el metodo; la model card menciona "native-preference-tuning study" pero no detalla el pipeline de generación de preferencias ni si hubo una fase RLHF/DPO previa o posterior. No se documenta el numero total de tokens vistos, la composición del dataset (fuentes, proporción de problemas con solución paso a paso, etc.) ni si se aplicó filtrado de calidad. La semilla del experimento es 55.

## Capacidades

- Generación de texto en sundanes (`su`) y, presumiblemente, en los idiomas del base Llama 3.2 3B Instruct (ingles, espanol, etc.), aunque la model card solo declara `su`.
- Resolución de problemas aritméticos de tipo GSM8K: el checkpoint está entrenado y evaluado especificamente en esta tarea con el scorer `numeric_match_locale`.
- Razonamiento paso a paso (chain-of-thought) implícito en el formato de entrenamiento de GSM8K, aunque no se documenta si el modelo produce explicaciones o solo la respuesta final.
- No se documenta soporte de tool calling, function calling, agentes, multi-step reasoning, visión, audio ni modo "thinking" explícito.
- Capacidades multilingües: no verificadas más allá del sundanes; el modelo base Llama 3.2 3B Instruct soporta oficialmente 8 idiomas (ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes), pero el ajuste fino puede haber degradado el rendimiento en idiomas distintos del sundanes.

## Casos de uso

- **Investigación sobre ajuste fino de bajo rango en lenguas de bajos recursos**: el checkpoint sirve como punto de comparación reproducible (semilla 55, hiperparámetros documentados) para estudiar cómo LoRA afecta el rendimiento en tareas matemáticas en sundanes. Es adecuado porque el autor publica la configuración completa y el dataset de evaluación con revisión fijada.
- **Evaluación comparativa de checkpoints de una serie**: al existir variantes `s01c_language_medium`, `s01c_language_low`, etc., este checkpoint permite medir el efecto de la configuración del estudio sobre la precisión en GSM8K-sundanes (0,3313 en la evaluación publicada).
- **Prototipado de asistentes educativos en sundanes**: para generar respuestas a problemas aritméticos escolares en sundanes, el modelo puede integrarse en un pipeline de `transformers` con decodificacion greedy (`temperature=0.0`) y `max_new_tokens=2048`, que es la configuración usada en la evaluación.
- **Generación de datos sinteticos para aumentación**: el checkpoint puede usarse para producir soluciones candidatas a problemas GSM8K en sundanes que luego se filtran con un verificador numérico, aprovechando el scorer `numeric_match_locale`.
- **Validación de pipelines de evaluación multilingüe**: el modelo y su conjunto de evaluación (`sanggusti/gsm8k-su@f1708e79`, 1319 ejemplos) permiten probar infraestructura de scoring numérico con locales no latinos.
- **Línea base para experimentos de preferencias nativas**: dado que el estudio se llama "native-preference-tuning", este checkpoint SFT puede actuar como referencia contra la que comparar variantes con RLHF/DPO en el mismo idioma y tarea.
- **Demostración de que el ajuste LoRA sobre un modelo de 3B es viable en hardware de consumo**: el tamaño del repo (6,5 GB) y el rango LoRA (16) indican que el entrenamiento pudo ejecutarse en una GPU consumer de 24 GB (p. ej., RTX 4090) con cuantizacion o gradient checkpointing, aunque el autor no lo confirma.

## Benchmarks y rendimiento

| Eval | Condición | Accuracy | n | Base | Delta | Datos de eval |
|---|---|---|---|---|---|---|
| su | native, contrast base | 0,3313 [0,306; 0,357] (Wilson 95%) | 1319 | no disponible (`?`) | no disponible (`?`) | `sanggusti/gsm8k-su@f1708e79` |

El scorer utilizado es `numeric_match_locale` con decodificacion a `temperature=0.0` y `max_tokens=2048`. La model card no reporta el valor del modelo base en la misma partición (aparece como `?`), por lo que no es posible calcular la mejora atribuible al ajuste fino. Tampoco se publican resultados en MMLU, HumanEval, GSM8K en ingles u otros benchmarks.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la información proporcionada. Como referencia del modelo base Llama 3.2 3B (3,2 mil millones de parámetros), en `bfloat16` se requieren aproximadamente 6-7 GB de VRAM para los pesos, más overhead de activaciones y KV cache; en cuantizacion 4-bit (GGUF Q4_K_M) bajaría a unos 2-3 GB.
- **GPU recomendadas**: no disponibles en la información proporcionada. Por tamaño del base, cabría en GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4090, y en GPUs de datacenter como A10, L4, A100 o H100.
- **Cabe en consumer GPU**: presumiblemente sí, dado el tamaño del base (3B) y el tamaño del repo (6,5 GB en safetensors, probablemente `bf16` o `fp16`). No confirmado por el autor.
- **Opciones de despliegue**: el repo usa `transformers` y `safetensors`; puede desplegarse con `transformers`, vLLM, TGI o convertirse a GGUF para llama.cpp/Ollama, aunque no se documenta ninguna de estas rutas.
- **Latencia y throughput estimados**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K-su | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r5` | ~3B (base) | no disponible | 0,3313 (n=1319) | MIT | Hugging Face (102 descargas, 0 likes) |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | ~3,2B | 128k (oficial) | no disponible en la model card | Llama 3.2 Community License | Hugging Face (gated) |
| Otros checkpoints de la serie `sanggusti/gsm8k-su-*` | ~3B | no disponible | no disponible | MIT (segun convencion de la serie) | Hugging Face |
| `sanggusti/gsm8k-su-rft` (dataset) | no aplica | no aplica | no aplica | no disponible | Hugging Face |

No se han identificado en la información proporcionada otros modelos comparables de ajuste fino en sundanes para GSM8K. La comparación con el base es la más directa, pero el delta de rendimiento no se publica.

## Limitaciones y advertencias

- **Artefacto de investigación**: el autor lo declara explícitamente ("Research artifact; see the study reports for scope"). No está pensado para uso en producción sin validación adicional.
- **Riesgo de alucinación**: como todo modelo de 3B ajustado con SFT sobre 390 ejemplos, la precisión en GSM8K-sundanes es moderada (0,3313 con intervalo de confianza Wilson del 95% [0,306; 0,357]), lo que implica que aproximadamente dos de cada tres problemas se responden incorrectamente.
- **Sesgos conocidos**: no documentados. El ajuste sobre un dataset pequeño y de una sola tarea puede inducir sobreajuste al formato de GSM8K y degradar capacidades generales del base.
- **Limitaciones de contexto e idioma**: la model card solo declara `su`; no se verifica el rendimiento en otros idiomas ni se documenta la longitud de contexto efectiva tras el ajuste.
- **Restricciones de licencia**: el frontmatter declara MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` está sujeto a la Llama 3.2 Community License, que impone condiciones adicionales (atribución, política de uso aceptable, umbral de 700 millones de usuarios mensuales para licencia comercial separada). El uso comercial debe verificar el cumplimiento de ambas licencias.
- **Datos de entrenamiento no verificables**: el dataset `sanggusti/gsm8k-su-rft` tiene solo 390 filas y una cobertura declarada de 0,390; no se documenta la procedencia de las traducciones al sundanes ni si hubo revisión humana.
- **Ausencia de evaluación del base**: el delta respecto al modelo base no se publica (`?`), por lo que no es posible saber si el ajuste mejora o degrada el rendimiento.
- **Formato de pesos**: el repo pesa 6,5 GB, lo que sugiere pesos completos fusionados; no se incluye el adaptador LoRA por separado ni se documenta el proceso de fusión.
- **Metadatos incompletos**: el pipeline de Hugging Face lista `text-generation`, pero no se especifica la plantilla de chat ni el tokenizer usado; la model card no incluye ejemplos de uso.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r5
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-su (revision `f1708e79`)
- Repositorio del estudio (referenciado en la model card, no verificado): `configs/series/s01c_language_medium.yaml`, `data/dataset_revisions.json`, `docs/experiments.md` sección 3 (rutas relativas al repositorio del autor; no se proporciona URL directa)
