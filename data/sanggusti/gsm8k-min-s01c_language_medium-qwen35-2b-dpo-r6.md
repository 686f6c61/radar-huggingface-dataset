# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r6

## Resumen

`gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r6` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de "native-preference-tuning" orientado a lenguas de bajos recursos, en concreto el idioma min (minangkabau, codigo ISO `min`), aplicado sobre tareas de razonamiento aritmetico del conjunto GSM8K traducido a ese idioma.

El entrenamiento emplea LoRA (r=16, alpha=32, dropout=0.05) sobre todos los modulos lineales, con 3 epocas, learning rate de 5e-06, batch efectivo de 16 y longitud maxima de 3072 tokens, usando el dataset `sanggusti/gsm8k-min-rft-pairs` (329 filas). El resultado es un artefacto de investigacion que mejora al modelo base en +4,25 puntos de exactitud en GSM8K-min (0,3199 frente a 0,2775) y mantiene una ligera mejora en el conjunto de regresion en ingles (+1,67 puntos, hasta 0,8074).

Su relevancia es metodologica: documenta de forma reproducible como el ajuste por preferencias con datos escasos y sinteticos puede mejorar el rendimiento en un idioma de bajos recursos sin degradar el ingles, algo poco frecuente en la literatura abierta. No obstante, se trata de un checkpoint de investigacion, no de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3.5 (`qwen3_5_text`), con modulos lineales adicionales tipo SSM/gate (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; el nombre del modelo indica 2B en el base) |
| Parametros activos | No disponible |
| Longitud de contexto | 3072 tokens durante el entrenamiento (`max_length`); contexto nativo del base no disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | `min` (minangkabau) segun la model card; ingles como idioma de regresion evaluado |
| Licencia | MIT (segun la model card; el campo de licencia de la ficha de Hugging Face figura como no disponible) |
| Formato de pesos | safetensors (`transformers`) |
| Tamano del repo | 3,9 GB |
| Metodo de ajuste | DPO con perdida sigmoide + LoRA (r=16, alpha=32) |
| Dataset de entrenamiento | `sanggusti/gsm8k-min-rft-pairs` (329 filas, revision `1294e188...`) |
| Modelo base | `Qwen/Qwen3.5-2B` |

## Arquitectura y entrenamiento

El checkpoint se construye sobre `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5 con modulos lineales adicionales en los bloques de atencion/secuencia (los `target_modules` del LoRA incluyen `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj`, ademas de las proyecciones estandar `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`). Esto sugiere una arquitectura hibrida con componentes de estado recurrente o lineal combinados con atencion clasica, aunque la model card no detalla la arquitectura interna del base.

El ajuste se realiza mediante DPO con funcion de perdida sigmoide (`loss_types: ['sigmoid']`), beta=0,1, sobre pares de preferencia generados a partir de GSM8K traducido al minangkabau. Los hiperparametros clave son: 3 epocas, `learning_rate` de 5e-06 con scheduler coseno (`scheduler_num_cycles: 0.5`), `warmup_ratio` de 0,03, `max_grad_norm` de 1,0, `weight_decay` de 0,0, `batch_size` de 4 con `gradient_accumulation_steps` de 4 y `per_device_batch_size` de 1. El entrenamiento se hace con `train_on_inputs: True` y `truncation_mode: keep_end`, lo que implica que se preserva el final de las secuencias largas en lugar del inicio.

No se documenta el numero total de tokens de entrenamiento ni la composicion detallada del dataset mas alla de las 329 filas y la cobertura de 0,329 indicada en la tabla. No se menciona RLHF, ni fases de SFT previas, ni decodificacion especulativa.

## Capacidades

- Generacion de texto en minangkabau (`min`) y en ingles.
- Razonamiento aritmetico de varios pasos orientado a problemas de GSM8K (problemas de enunciado verbal).
- Ajuste por preferencias para alinear respuestas con el formato esperado de solucion numerica.
- Evaluacion con el scorer `numeric_match_locale`, que implica capacidad de producir respuestas numericas finales comparables por coincidencia numerica.
- Capacidad de regresion en ingles: el checkpoint mantiene e incluso mejora ligeramente el rendimiento del base en GSM8K-en.
- No se documenta soporte de tool calling, function calling, modo agente, vision, audio ni razonamiento multi-paso fuera del dominio aritmetico.

## Casos de uso

- Investigacion en ajuste por preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de partida reproducible para estudiar como DPO con datos escasos afecta a un idioma de bajos recursos sin degradar el ingles, gracias a la documentacion completa de hiperparametros y revisiones de dataset.
- Evaluacion comparativa de metodos de alineacion: al estar etiquetado con `s01c_language_medium`, `dpo_sigmoid` y semilla 66, permite comparar frente a otras configuraciones de la misma serie (por ejemplo, otras funciones de perdida o tamanos de LoRA) en el mismo split de evaluacion.
- Generacion de soluciones aritmeticas en minangkabau para validacion linguistica: util para comprobar si el modelo produce explicaciones en `min` coherentes con el enunciado, aunque con exactitud limitada (0,3199).
- Punto de partida para ajuste adicional (SFT o RLHF) en minangkabau: al ser un LoRA sobre Qwen3.5-2B con licencia MIT, se puede fusionar o reentrenar para tareas educativas o de tutoria matematica en ese idioma.
- Estudio de regresion cross-lingue: el par de evaluaciones (en +1,67, min +4,25) permite analizar el equilibrio entre mejora en el idioma objetivo y olvido catastrofico en ingles.
- Docencia y reproduccion de experimentos: los enlaces de linaje (`configs/series/s01c_language_medium.yaml`, `data/dataset_revisions.json`, `docs/experiments.md` seccion 3) permiten replicar el pipeline completo en un entorno de investigacion.
- Analisis de robustez de DPO con perdida sigmoide: permite estudiar el efecto de beta=0,1 y 3 epocas sobre un modelo de 2B con LoRA en todos los modulos lineales.

## Benchmarks y rendimiento

Los datos de evaluacion provienen de la model card, con scorer `numeric_match_locale`, temperatura de decodificacion 0,0 y maximo de 2048 tokens. Los intervalos son Wilson al 95 %. La referencia base es el modelo base fijado, evaluado en el mismo split.

| Evaluacion | Condicion | Exactitud | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,8074 [0,785, 0,828] | 1319 | 0,7908 | +1,67 |
| min | Checkpoint DPO-sigmoide nativo | 0,3199 [0,295, 0,346] | 1319 | 0,2775 | +4,25 |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El tamano del repo es de 3,9 GB en safetensors, lo que sugiere pesos en precision de 16 bits o superior; el nombre del base indica 2B parametros, pero el recuento no esta verificado.
- GPU recomendadas: no disponibles en la informacion proporcionada. Para un modelo de ~2B en fp16 se necesitarian aproximadamente 4-6 GB de VRAM, pero esto es una estimacion general no confirmada por la model card.
- Cabe en GPU de consumo: no confirmado; no hay datos de despliegue en la informacion disponible.
- Opciones de despliegue: `transformers` (libreria declarada). No se publican variantes GGUF, ni instrucciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada para este checkpoint frente a alternativas de la misma categoria (ajustes DPO en minangkabau sobre modelos de ~2B). Como referencia estructural, el unico punto de comparacion documentado es el modelo base `Qwen/Qwen3.5-2B`, con los deltas ya indicados (+1,67 en ingles, +4,25 en min). Cualquier comparacion con otros modelos de la serie o con otros ajustes para lenguas de bajos recursos requeriria datos no disponibles.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como "research artifact" y remite a los informes del estudio para el alcance; no esta pensado para produccion.
- Exactitud baja en el idioma objetivo: 0,3199 en GSM8K-min, lo que implica que aproximadamente dos de cada tres problemas no se resuelven correctamente.
- Riesgo de alucinacion: no se documenta evaluacion de tasas de alucinacion; en tareas aritmeticas con datos escasos (329 filas) el riesgo de respuestas plausibles pero incorrectas es alto.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto: el entrenamiento se hizo con `max_length` de 3072 y `truncation_mode: keep_end`, por lo que secuencias mas largas pueden truncarse por el inicio.
- Restricciones de licencia: la model card indica MIT, pero el campo de licencia de la ficha de Hugging Face figura como no disponible; conviene verificar la licencia del modelo base `Qwen/Qwen3.5-2B` antes de uso comercial.
- Idiomas: solo se documenta `min` y la regresion en ingles; no hay evidencia de soporte multilingue general.
- Disponibilidad: 61 descargas y 0 likes en el momento de la consulta; no hay demos, ni variantes cuantizadas, ni soporte de despliegue documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion en min: https://huggingface.co/datasets/sanggusti/gsm8k-min
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
