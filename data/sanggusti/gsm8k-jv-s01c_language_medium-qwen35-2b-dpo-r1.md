# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r1

## Resumen

`gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r1` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoid) desarrollado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste fino por preferencias en lenguas con pocos recursos ("native-preference-tuning", serie `s01c_language_medium`), centrado en javanes (`jv`), y su objetivo es mejorar el rendimiento en razonamiento aritmetico de tipo GSM8K en javanes sin degradar el rendimiento en ingles.

El modelo se distribuye como un adaptador LoRA (pesos en formato `safetensors`) entrenado con el conjunto de pares de preferencia `sanggusti/gsm8k-jv-rft-pairs` (325 filas, revision fijada), el metodo `dpo_sigmoid`, semilla 11 y un maximo de 3072 tokens de longitud durante el entrenamiento. Su relevancia ahora es que documenta un resultado medido y reproducible de transferencia entre idiomas: segun la evaluacion del autor con el scorer `numeric_match_locale`, el checkpoint mejora el ingles en +1,82 puntos porcentuales (0,8089 frente a 0,7908 del base) y el javanes en +3,26 puntos (0,2676 frente a 0,2350). Es, por tanto, un artefacto de investigacion empaquetado de forma limpia (licencia MIT, metadatos completos y avalancha de hiperparametros), no un modelo listo para despliegue productivo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 text (familia `qwen3_5_text`; arquitectura interna exacta no disponible) |
| Parametros totales | Etiquetado como `Qwen/Qwen3.5-2B` (2B segun el nombre del base); recuento exacto no verificado |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la card; max_length de entrenamiento = 3072 tokens; configuracion de inferencia en evaluacion: 2048 tokens maximos |
| Tipos de cuantizacion | No disponible (no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | Javanes (`jv`) como idioma objetivo; ingles (`en`) como idioma de control; lista oficial de idiomas del base no disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (libreria `transformers`); tamano del repo: 3,9 GB |

Notas de entrenamiento relevantes para la tabla anterior: `lora_r = 16`, `lora_alpha = 32`, `lora_dropout = 0.05`, `target_modules` con 12 modulos lineales (incluye `in_proj_a/b/z/qkv`, `out_proj`, `gate_proj`, `up_proj`, `down_proj`, `q_proj`, `k_proj`, `v_proj`, `o_proj`), `learning_rate = 5e-06`, `lr_scheduler_type = cosine`, `n_epochs = 3`, `batch_size = 4` con acumulacion de 4 pasos, `beta = 0.1`, `max_grad_norm = 1.0`, `warmup_ratio = 0.03`, `truncation_mode = keep_end`, `train_on_inputs = True`.

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y se ajusta mediante DPO con funcion de perdida `sigmoid` (variante estandar de DPO especificada como `loss_types: ['sigmoid']`, `beta = 0.1`), con semilla 11. El entrenamiento se realiza con LoRA sobre todos los modulos lineales listados y se etiqueta como `train_on_inputs`, `truncation_mode: keep_end` y `max_length` de 3072. Los datos provienen del dataset `sanggusti/gsm8k-jv-rft-pairs` (revision `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`), con 325 filas y una cobertura de 0,325. No se documenta en la card informacion sobre el numero de tokens de preentrenamiento del modelo base, la composicion detallada del dataset de preferencias, ni si se aplicaron estapas adicionales de RLHF.

La innovacion practica del artefacto radica en la metodologia experimental reproducible y en la medicion de translation/transferencia desde `en` a `jv` bajo exactamente las mismas condiciones de evaluacion: scorer `numeric_match_locale`, decodificacion con temperatura 0.0 y 2048 tokens maximos, intervalos Wilson al 95 % con n = 1319 en ambos splits. La linea de base correspondiente es el base fijado evaluado en el mismo split, con lo que los deltas comunicados son comparables.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational`).
- Razonamiento aritmetico de tipo GSM8K (problemas de palabras con respuesta numerica) en javanes e ingles.
- Evaluacion con emparejamiento numerico localizado (`numeric_match_locale`), que valida la respuesta estableciendo ganancia en javanes e ingles.
- Capacidad multilingue limitada a los idiomas cubiertos por el base (`Qwen/Qwen3.5-2B`), con foco en `jv` e `en`.
- Ajuste fino por preferencias; no se documentan capacidades de generacion de codigo, matematicas formales, vision, audio, tool calling ni agentes en la informacion proporcionada.
- No se documentan modos especiales de razonamiento, decodificacion especulativa ni atencion lineal en la informacion disponible.

## Casos de uso

- Investigacion sobre ajuste fino por preferencias en lenguas de bajos recursos: reproducion del estudio `s01c_language_medium` como referencia de metodo (DPO sigmoid, LoRA, semilla fija) para validar tu propio pipeline de preferencias antes de escalar a modelos mayores.
- Evaluacion comparativa de transferencia `en` a `jv` para razonamiento aritmetico: el checkpoint sirve como punto de control medido frente al base (0,8089 vs 0,7908 en `en`; 0,2676 vs 0,2350 en `jv`).
- Estudio de regresion en ingles al ajustar en un idioma de bajos recursos: provisto que el delta en ingles es positivo (+1,82 pp), este checkpoint es idoneo para examinar experimentalmente si tejer un adaptador LoRA en javanes degrada o mitiga el rendimiento en ingles.
- Base para experimentos de destilacion o ensamblaje de modelos sobre Qwen3.5-2B: al ser un adaptador pequeno con licencia MIT, se puede cargar y re-entrenar o fusionar (merge) sin restricciones legales ni coste computacional elevado.
- Analisis de truncado y longitud de contexto en entrenamiento (3072 tokens con `keep_end`): util para estudiar el efecto de `truncation_mode` sobre problemas largos de GSM8K en javanes.
- Evaluacion de calibracion con decodificacion greedy (temperatura 0.0) y emparejamiento numerico: escenario adecuado para validar tu propio scorer o pipeline de evaluacion frente a metodos de referencia publicados.

## Benchmarks y rendimiento

Resultados comunicados por el autor (evaluacion con `numeric_match_locale`, temperatura 0.0, 2048 tokens maximos; intervalos Wilson al 95 %; base de referencia fijada en el mismo split):

| Eval | Condicion | Accuracy | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,8089 [0,787, 0,829] | 1319 | 0,7908 | +1,82 pp |
| jv | Checkpoint DPO-sigmoid nativo | 0,2676 [0,244, 0,292] | 1319 | 0,2350 | +3,26 pp |

Datos de evaluacion: `sanggusti/gsm8k-en@675872dd` y `sanggusti/gsm8k-jv@2b92d78b`. No se han publicado resultados de MMLU, HumanEval, GSM8K global ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como medicion; el base es un modelo de 2B, pero la informacion disponible no permite establecer una cifra verificada y el propio aviso de conteo de parametros no verificado impide inferirla con rigor.
- GPU recomendadas: no disponible en la informacion.
- Encaje en GPU de consumo: previsiblemente viable en GPUs de consumo con ~16 GB de VRAM para el base en cuantizacion de 16 bits, pero no confirmado por el autor; el adaptador LoRA en si ocupa mucho menos (libreria `transformers`, enfoque `PEFT`/adapter).
- Opciones de despliegue: se etiqueta `endpoints_compatible` y `transformers`; el despliegue con vLLM, llama.cpp, Ollama y TGI no esta documentado para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r1` | ~2B (base `Qwen/Qwen3.5-2B`) | 3072 tokens en entrenamiento; 2048 en evaluacion | GSM8K `en` 0,8089; GSM8K `jv` 0,2676 | MIT | Hugging Face (script/adaptador) |
| `Qwen/Qwen3.5-2B` (base) | ~2B | no disponible | GSM8K `en` 0,7908; GSM8K `jv` 0,2350 | no disponible | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | ~2B | 3072 (`max_length`) | no disponible | no disponible | no disponible |

No hay informacion en la busqueda web sobre otros modelos comparables explicitamente evaluados en GSM8K en javanes. No se incluyen cifras de terceros para no inventar datos.

## Limitaciones y advertencias

- El propio autor lo etiqueta como `Research artifact`: no es un modelo generalista validado para produccion; consultar los informes del estudio para el alcance exacto.
- Riesgo alto de alucinacion en respuestas fuera del dominio aritmetico: el ajuste se realizo sobre 325 filas del dataset `sanggusti/gsm8k-jv-rft-pairs` y no se documentan capacitaciones en codigo, matematica simbólica, vision ni seguridad.
- Contexto: aunque el modelo base puede tener mas ventana, el entrenamiento se documento con `max_length = 3072`; no hay datos publicados sobre el contexto nativo efectivo ni sobre degradacion mas alla de esa longitud.
- Idiomas: la card declara `jv` (javanes) y el estudio evalua regresion en `en`; el resto de la cobertura linguistica depende del base y no esta documentada en esta ficha.
- Licencia MIT: permite uso comercial y modificacion, pero el base `Qwen/Qwen3.5-2B` tiene su propia licencia que debe revisarse por separado; la informacion disponible no detalla esa licencia.
- Evaluacion: la precision en javanes es baja en terminos absolutos (0,2676); no debe interpretarse como capacidad solida en GSM8K en `jv` sin el intervalo de confianza (que va de 0,244 a 0,292).
- No se publican cuantizaciones ligeras (GGUF) ni detalles de reproduccion de inferencia; el despliegue directo puede requerir fusionar el adaptador con el base, lo cual no esta documentado.
- Sesgos sociales o de idioma: no hay informacion publicada.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de preferencias: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs (revision `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`)
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en (revision `675872dd`)
- Dataset de evaluacion en javanes: https://huggingface.co/datasets/sanggusti/gsm8k-jv (revision `2b92d78b`)
- Referencias internas del estudio citadas en la card (no se proporcionan URL): `configs/series/s01c_language_medium.yaml`, `data/dataset_revisions.json`, `logs/<series>/<benchmark>/<lang>/<condition>/`, `docs/experiments.md` seccion 3.
