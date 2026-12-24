# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r7

## Resumen

`sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r7` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoid) derivado de `Qwen/Qwen3.5-2B`, publicado por el usuario sanggusti como parte de un estudio de ajuste nativo de preferencias en el que la variable controlada es el idioma de entrenamiento (`su`, sundanes). El modelo resuelve un problema acotado: mejorar la precision aritmetica en sundanes sobre un conjunto de pares de preferencia de 345 filas extraidos de GSM8K traducido, sin degradar el rendimiento en ingles.

Se trata de un adaptador LoRA (r=16, alpha=32, modulos lineales) entrenado sobre el modelo base de 2 000 millones de parametros con una ventana de entrenamiento de 3 072 tokens y 3 epocas. Su interes es metodologico: sirve como punto de control reproducible (semilla 77) en una matriz experimental que compara idiomas, tamanos de modelo y funciones de perdida, no como un modelo listo para produccion.

Los resultados publicados por el autor muestran una mejora de +4,62 puntos de precision en sundanes (0,2904 frente a 0,2441 del base) y de +1,74 puntos en la regresion en ingles (0,8082 frente a 0,7908), medidos con `numeric_match_locale`, temperatura 0,0 e intervalos de Wilson del 95 %. La precision absoluta en sundanes sigue siendo baja, lo que conviene tener en cuenta antes de cualquier uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-2B; tipo `qwen3_5_text` segun tags de la ficha); relevante en las especificaciones: los modulos LoRA incluyen `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj`, lo que corresponde a capas de atencion con proyecciones separadas y parametros de compuerta/decaimiento |
| Parametros totales | 2 000 millones (modelo base `Qwen/Qwen3.5-2B`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita para el modelo; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Sundanes (`su`) como idioma de entrenamiento; ingles evaluado como regresion; el resto de idiomas del base no estan documentados |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint se obtiene aplicando DPO con perdida sigmoid (`loss_types: ['sigmoid']`) sobre el modelo base `Qwen/Qwen3.5-2B` mediante LoRA. El adaptador tiene rango 16, `lora_alpha` 32, `lora_dropout` 0,05 y se aplica a todos los modulos lineales (`all-linear`), con una lista explicita de modulos objetivo que incluye `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y las proyecciones `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`.

Los hiperparametros publicados son: `batch_size` 4, `per_device_batch_size` 1, `gradient_accumulation_steps` 4, tasa de aprendizaje 5e-06 con `lr_scheduler_type` cosine, `min_lr_ratio` 0,0, `scheduler_num_cycles` 0,5, `warmup_ratio` 0,03, `weight_decay` 0,0, `max_grad_norm` 1,0, `n_epochs` 3, `beta` 0,1, `max_length` 3072, `train_on_inputs: true` y `truncation_mode: keep_end`. La semilla es 77.

El conjunto de datos es `sanggusti/gsm8k-su-rft-pairs` en la revision `3dd765e0105497c49c4352713cac1dffc24f576e`, con 345 filas y una cobertura reportada de 0,345. Es decir, un volumen muy pequeno de pares de preferencia, consistente con un estudio experimental y no con un ajuste orientado a rendimiento maximo. La evaluacion se realiza con el scorer `numeric_match_locale` a temperatura 0,0 y un maximo de 2048 tokens generados.

## Capacidades

- Generacion de texto conversacional en sundanes, con foco en la resolucion de problemas aritmeticos de estilo GSM8K.
- Razonamiento matematico de varios pasos en el formato esperado por `numeric_match_locale` (respuesta numerica final tras un desarrollo).
- Mantenimiento de las capacidades generales en ingles heredadas del base, con una regresion medida ligeramente positiva (+1,74 puntos).
- Ajuste por preferencias directo (DPO sigmoid) sobre pares de respuesta, orientado a alinear el estilo y la correccion de la respuesta en el idioma objetivo.
- Compatibilidad con el ecosistema `transformers` y con `endpoints_compatible` segun los tags de la ficha, lo que permite cargarlo en servidores de inferencia compatibles con la API de inferencia de Hugging Face.
- Capacidades adicionales del modelo base (herramientas, agentes, multimodalidad, modos de razonamiento) no estan documentadas en la informacion disponible para este checkpoint.

## Casos de uso

- Investigacion reproducible sobre alineamiento multilingue: el checkpoint es un punto de control con hiperparametros y semilla documentados, pensado para replicar o contrastar el efecto de DPO sobre un modelo de 2B en un idioma de bajos recursos.
- Ablacion de funcion de perdida: la serie `s01c_language_medium` permite comparar la perdida sigmoid con otras variantes manteniendo el mismo conjunto de datos y presupuesto de entrenamiento.
- Analisis de transferencia cruzada de idioma: la evaluacion en ingles (0,8082 frente a 0,7908 base) sirve para medir si el ajuste en sundanes degrada capacidades en otro idioma, util en estudios de interferencia entre idiomas.
- Prototipado de tutoria matematica en sundanes: con una precision del 29 % sobre GSM8K sundanes, solo es razonable como demostracion de concepto o como linea base interna, no como asistente educativo desplegado.
- Generacion de datos sinteticos para ampliar el corpus de preferencias: las salidas del checkpoint pueden filtrarse por correccion numerica para construir nuevos pares y ampliar las 345 filas originales.
- Evaluacion comparativa de tokenizacion y localizacion numerica: el scorer `numeric_match_locale` y el muestreo a temperatura 0 lo hacen adecuado para probar como se comporta el formato numerico en un idioma de bajos recursos.
- Docencia y divulgacion: ejemplo de como se documenta una ficha tecnica de un adaptador LoRA-DPO con trazabilidad de revisiones de datos, hiperparametros y metricas con intervalos de confianza.

## Benchmarks y rendimiento

Los unicos datos disponibles proceden de la model card del autor. La metrica es `numeric_match_locale`, con decodificacion a temperatura 0,0, maximo de 2048 tokens y n = 1319 por condicion.

| Evaluacion | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,8082 [0,786; 0,829] | 1319 | 0,7908 | +1,74 | `sanggusti/gsm8k-en@675872dd` |
| su | Checkpoint DPO sigmoid nativo | 0,2904 [0,267; 0,315] | 1319 | 0,2441 | +4,62 | `sanggusti/gsm8k-su@f1708e79` |

No se han publicado resultados de MMLU, HumanEval, GSM8K completo ni comparativas frente a terceros en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial en la ficha. Como referencia orientativa derivada del tamano del modelo base (2 000 millones de parametros), la inferencia en fp16 o bf16 requiere aproximadamente 4-5 GB solo para pesos, y las cuantizaciones de 8 y 4 bits reducen esa cifra a rangos de 2-3 GB y 1,3-2 GB respectivamente; el propio repositorio ocupa 3,9 GB.
- GPU recomendadas: no especificadas por el autor. Un modelo de 2B en fp16 cabe en GPUs de consumo con 8 GB o mas y, en cuantizacion de 4 bits, en GPUs de 4-6 GB.
- Cabe en GPU de consumo: si, con margen razonable en tarjetas de 8-12 GB en precision nativa y en tarjetas de 6-8 GB con cuantizacion.
- Opciones de despliegue: `transformers` es la libreria declarada; el tag `endpoints_compatible` indica compatibilidad con endpoints gestionados. No hay evidencia en la informacion disponible de conversiones a GGUF ni de soporte verificado en llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (segun datos disponibles) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r7`) | 2B (base) + LoRA r=16 | 3072 tokens de entrenamiento | 0,2904 en GSM8K sundanes; 0,8082 en GSM8K ingles | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | 2B | No disponible en esta ficha | 0,2441 en GSM8K sundanes; 0,7908 en GSM8K ingles | No disponible en esta ficha | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | 2B (base) + LoRA r=16 | 3072 tokens de entrenamiento | No disponible | MIT (segun esta ficha) | No disponible |
| Alternativas generalistas de ~2B multilingues | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la informacion proporcionada modelos comparables con evaluaciones publicadas en GSM8K sundanes.

## Limitaciones y advertencias

- Es un artefacto de investigacion segun la propia model card ("Research artifact"); no esta destinado a uso en produccion.
- Precision absoluta baja en el idioma objetivo: 0,2904 sobre GSM8K sundanes, con intervalo de Wilson del 95 % de [0,267; 0,315]. El modelo falla mas de dos tercios de los problemas.
- Volumen de datos muy limitado: 345 filas de pares de preferencia con cobertura de 0,345 sobre el conjunto original, lo que reduce la generalizacion y aumenta el riesgo de sobreajuste al subconjunto.
- Sesgos conocidos: no documentados en la informacion disponible; al heredar el comportamiento del base Qwen3.5-2B y entrenarse sobre un corpus minimo, los sesgos del idioma y del dominio dominante son un riesgo abierto.
- Riesgo de alucinacion en el razonamiento intermedio: el modelo puede producir desarrollos plausibles con resultado numerico incorrecto; el scorer `numeric_match_locale` solo valida la respuesta numerica, no el rigor del paso a paso.
- Cobertura de idiomas: solo sundanes como idioma de entrenamiento y ingles como regresion evaluada. El comportamiento en castellano u otros idiomas no esta documentado.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial con atribucion; no obstante, el caracter experimental del checkpoint aconseja no asumir garantias de calidad.
- En produccion, `max_length` de entrenamiento de 3072 tokens marca el limite practico de la ventana en la que el ajuste es fiable; no hay datos de contexto extendido.
- No hay informacion sobre cuantizaciones probadas ni sobre formato GGUF; cualquier despliegue fuera de `transformers` requiere validacion propia.
- No se proporcionan intervalos ni metricas para el resto de la serie, por lo que las comparativas entre variantes deben reconstruirse ejecutando los checkpoints.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs (revision `3dd765e0105497c49c4352713cac1dffc24f576e`)
- Dataset de evaluacion en sundanes: https://huggingface.co/datasets/sanggusti/gsm8k-su (revision `f1708e79`)
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en (revision `675872dd`)
- Perfil del autor: https://huggingface.co/sanggusti
- Referencias internas del estudio citadas en la model card, sin URL publica disponible: `configs/series/s01c_language_medium.yaml`, `data/dataset_revisions.json`, `docs/experiments.md` (seccion 3) y los exports en `logs/<series>/<benchmark>/<lang>/<condition>/`
