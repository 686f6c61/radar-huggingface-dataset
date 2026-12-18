# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r3

## Resumen

`sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r3` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimisation) sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como parte de un estudio de preference tuning nativo para lenguas de bajos recursos. El objetivo concreto es mejorar el rendimiento en razonamiento aritmetico (GSM8K) en banjar (`bjn`), una lengua regional de Indonesia, sin degradar el rendimiento en ingles.

El modelo se entrena con LoRA (rango 16, alpha 32, todos los modulos lineales) sobre 422 pares de preferencia del dataset `sanggusti/gsm8k-bjn-rft-pairs`, con una longitud maxima de 3072 tokens y 3 epocas. El checkpoint reporta una mejora de +6,82 puntos de exactitud en `bjn` (0,4132 frente a 0,3450 del base) y +0,68 puntos en ingles (0,7976 frente a 0,7908), lo que lo hace relevante como evidencia de que el ajuste por preferencias puede transferir capacidades de razonamiento a idiomas de bajos recursos con datos limitados.

Es un modelo de investigacion, no un modelo de produccion: el propio autor marca el idioma de entrenamiento como provisional (LID por debajo del umbral de 0,90) y el checkpoint tiene un uso muy limitado (86 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5 text), ajuste fino con LoRA sobre el base `Qwen/Qwen3.5-2B` |
| Parametros totales | No disponible (el recuento del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la model card; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Banjar (`bjn`) como idioma de entrenamiento; ingles evaluado como regresion. Lista de idiomas del repo: no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B` y aplica un adaptador LoRA con `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y modulos objetivo `all-linear` (entre ellos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` e `in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z`). El ajuste se realiza con KTO (`loss_type: kto`, `beta: 0.1`), un metodo de optimizacion por preferencias que no requiere pares emparejados, sobre 422 filas del dataset `sanggusti/gsm8k-bjn-rft-pairs` (revision `ef600368cdfda4fadea303c982d21a5baa44e185`, cobertura 0,422).

Hiperparametros relevantes: `batch_size` 4, `per_device_batch_size` 2, `gradient_accumulation_steps` 2, `learning_rate` 5e-06, scheduler coseno con `scheduler_num_cycles` 0,5, `warmup_ratio` 0,03, `weight_decay` 0,0, `max_grad_norm` 1,0, 3 epocas, `max_length` 3072 y `train_on_inputs: True`. La semilla es 33 y la configuracion de serie es `s01c_language_medium`. No se detalla en la informacion disponible la composicion completa del dataset de entrenamiento ni si hubo etapas adicionales de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en banjar (`bjn`) y en ingles.
- Razonamiento aritmetico de tipo GSM8K (problemas de matematicas de nivel escolar) en banjar, con mejora medida de +6,82 puntos sobre el base.
- Capacidad de regresion en ingles: mantiene y mejora ligeramente el rendimiento del base (+0,68 puntos).
- Ajuste por preferencias mediante KTO, orientado a alinear respuestas con preferencias humanas en el idioma objetivo.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Investigacion en preference tuning para lenguas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 33, configuracion `s01c_language_medium`) para estudiar si KTO transfiere capacidades de razonamiento a idiomas con pocos datos.
- Evaluacion de regresion multilingue: permite medir el efecto de un ajuste en `bjn` sobre el rendimiento en ingles usando el mismo split de evaluacion (`sanggusti/gsm8k-en`), util para disenar pipelines de evaluacion que detecten olvido catastrofico.
- Generacion de respuestas aritmeticas en banjar para prototipos educativos: con una exactitud del 41,32 % en `bjn`, puede usarse como base para sistemas de tutoria de matematicas en banjar en fase de investigacion, siempre con revision humana.
- Estudio de tecnicas de bajo rango (LoRA) en modelos de 2B: los hiperparametros publicados (`lora_r` 16, alpha 32, modulos objetivo) permiten replicar el experimento y comparar con otros metodos de ajuste.
- Benchmark de metodos de preferencias: el checkpoint se puede usar como referencia en comparativas entre KTO, DPO y RLHF en el mismo idioma y dataset.
- Generacion de texto en banjar en entornos de investigacion con recursos limitados: al derivar de un modelo de 2B, es viable en GPU de consumo para experimentos de generacion y analisis cualitativo.

## Benchmarks y rendimiento

Evaluacion con el scorer `numeric_match_locale` (metrica primaria), decoding con temperatura 0,0 y maximo de 2048 tokens. Intervalos de Wilson al 95 %. El delta es la diferencia en puntos de exactitud frente al base fijado, evaluado en el mismo split.

| Eval | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| bjn | Checkpoint KTO nativo | 0,4132 [0,387; 0,440] | 1319 | 0,3450 | +6,82 | `sanggusti/gsm8k-bjn@87328ed9` |
| en | Regresion en ingles, checkpoint KTO | 0,7976 [0,775; 0,818] | 1319 | 0,7908 | +0,68 | `sanggusti/gsm8k-en@7b1298ef` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base es de 2B parametros, pero no se confirma el tamano efectivo del checkpoint ni se infiere a partir del tamano del repo (3,9 GB), que incluye el adaptador y otros artefactos.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible (no se especifica cuantizacion soportada).
- Opciones de despliegue: el repo indica `transformers` y `endpoints_compatible`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El unico punto de referencia es el modelo base `Qwen/Qwen3.5-2B`, frente al cual el checkpoint mejora +6,82 puntos en `bjn` y +0,68 en ingles.

| Modelo | Parametros | Contexto | bjn (GSM8K) | en (GSM8K) | Licencia |
|---|---|---|---|---|---|
| Este checkpoint (KTO sobre Qwen3.5-2B) | No disponible | No disponible (max_length de entrenamiento 3072) | 0,4132 | 0,7976 | MIT |
| Qwen/Qwen3.5-2B (base) | No disponible | No disponible | 0,3450 | 0,7908 | No disponible |

## Limitaciones y advertencias

- El idioma de entrenamiento `bjn` es provisional: el autor indica que el detector de idioma (LID) queda por debajo del umbral de 0,90 (`pool_exclude`), por lo que la calidad de los datos en banjar no esta garantizada.
- Exactitud moderada en la tarea objetivo: 41,32 % en `bjn`, insuficiente para uso en produccion sin supervision humana.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo es un artefacto de investigacion y su idoneidad para produccion no esta evaluada.
- El recuento de parametros del repo no esta verificado; no debe inferirse el tamano de pesos ni los requisitos de VRAM a partir de el.
- Uso muy limitado en la comunidad (86 descargas, 0 likes), sin validacion externa conocida.
- No se documentan capacidades de tool calling, agentes ni multimodalidad, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft-pairs
- Dataset de evaluacion en banjar: https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
