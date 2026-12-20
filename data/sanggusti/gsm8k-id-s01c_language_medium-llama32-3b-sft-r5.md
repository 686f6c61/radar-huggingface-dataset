# sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r5

## Resumen

`gsm8k-id-s01c_language_medium-llama32-3b-sft-r5` es un checkpoint experimental de ajuste fino publicado por el usuario `sanggusti` sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`. Se trata de un adaptador LoRA entrenado con la técnica RFT-SFT (rejection fine-tuning seguido de supervised fine-tuning) sobre el conjunto de datos `sanggusti/gsm8k-id-rft`, orientado a razonamiento matemático en indonesio (`id`) como caso de estudio de lenguas de bajos recursos.

El modelo forma parte de un estudio más amplio denominado `s01c_language_medium`, con semilla 55, y no pretende ser un modelo de propósito general, sino un artefacto de investigación para comparar métodos de ajuste de preferencias en entornos con pocos datos (807 filas de entrenamiento). Su relevancia radica en que documenta de forma reproducible hiperparámetros, datos y resultados de evaluación de un pipeline LoRA sobre un modelo de 3B, lo que permite analizar el impacto de RFT-SFT en un dominio concreto.

Al estar construido sobre Llama-3.2-3B-Instruct, hereda la arquitectura transformer decoder-only del modelo base, aunque el repositorio no publica especificaciones propias de arquitectura ni de contexto más allá de las del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | No disponible (adaptador LoRA sobre un modelo base de 3B; el repo ocupa 6,5 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Indonesio (`id`) segun la model card; el resto no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA del modelo base `meta-llama/Llama-3.2-3B-Instruct`. El adaptador se entrena con la técnica RFT-SFT (rejection fine-tuning combinada con supervised fine-tuning) sobre el dataset `sanggusti/gsm8k-id-rft` (revisión `d5054faddb3ab733e15efc48a6542b4ed86cec1a`), que contiene 807 filas con una cobertura de 0,807. El idioma de entrenamiento es indonesio.

Los hiperparámetros registrados son: `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`, módulos lineales objetivo `['k_proj', 'gate_proj', 'v_proj', 'down_proj', 'q_proj', 'o_proj', 'up_proj']`, `batch_size=4`, `learning_rate=0.0002`, `lr_scheduler_type=cosine` con `min_lr_ratio=0.0` y `scheduler_num_cycles=0.5`, `n_epochs=3`, `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0` y `train_on_inputs=True`. No se documenta en la información disponible el número total de tokens de entrenamiento, la composición del dataset ni si hubo etapas adicionales de RLHF o DPO más allá del propio RFT.

## Capacidades

- Generación de texto en indonesio orientada a razonamiento matemático y resolución de problemas tipo GSM8K.
- Razonamiento multi-paso derivado de la naturaleza del dataset de entrenamiento (`gsm8k-id-rft`).
- Conversación multi-turno heredada del modelo base `Llama-3.2-3B-Instruct`.
- Soporte de tool calling y function calling: no documentado en la información disponible (depende de las capacidades del modelo base).
- Capacidades de agentes y razonamiento multi-paso: no documentado específicamente para este checkpoint.
- Capacidades multilingües: la model card declara únicamente `id` (indonesio); no se documenta soporte explícito de otros idiomas.
- Modo thinking: no disponible.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Evaluación de métodos de ajuste de preferencias en lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible dentro del estudio `s01c_language_medium` para medir el efecto de RFT-SFT con LoRA sobre 807 filas de datos en indonesio.
- Investigación en razonamiento matemático en indonesio: permite reproducir y analizar el resultado de 0,6687 de precisión en `numeric_match_locale` sobre `sanggusti/gsm8k-id@4123fdb5` y compararlo con otras configuraciones del mismo estudio.
- Línea base para experimentos de ajuste con LoRA: los hiperparámetros completos publicados (`lora_r=16`, `lora_alpha=32`, módulos objetivo, scheduler cosine) permiten replicar el entrenamiento en otros dominios o idiomas.
- Generación de explicaciones paso a paso en indonesio para problemas aritméticos de nivel escolar, aprovechando el formato de las respuestas de GSM8K.
- Estudio de transferencia entre idiomas: al partir de un modelo base entrenado mayoritariamente en inglés y ajustarse en indonesio, el checkpoint es útil para analizar hasta qué punto el ajuste LoRA preserva o degrada capacidades previas.
- Prototipado académico de asistentes conversacionales en indonesio con requisitos de trazabilidad experimental, dado que el repositorio documenta linaje, semilla y revisiones de datos.

## Benchmarks y rendimiento

La model card reporta una única evaluación con el scorer `numeric_match_locale` (métrica principal), decodificación con temperatura 0,0 y máximo de 2048 tokens. Los intervalos son Wilson al 95 %. No hay referencia del modelo base disponible en la matriz de evaluación.

| Eval | Condicion | Accuracy | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| id | native, contrast base | 0,6687 [0,643; 0,694] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-id@4123fdb5` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K en otros idiomas, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Al estar construido sobre Llama-3.2-3B-Instruct, el requisito vendrá determinado por el modelo base y la cuantización elegida, pero no se publican cifras concretas para este checkpoint.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no documentada explícitamente; depende del modelo base y de la cuantización aplicada.
- Opciones de despliegue: el repositorio declara compatibilidad con `transformers`, `text-generation-inference` y `endpoints_compatible`. No se mencionan `vLLM`, `llama.cpp` ni `Ollama`.
- Latencia y throughput estimados: no disponibles.
- Tamaño del repositorio: 6,5 GB, lo que incluye los pesos del adaptador y artefactos asociados.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El checkpoint pertenece a una serie interna del autor (`s01c_language_medium`) con configuraciones alternativas que no se detallan en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r5` | Adaptador LoRA sobre base de 3B | No disponible | 0,6687 en `numeric_match_locale` (id) | MIT | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como `Research artifact` y remite a los informes del estudio para conocer su alcance; no está pensado para uso en producción.
- Sesgos conocidos: no documentados en la información disponible; al heredar el modelo base Llama-3.2-3B-Instruct, arrastra los sesgos de este.
- Riesgo de alucinación: no cuantificado; el ajuste sobre un dataset pequeño (807 filas) puede incrementar el sobreajuste al dominio de GSM8K en indonesio.
- Limitaciones de contexto e idioma: la model card solo declara indonesio (`id`); no se documenta el comportamiento en otros idiomas ni la longitud de contexto efectiva tras el ajuste.
- Restricciones de licencia: el repositorio declara licencia MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` tiene su propia licencia de comunidad de Llama, cuyos términos deben respetarse al usar el modelo derivado.
- Ausencia de referencia del modelo base: la evaluación no incluye el rendimiento del base (`?` en la tabla), por lo que no es posible atribuir la mejora al ajuste LoRA.
- Datos de evaluación limitados: solo se reporta una métrica (`numeric_match_locale`) sobre un único conjunto (`sanggusti/gsm8k-id`), sin benchmarks adicionales que validen capacidades generales.
- Tamaño del repositorio (6,5 GB) superior al esperado para un adaptador LoRA puro sobre un modelo de 3B, lo que sugiere que puede incluir artefactos adicionales; conviene revisar los archivos antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r5
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-id (revisión `4123fdb5`)
