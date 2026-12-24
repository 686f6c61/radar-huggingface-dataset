# sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r1

## Resumen

`gsm8k-su-s01c_language_medium-llama32-3b-sft-r1` es un checkpoint de ajuste fino con LoRA sobre `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `sanggusti` como parte de un estudio de preference tuning nativo (configuración `s01c_language_medium`, semilla 11). El objetivo declarado es mejorar el razonamiento aritmético en GSM8K para el idioma `su` (sundanés, etiquetado por el autor como parte de las lenguas indonesias de bajos recursos), mediante RFT-SFT con datos específicos del dominio.

El modelo se distribuye como un adaptador LoRA en formato safetensors, listo para `transformers` y compatible con text-generation-inference y endpoints. El entrenamiento empleó 390 filas del dataset `sanggusti/gsm8k-su-rft` durante 3 épocas (cobertura 0,390 del total). La evaluación principal reportada alcanza una precisión de 0,3161 (intervalo de Wilson del 95 %: 0,292-0,342) sobre 1319 ejemplos del banco de evaluación `sanggusti/gsm8k-su`.

Su relevancia ahora es limitada pero clara: se trata de un artefacto de investigación reproducible y trazable (con ledger de experimentos, pines de revisión de datos y semillas) que permite estudiar si el ajuste fino de preferencias mejora el razonamiento numérico en una lengua con pocos recursos, y compararlo con otras configuraciones de la misma serie. No es un modelo de propósito general ni una versión de producción de Llama 3.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama 3.2 (adaptador LoRA sobre `meta-llama/Llama-3.2-3B-Instruct`) |
| Parametros totales | no confirmado en la informacion proporcionada (el recuento aparece sin verificar y no debe inferirse) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base, sin confirmar) |
| Tipos de cuantizacion | no disponible (solo se ofrecen pesos safetensors del adaptador; no se anuncian GGUF ni cuantizaciones) |
| Idiomas soportados | `su` declarado en la model card; la metadato de idiomas de la ficha de Hugging Face figura como no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA; repo de 6,5 GB) |

Hiperparámetros de entrenamiento: `lora_r = 16`, `lora_alpha = 32`, `lora_dropout = 0.05`, módulos `k_proj`, `up_proj`, `gate_proj`, `down_proj`, `q_proj`, `v_proj`, `o_proj` (all-linear), `batch_size = 4`, `learning_rate = 0,0002`, scheduler coseno con `scheduler_num_cycles = 0.5`, `warmup_ratio = 0.03`, `max_grad_norm = 1.0`, `weight_decay = 0.0`, `n_epochs = 3`, `train_on_inputs = True`.

## Arquitectura y entrenamiento

El adaptador se monta sobre un modelo base de 3B de la familia Llama 3.2 Instruct, de arquitectura transformer densa con atención causal estándar; la técnica aplicada es un ajuste fino supervisado (SFT) enmarcado en el método "RFT-SFT" (preference tuning nativo) del estudio del autor. Todas las matrices lineales de atención y MLP (`q/k/v/o_proj` y `gate/up/down_proj`) son objetivo del LoRA, con rango 16 y `lora_alpha` 32.

Los datos provienen de `sanggusti/gsm8k-su-rft` en la revisión `aea949aa550a4a515552406caf98c40807848b02`, con 390 filas (cobertura 0,390). Se entrenó durante 3 épocas con LR inicial de 2e-4, scheduler coseno y `train_on_inputs` activado. No se mencionan RLHF, DPO ni decodificación especulativa en la información disponible. La evaluación utiliza el scorer `numeric_match_locale` con temperatura de decodificación 0,0 y un máximo de 2048 tokens, con intervalos de Wilson al 95 %. La model card advierte de que no hay referencia del modelo base dentro de la matriz de evaluación (`dev evals outside the matrix`).

## Capacidades

- Generación de texto conversacional en formato instruct, heredada del base Llama 3.2 3B Instruct.
- Razonamiento aritmético de problemas de palabras tipo GSM8K en el idioma `su`.
- Producción de respuestas numéricas finales evaluables con un scorer de coincidencia numérica sensible a la configuración regional.
- Generación de cadena de razonamiento en la respuesta (el scoring con `max_tokens = 2048` sugiere uso de respuestas explicadas), sin confirmación de un modo de pensamiento explícito ni de etiquetas think.
- Soporte multilingüe: no disponible/limitado; el entrenamiento se centra en `su` y la model card solo declara ese idioma.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente, vision o audio: no disponibles.
- Compatibilidad con `transformers`, text-generation-inference y endpoints.

## Casos de uso

- Investigación en razonamiento matemático multilingüe: reproducir la evaluación sobre `sanggusti/gsm8k-su` con el scorer `numeric_match_locale` y comparar contra la referencia del base, para medir el efecto real del RFT-SFT en lenguas de bajos recursos.
- Evaluación comparativa de técnicas de preference tuning: usar el checkpoint como punto de la serie `s01c_language_medium` y contrastarlo con otras configuraciones y semillas usando el ledger `docs/experiments.md`.
- Desarrollo de datasets sintéticos: generar razonamientos en `su` para problemas aritméticos y filtrarlos con verificación numérica, como paso previo a la ampliación del corpus `gsm8k-su-rft`.
- Educación y tutoría aritmética en sundanés: servir un asistente que resuelva problemas de primaria con explicación paso a paso, siempre con verificación numérica del resultado final.
- Prototipado de asistentes locales en lenguas minoritarias: desplegar con `transformers` o TGI sobre una GPU modesta para validar la calidad del idioma antes de invertir en un ajuste más grande.
- Estudio de calibración y fiabilidad: analizar cómo varía la precisión con el intervalo de Wilson reportado y con distintos prompts, para decidir si el adaptador es apto como componente de un pipeline de evaluación.
- Base para un ajuste adicional: partir del adaptador y añadir datos de otros dominios (por ejemplo, aritmética de varios pasos) manteniendo la licencia MIT del checkpoint.

## Benchmarks y rendimiento

| Eval | Condicion | Exactitud (accuracy) | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| su | nativo, contraste con base | 0,3161 [0,292, 0,342] (Wilson 95 %) | 1319 | no disponible en la matriz | no disponible en la matriz | `sanggusti/gsm8k-su@f1708e79` |

Scorer: `numeric_match_locale`; decodificación temperatura 0,0; `max_tokens` 2048. No se publican otras métricas (MMLU, HumanEval, GSM8K en inglés) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El repositorio ocupa 6,5 GB, pero el tamaño de los pesos y de la cuantización no se ha verificado y no debe deducirse del recuento de parámetros ni del tamaño del repo.
- GPU recomendadas: no disponible; depende del modelo base y de la cuantización elegida, no especificados.
- Cabida en GPU de consumo: no disponible en la información proporcionada.
- Despliegue: `transformers` (librería declarada), text-generation-inference y endpoints (`text-generation-inference`, `endpoints_compatible` están en los tags). No se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Relación | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `meta-llama/Llama-3.2-3B-Instruct` | Modelo base | no especificado en la información disponible | no disponible | no disponible en la información proporcionada | licencia de Llama 3.2 (no MIT) | Hugging Face |
| `sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r1` | Este modelo | no confirmado | no disponible | 0,3161 en GSM8K-`su` (n=1319) | MIT | Hugging Face |

No se han identificado en la información disponible otros modelos comparables de la misma serie `s01c_language_medium` ni de la misma tarea (`gsm8k-su`). Para comparar con el base sería necesario ejecutar las evaluaciones de desarrollo fuera de la matriz, tal como señala la propia model card.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card indica "Research artifact; see the study reports for scope"; no está pensado para producción.
- Rendimiento modesto: 0,3161 de exactitud sobre 1319 ejemplos, con un intervalo de Wilson del 95 % que va de 0,292 a 0,342; un tercio de acierto implica dos de cada tres respuestas incorrectas.
- Ausencia de referencia del modelo base en la evaluación: no se puede atribuir la mejora o el empeoramiento al ajuste sin medir el base en las mismas condiciones.
- Sin resultados de benchmarks en inglés ni en otros dominios; el alcance real de capacidad está sin verificar fuera de GSM8K-`su`.
- Riesgo de alucinación: como cualquier modelo de 3B ajustado sobre 390 filas, la generalización es frágil y los pasos intermedios del razonamiento pueden ser incoherentes aunque el número final sea correcto.
- Sesgos: los datos provienen de una fuente única (GSM8K traducido/adaptado a `su`), con posible sesgo de dominio (aritmética de primaria) y de registro lingüístico; la cobertura de 0,390 indica que el 61 % del dataset no se usó.
- Licencia del base: el checkpoint se marca MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` tiene su propia licencia de Llama; conviene verificar los términos aplicables antes de uso comercial.
- Idiomas: solo `su` está declarado; el comportamiento en castellano u otras lenguas no está evaluado.
- Metadatos incompletos: longitud de contexto, parámetros verificados, cuantizaciones y rendimiento en hardware no se han publicado.
- Las etiquetas de razonamiento explícitas (tipo think) no se confirman en la información disponible; no asumir un modo de pensamiento separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Repositorio del estudio, papers, blogs y demos: no disponibles en la información proporcionada.
