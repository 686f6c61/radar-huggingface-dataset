# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r5

## Resumen

`sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r5` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) derivado de `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como parte de un estudio de "native-preference-tuning" orientado a lenguas de bajos recursos. El entrenamiento se centra en el idioma javanes (`jv`) y utiliza el conjunto de datos `sanggusti/gsm8k-jv-rft-pairs` (325 filas), con el objetivo de mejorar el razonamiento aritmetico en javanes sin degradar el rendimiento en ingles.

El modelo se distribuye en formato `safetensors` bajo la libreria `transformers`, con la arquitectura `qwen3_5_text` y un tamano de repositorio de 3,9 GB. La model card declara licencia MIT y el idioma `jv`, aunque la ficha de Hugging Face no expone licencia ni idiomas en sus metadatos. Es un artefacto de investigacion con 65 descargas y sin likes: su interes radica en documentar una metodologia reproducible de ajuste por preferencias para lenguas minoritarias sobre un modelo base pequeno, no en ser un modelo de produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5_text` (transformer, segun tag de la libreria) |
| Parametros totales | no disponible (recuento sin verificar; no inferir del tamano del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la configuracion de entrenamiento usa `max_length` 3072) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | javanes (`jv`) segun la model card; evaluado tambien en ingles |
| Licencia | MIT (segun la model card); no disponible en los metadatos de Hugging Face |
| Formato de pesos | safetensors |
| Modelo base | `Qwen/Qwen3.5-2B` |
| Metodo de ajuste | DPO con perdida sigmoide, LoRA r=16 |
| Dataset de entrenamiento | `sanggusti/gsm8k-jv-rft-pairs` (325 filas) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen 3.5 con arquitectura de transformer de texto. El ajuste se realizo mediante DPO (Direct Preference Optimization) con funcion de perdida sigmoide, aplicando LoRA con rango 16, `lora_alpha` 32 y dropout 0,05 sobre todos los modulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y las proyecciones `in_proj_*` y `out_proj`). El hiperparametro beta fue 0,1, con tasa de aprendizaje 5e-06, programador coseno, `warmup_ratio` 0,03, `max_grad_norm` 1,0 y 3 epocas sobre un batch efectivo de 16 (batch 4 con acumulacion de gradiente 4). La longitud maxima de secuencia fue 3072 con truncado `keep_end` y `train_on_inputs` activado.

El conjunto de datos de preferencias contiene 325 filas derivadas de GSM8K en javanes, con cobertura declarada de 0,325. El estudio forma parte de una serie (`s01c_language_medium`) con semilla 55, y la model card remite a un ledger de experimentos y a exportaciones de evaluacion para reproducir el procedimiento. No se documentan datos sobre el numero total de tokens vistos, la composicion completa del dataset ni si hubo etapas adicionales de RLHF o SFT.

## Capacidades

- Generacion de texto en javanes e ingles, con enfasis en razonamiento aritmetico de tipo GSM8K.
- Resolucion de problemas matematicos de varios pasos en javanes, evaluada con el scorer `numeric_match_locale`.
- Capacidad multilingue limitada: la model card declara solo `jv` como idioma, aunque se evalua regresion en ingles.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta modo de razonamiento explicito ni etiquetas think.
- No se documenta vision, audio ni otras modalidades.
- El ajuste por preferencias busca alinear las respuestas con pares de preferencia del dataset, no ampliar el repertorio de tareas del modelo base.

## Casos de uso

- Investigacion academica sobre ajuste por preferencias en lenguas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible frente al modelo base `Qwen/Qwen3.5-2B` en la tarea GSM8K en javanes, con intervalos de confianza Wilson al 95 % ya calculados.
- Evaluacion de la regresion en ingles tras el ajuste: util para medir si el entrenamiento en javanes degrada el rendimiento en ingles (el delta reportado es +1,36 puntos, por lo que el checkpoint puede usarse como evidencia de que no hay perdida significativa en ese split).
- Generacion de respuestas aritmeticas en javanes para prototipos educativos: el modelo puede resolver problemas de suma, resta, multiplicacion y division de varios pasos en javanes, aunque con una precision del 27,14 % que lo hace adecuado solo para demos y no para tutoria real.
- Banco de pruebas para tecnicas de DPO con LoRA: los hiperparametros completos publicados permiten replicar el ajuste y comparar variantes de funcion de perdida (sigmoide frente a otras) sobre el mismo dataset.
- Estudio de alineacion multilingue con presupuesto reducido: el uso de LoRA r=16 y un dataset de 325 filas lo hace viable en una unica GPU consumer para investigadores que quieran repetir el experimento con otras lenguas.
- Analisis de sesgos y calidad en lenguas minoritarias: el checkpoint puede emplearse para auditar como un modelo pequeno ajustado con DPO se comporta en javanes frente a ingles, identificando donde falla el razonamiento numerico.

## Benchmarks y rendimiento

Los datos de evaluacion publicados en la model card son los siguientes, con scorer `numeric_match_locale`, temperatura 0,0, `max_tokens` 2048 e intervalos de confianza Wilson al 95 %:

| Evaluacion | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,8044 [0,782, 0,825] | 1319 | 0,7908 | +1,36 |
| jv | Checkpoint DPO-sigmoide nativo | 0,2714 [0,248, 0,296] | 1319 | 0,2350 | +3,64 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 3,9 GB en `safetensors`, lo que sugiere pesos en precision de 16 bits o similar, pero el recuento de parametros no esta verificado y no se debe inferir la VRAM a partir del tamano del repo.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU consumer: no confirmado; el modelo base es de 2B parametros segun el nombre, pero no hay datos verificados de VRAM ni de cuantizaciones soportadas.
- Opciones de despliegue: la libreria declarada es `transformers`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| `sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r5` | no disponible (base 2B) | no disponible | MIT (model card) | DPO en javanes sobre Qwen3.5-2B |
| `Qwen/Qwen3.5-2B` (modelo base) | 2B (segun nombre) | no disponible | no disponible en esta ficha | Modelo generalista de texto |
| `sanggusti/gsm8k-jv-rft-pairs` | no aplica (dataset) | no aplica | no disponible | Pares de preferencia en javanes |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoria; la unica comparacion publicada es frente al propio modelo base en los splits `en` y `jv`.

## Limitaciones y advertencias

- Precisión baja en javanes: 0,2714 sobre 1319 ejemplos, insuficiente para uso en produccion o tutoria real.
- Artefacto de investigacion: la propia model card lo declara como tal y remite a informes del estudio para conocer su alcance.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no evaluado; el scorer `numeric_match_locale` solo mide coincidencia numerica, no la correccion del razonamiento intermedio.
- Limitaciones de contexto e idioma: solo se declara javanes; la ventana de contexto no esta especificada y la configuracion de entrenamiento uso 3072 tokens, lo que no garantiza ese contexto en inferencia.
- Restricciones de licencia: la model card indica MIT, pero los metadatos de Hugging Face no exponen licencia; conviene verificar antes de uso comercial.
- El recuento de parametros no esta verificado y no debe inferirse del tamano del repositorio.
- No hay informacion sobre cuantizaciones disponibles, lo que limita el despliegue en hardware consumer.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion en javanes: https://huggingface.co/datasets/sanggusti/gsm8k-jv
