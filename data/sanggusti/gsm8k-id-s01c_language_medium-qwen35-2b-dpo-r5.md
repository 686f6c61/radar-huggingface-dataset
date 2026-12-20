# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r5

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r5` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) derivado del modelo base `Qwen/Qwen3.5-2B`. Lo publica el usuario `sanggusti` como parte de un estudio de ajuste fino de preferencias nativo denominado `s01c_language_medium`, orientado a mejorar el razonamiento matematico en indonesio sobre el conjunto de datos `sanggusti/gsm8k-id-rft-pairs` (388 filas, revision `8452b953`).

El modelo se distribuye como adaptador LoRA fusionado o entrenado sobre el base, con rango `lora_r=16`, `lora_alpha=32` y modulos lineales completos, lo que explica que el repositorio ocupe 3,9 GB pese a partir de un modelo de 2B. Su relevancia radica en que documenta una mejora medida de +3,71 puntos de exactitud en indonesio (de 0,6619 a 0,6990) y +1,52 puntos en ingles (de 0,7908 a 0,8059) frente al base evaluado en el mismo split, con licencia MIT y etiquetado como artefacto de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (`qwen3_5_text`), no especificada en detalle en la model card |
| Parametros totales | No disponible (el modelo base es `Qwen/Qwen3.5-2B`; el recuento del checkpoint no esta verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; `max_length` de entrenamiento = 3072 tokens |
| Tipos de cuantizacion | No disponible (solo safetensors en el repo) |
| Idiomas soportados | Indonesio (`id`) segun la model card; evaluado tambien en ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B` y se ajusta mediante DPO con perdida sigmoide (`loss_types: ['sigmoid']`, `beta: 0.1`) sobre el dataset `sanggusti/gsm8k-id-rft-pairs` (388 filas, cobertura 0,388). El ajuste emplea LoRA con `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y modulos objetivo que cubren todas las proyecciones lineales del transformer (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`), lo que sugiere que la arquitectura del base incluye proyecciones de estado tipo SSM o hibridas ademas de atencion estandar.

Hiperparametros de entrenamiento: `learning_rate=5e-06`, `batch_size=4` con `per_device_batch_size=1` y `gradient_accumulation_steps=4`, 3 epocas, scheduler coseno con `scheduler_num_cycles=0.5`, `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0`, `train_on_inputs=True`, `truncation_mode=keep_end` y semilla 55. No se documenta en la informacion disponible el numero de tokens de entrenamiento del modelo base ni si este empleo RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Generacion de texto conversacional en indonesio (`id`) e ingles (`en`), con etiquetado `conversational`.
- Razonamiento matematico de tipo GSM8K: resolucion de problemas aritmeticos de varios pasos, evaluada con el scorer `numeric_match_locale`.
- Ajuste por preferencias para alinear respuestas con pares de preferencia generados por RFT.
- Capacidad de ejecucion en pipelines `transformers` (`text-generation`, `endpoints_compatible`).
- No se documentan capacidades de vision, audio, tool calling, function calling ni modo de razonamiento explicito en la informacion disponible.
- Capacidades multilingues limitadas: la model card declara solo `id` en el campo `language`, aunque se reporta evaluacion de regresion en ingles.

## Casos de uso

- Evaluacion de tecnicas de DPO en entornos de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 55, configuracion `s01c_language_medium`) para medir el efecto de la perdida sigmoide sobre un base de 2B.
- Investigacion sobre razonamiento matematico en indonesio: permite reproducir la evaluacion `numeric_match_locale` sobre `sanggusti/gsm8k-id@4123fdb5` y analizar la ganancia de +3,71 puntos frente al base.
- Generacion de respuestas matematicas en aplicaciones educativas en indonesio: el modelo puede resolver problemas aritmeticos de primaria y secundaria con una ventana de hasta 3072 tokens, suficiente para enunciados y cadenas de razonamiento moderadas.
- Prototipado de tutores conversacionales en indonesio: el formato conversacional y la licencia MIT permiten integrarlo en demos y pruebas de concepto sin restricciones comerciales.
- Estudio de regresion multilingue: el modelo mantiene y mejora ligeramente el rendimiento en ingles (+1,52 puntos), lo que permite usarlo como base para analizar el equilibrio entre idiomas tras el ajuste.
- Generacion de datos sinteticos de preferencia: al estar entrenado sobre pares RFT, puede emplearse para generar candidatos en pipelines de destilacion o aumento de datos en indonesio.
- Despliegue en entornos con recursos limitados: al derivar de un modelo de 2B, es viable ejecutarlo en GPU de consumo para inferencia de investigacion, aunque no se publican cifras de latencia.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura de decodificacion 0.0, `max_tokens=2048` e intervalos de Wilson al 95 %. La referencia base es el modelo fijado evaluado en el mismo split; el delta es la diferencia en puntos de exactitud.

| Eval | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,8059 [0,784; 0,826] | 1319 | 0,7908 | +1,52 | `sanggusti/gsm8k-en@7b1298ef` |
| id | Checkpoint DPO-sigmoide nativo | 0,6990 [0,674; 0,723] | 1319 | 0,6619 | +3,71 | `sanggusti/gsm8k-id@4123fdb5` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base es de 2B parametros y el repositorio ocupa 3,9 GB en safetensors; una estimacion razonable en fp16 seria de unos 4-5 GB de pesos, pero el recuento de parametros del checkpoint no esta verificado y no se debe inferir VRAM a partir del tamano del repo.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del base (2B), cabria esperar viabilidad en GPU de consumo tipo RTX 3060/4070/4090, pero no hay datos confirmados.
- Cabe en GPU de consumo: no confirmado; no hay datos de cuantizacion publicados.
- Opciones de despliegue: `transformers` (libreria declarada), con compatibilidad de endpoints (`endpoints_compatible`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K-id | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r5` | Base 2B (checkpoint no verificado) | No disponible (entrenamiento 3072) | 0,6990 (id), 0,8059 (en) | MIT | Hugging Face, 88 descargas |
| `Qwen/Qwen3.5-2B` (base) | 2B | No disponible | 0,6619 (id), 0,7908 (en) | No disponible en esta ficha | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | Base 2B | No disponible | No disponible | MIT (presumible) | No disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo etiqueta como `research artifact` y remite a los informes del estudio para conocer su alcance; no esta pensado como modelo de produccion.
- Dataset de entrenamiento muy pequeno: 388 filas con cobertura 0,388, lo que limita la generalizacion fuera de GSM8K en indonesio.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad ni de tasas de alucinacion; el ajuste DPO sobre un dataset de matematicas puede degradar otras capacidades no evaluadas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de idioma: la model card solo declara `id`; el rendimiento en otros idiomas distintos de indonesio e ingles no esta evaluado.
- Restricciones de licencia: MIT, permisiva para uso comercial, aunque el modelo base `Qwen/Qwen3.5-2B` puede tener condiciones propias que deben verificarse antes de un uso comercial.
- Caveats para produccion: no hay datos de cuantizacion, latencia, throughput ni soporte de tool calling; el recuento de parametros del checkpoint no esta verificado y el tamano del repo (3,9 GB) no debe usarse para inferir VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluacion en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Resultado de busqueda web no relacionado con el modelo (blog sobre Facebook Groups): https://simplified.com/blog/social-media/facebook-groups-for-business
