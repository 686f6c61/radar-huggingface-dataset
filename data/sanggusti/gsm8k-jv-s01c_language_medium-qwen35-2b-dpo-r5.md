# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r5

## Resumen

`gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r5` es un checkpoint experimental de ajuste fino por preferencias publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Se trata de un adaptador LoRA entrenado con DPO (variante sigmoid, `loss_types: ['sigmoid']`) sobre un conjunto de 325 pares de preferencia derivados del dataset `sanggusti/gsm8k-jv-rft-pairs`, orientado a mejorar el razonamiento aritmetico en javanes (`jv`), un idioma de bajos recursos.

El objetivo del experimento dentro de la serie `s01c_language_medium` es medir el efecto del ajuste por preferencias nativo sobre el rendimiento en GSM8K en javanes sin degradar el ingles. Segun la evaluacion del autor, el checkpoint mejora la precision en javanes en +3,64 puntos (de 0,2350 a 0,2714) y en ingles en +1,36 puntos (de 0,7908 a 0,8044) frente al base evaluado sobre el mismo split.

Su relevancia es acotada: es un artefacto de investigacion reproducible con hiperparametros, semillas, revisiones de datos y metricas documentadas, util para quienes estudian el ajuste por preferencias en contextos multilingues de bajos recursos, no como modelo de produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5 (etiqueta `qwen3_5_text`), con adaptador LoRA sobre modulos lineales y atencion con proyecciones `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` |
| Parametros totales | No disponible de forma verificada (el recuento del hub es sin verificar; el modelo base se identifica como Qwen/Qwen3.5-2B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la model card; el entrenamiento uso `max_length` de 3072 y la evaluacion 2048 tokens de generacion |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/GPTQ/AWQ) |
| Idiomas soportados | Javanes (`jv`) como idioma de entrenamiento; el autor evalua tambien regresion en ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 3,9 GB) |

Detalles del adaptador LoRA (de la model card):

| Parametro | Valor |
|---|---|
| `lora_r` | 16 |
| `lora_alpha` | 32 |
| `lora_dropout` | 0,05 |
| `lora_trainable_modules` | all-linear |
| `target_modules` | `out_proj`, `gate_proj`, `in_proj_b`, `in_proj_a`, `in_proj_qkv`, `down_proj`, `in_proj_z`, `q_proj`, `up_proj`, `v_proj`, `k_proj`, `o_proj` |

Hiperparametros de DPO reportados: `beta` 0,1, `learning_rate` 5e-06, `batch_size` 4 (efectivo con `gradient_accumulation_steps` 4 y `per_device_batch_size` 1), `n_epochs` 3, scheduler cosine con `scheduler_num_cycles` 0,5, `warmup_ratio` 0,03, `weight_decay` 0,0, `max_grad_norm` 1,0, `train_on_inputs` True, `truncation_mode` keep_end y semilla 55.

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen3.5 con arquitectura transformer de etiqueta `qwen3_5_text`. El ajuste se realizo mediante LoRA de rango 16 sobre todos los modulos lineales del modelo base, y a continuacion un entrenamiento DPO con funcion de perdida sigmoid sobre pares de preferencia generados con el dataset `sanggusti/gsm8k-jv-rft-pairs` (revision `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`, 325 filas, cobertura 0,325).

La composicion del dataset de entrenamiento (mas alla de su origen en pares tipo GSM8K en javanes) no esta documentada en la model card, ni tampoco el numero total de tokens consumidos, la existencia de fases previas de SFT/RLHF o la mezcla de datos. El experimento forma parte de una serie reproducible cuyas configuraciones y datos estan fijados en el repositorio del autor (`configs/series/s01c_language_medium.yaml`, `data/dataset_revisions.json`, `docs/experiments.md`, seccion 3).

## Capacidades

- Generacion de texto conversacional y razonamiento aritmetico de varios pasos en javanes, el idioma objetivo del ajuste.
- Resolucion de problemas de tipo GSM8K (problemas de palabras con operaciones aritmeticas).
- Regresion en ingles: el modelo conserva y mejora ligeramente el rendimiento del base en la tarea equivalente en ingles.
- Ajuste por preferencias: el checkpoint esta optimizado para preferir respuestas correctas frente a incorrectas en el dominio aritmetico en javanes.
- No hay constancia en la informacion disponible de soporte documentado de tool calling, function calling, agentes, vision, audio, modo de razonamiento explicito (etiquetas think) ni decodificacion especulativa.
- Capacidades multilingues generales: no disponibles; solo se documentan `jv` y la evaluacion en `en`.

## Casos de uso

- Investigacion sobre ajuste por preferencias en idiomas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (misma semilla, revisiones fijadas y metricas Wilson 95 %) frente a otros metodos DPO/ORPO de la serie `s01c`.
- Evaluacion de regresion linguistica: permite medir cuanto degrada o mejora el ajuste en javanes sobre el rendimiento del base en ingles (deltas de +3,64 y +1,36 puntos reportados).
- Baseline para modelos tutores en javanes: al estar ajustado en aritmetica escolar en `jv`, puede usarse para generar o filtrar respuestas candidatas en pipelines de destilacion hacia modelos menores.
- Estudio de la funcion de perdida DPO sigmoid: la configuracion completa de hiperparametros permite reproducir el efecto de `beta`, `learning_rate` y `scheduler_num_cycles` sobre GSM8K-jv.
- Prototipos educativos de tutoria matematica en javanes: con 102 descargas y licencia MIT, es adecuado para pruebas academicas controladas, siempre dentro de sus limitaciones de precision.
- Analisis de sobreajuste y ventilacion de datos: 325 filas y 3 epocas constituyen un caso pequeno y bien delimitado para estudiar memorizacion y cobertura parcial (0,325) en el conjunto de preferencias.

## Benchmarks y rendimiento

Evaluacion del autor con el scorer `numeric_match_locale` (metrica primaria), decodificacion a temperatura 0,0 y 2048 tokens maximos. Intervalos de confianza Wilson al 95 %. El delta es la diferencia en puntos de precision respecto al base fijado evaluado en el mismo split.

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,8044 [0,782; 0,825] | 1319 | 0,7908 | +1,36 | `sanggusti/gsm8k-en@675872dd` |
| jv | Checkpoint DPO sigmoid nativo | 0,2714 [0,248; 0,296] | 1319 | 0,2350 | +3,64 | `sanggusti/gsm8k-jv@2b92d78b` |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. La informacion del hub indica que el recuento de parametros no esta verificado, por lo que no deben inferirse tamanos de pesos ni requisitos de VRAM a partir de el.
- GPU recomendadas: no disponibles; el modelo base pertenece a la serie Qwen3.5-2B, pero la model card no especifica hardware de entrenamiento ni de inferencia.
- Cabe en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: la libreria declarada es `transformers` con pesos safetensors y etiqueta `endpoints_compatible`. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

Nota de contexto: el repositorio ocupa 3,9 GB, tamano que refleja el artefacto empaquetado (base y/o adaptador), no un requisito de inferencia.

## Comparativa con modelos similares

La model card no incluye comparativas con otros checkpoints de la serie ni con modelos externos. La comparativa mas directa disponible es frente al propio modelo base sobre el mismo split:

| Modelo | Contexto | Precision jv (GSM8K) | Precision en (GSM8K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r5` | no disponible (entrenamiento a 3072) | 0,2714 | 0,8044 | MIT | Hugging Face, 102 descargas |
| `Qwen/Qwen3.5-2B` (base) | no disponible | 0,2350 | 0,7908 | no disponible en esta ficha | Hugging Face |

Comparativa con otros modelos comparables de la misma categoria: no disponible.

## Limitaciones y advertencias

- Artefacto de investigacion explicito: la propia model card lo califica como "research artifact" y remite a los informes del estudio para el alcance; no esta pensado para uso en produccion.
- Precision absoluta muy baja en javanes: 0,2714 sobre GSM8K-jv significa que aun falla aproximadamente el 73 % de los problemas, a pesar de la mejora de +3,64 puntos sobre el base.
- Entrenamiento con datos escasos: 325 filas de preferencia y 3 epocas implican riesgo alto de sobreajuste al dominio y de generalizacion limitada fuera de GSM8K.
- Cobertura parcial del dataset: la model card indica coverage 0,325 sobre el conjunto de pares de preferencia.
- Riesgo de alucinacion: no se reportan analisis especificos; en tareas aritmeticas de varios pasos la generacion libre tiende a errores encadenados, agravados por la baja precision medida.
- Idiomas: solo `jv` como idioma de entrenamiento y evaluacion en `en`; el rendimiento en otros idiomas no esta documentado y la ficha del hub no lista idiomas.
- Restricciones de licencia: MIT, lo que permite uso comercial siempre que se conserve el aviso de copyright y la licencia; no obstante, se desaconseja el uso comercial dado el caracter experimental del checkpoint.
- Falta de datos de cuantizacion, VRAM, latencia y soporte de herramientas; cualquier integracion en produccion exige una evaluacion propia adicional.
- Semilla unica (55) y una sola ejecucion reportada: la significancia estadistica de los deltas no esta establecida mas alla de los intervalos Wilson presentados.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluacion en javanes: https://huggingface.co/datasets/sanggusti/gsm8k-jv (revision `2b92d78b`)
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en (revision `675872dd`)

No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.
