# sanggusti/dev-gsm8k-su-dpo-sigmoid-lr5e6-e3-s01a-qwen35-2b-pref-r1

## Resumen

`sanggusti/dev-gsm8k-su-dpo-sigmoid-lr5e6-e3-s01a-qwen35-2b-pref-r1` es un adaptador LoRA de preferencias (DPO con funcion sigmoide, learning rate 5e-6, 3 epocas, semilla s01a) entrenado sobre el modelo base `Qwen/Qwen3.5-2B`. Lo publica el usuario sanggusti dentro de un estudio propio de "native preference tuning" centrado en idiomas de bajos recursos, y en concreto en esta variante el idioma de entrenamiento es `su` (sunda), con el benchmark GSM8K como tarea de evaluacion.

El proposito del checkpoint es investigar hasta que punto un ajuste por preferencias sobre un modelo pequeno mejora el rendimiento aritmetico/matematico de GSM8K en un idioma poco representado, comparandolo con el rendimiento en ingles sobre el mismo conjunto traducido. Se trata de un checkpoint de desarrollo (denominado "dev" o piloto por el propio autor) y no de un modelo listo para produccion.

Su relevancia ahora es metodologica: los resultados publicados muestran una brecha muy marcada entre el rendimiento en indonesio/sunda (0,3093 de exactitud) y en ingles (0,8089) sobre GSM8K, con un tamano de 1319 ejemplos por condicion, lo que sirve como referencia para estudiar el sesgo idiomatico de modelos pequenos ajustados con preferencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-2B (familia `qwen3_5_text`, transformer) con adaptador LoRA de preferencias (DPO sigmoide) |
| Parametros totales | No disponible (adaptador LoRA sobre base de 2B; tamano de repo 3,9 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Entrenado en `su` (sunda); evaluado en `su` y `en` |
| Licencia | MIT |
| Formato de pesos | safetensors (compatible con libreria transformers) |

Hiperparametros LoRA declarados por el autor: `lora_r = 16`, `lora_alpha = 32`, `lora_dropout = 0.05`, y modulos objetivo `k_proj`, `in_proj_b`, `in_proj_z`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_qkv`, `o_proj`, `v_proj`, `in_proj_a` y `q_proj`. Estos modulos de proyeccion son caracteristicos de la implementacion de Qwen3.5, que incorpora bloques con atencion hibrida (proyecciones de entrada diferenciadas y linealizacion de atencion parcial), aunque los detalles exactos de la arquitectura del modelo base no estan documentados en la informacion disponible.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3.5-2B, etiquetada en el repo como `qwen3_5_text`. Sobre esa base se ha aplicado un ajuste por preferencias en formato LoRA, con funcion de perdida DPO variante "sigmoid" y nombre de experimento que indica learning rate 5e-6, 3 epocas y una configuracion de serie `s01a_language_medium`.

No se registran en el repositorio el dataset de entrenamiento, la composicion de las anotaciones de preferencia, el volumen de tokens ni otros hiperparametros fuera del adaptador. La model card indica explicitamente que los datos de entrenamiento "no se registraron en el repo para esta ejecucion". Hai trazabilidad metodologica del estudio en `configs/series/s01a_language_medium.yaml`, `data/dataset_revisions.json`, evaluaciones en `logs/<series>/<benchmark>/<lang>/<condition>/` y un `docs/experiments.md` que actua como registro experimental del proyecto.

## Capacidades

- Generacion de texto con el modelo base Qwen3.5-2B (transformers, text-generation).
- Razonamiento aritmetico basico orientado a problemas de primaria, evaluado con GSM8K en sunda e ingles.
- Capacidad de doble idioma para `su` (sunda) y `en` (ingles) en el contexto del benchmark evaluado.
- Soporte de cuantizacion y despliegue en ecosistemas que acepten pesos safetensors de transformers (fusionando primero el adaptador o usandolo via PEFT).
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- Uso de modo conversacional segun tags del repo (`conversational`, `pref`).
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Investigacion academica sobre rendimiento multilingue de modelos pequenos: el checkpoint sirve como punto de comparacion para evaluar cuanta capacidad aritmetica retiene el modelo en sunda frente a ingles.
- Reproduccion de experimentos DPO: los hiperparametros LoRA y la trazabilidad de la serie permiten reconstruir el entrenamiento con PEFT sobre Qwen3.5-2B.
- Evaluacion de brechas idiomaticas: los resultados de 0,3093 en sunda vs. 0,8089 en ingles sobre 1319 ejemplos por condicion permiten cuantificar el sesgo linguistico del ajuste por preferencias.
- Prototipado de tutores aritmeticos en sunda/indonesio con un modelo de 2B que cabe en una sola GPU consumer tras cuantizar.
- Estudio de tecnicas de preference tuning aplicadas a idiomas de bajos recursos: la serie `s01a_language_medium` documenta la configuracion base para ablaciones.
- Generacion asistida de problemas escolares en indonesio con un checkpoint que puede desplegarse en entornos de bajos recursos mediante safetensors o GGUF tras conversion.
- Comparativa de metodos DPO (funcion sigmoide): util para benchmarking interno de variantes de learning rate, epocas y semillas dentro del mismo estudio.

## Benchmarks y rendimiento

Resultados publicados en la model card con scorer `numeric_match_locale` e intervalos de confianza Wilson al 95%:

| Eval | Condicion | Exactitud | n | Base | Delta |
|---|---|---|---|---|---|
| su | dev eval (fuera de la matriz) | 0,3093 [0,285, 0,335] | 1319 | ? | ? |
| en | dev eval (fuera de la matriz) | 0,8089 [0,787, 0,829] | 1319 | ? | ? |

No se publican resultados frente al modelo base (`base = ?`) ni otros benchmarks (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- Al ser un adaptador LoRA sobre Qwen3.5-2B, la inferencia completa requiere cargar el modelo base (aproximadamente 4-5 GB en fp16/bfloat16) mas el adaptador.
- Tras cuantizacion a 4 bits (por ejemplo, formatos GGUF Q4), el modelo deberia caber en GPUs consumer de 8 GB (RTX 3060/4060), aunque no hay datos oficiales sobre cuantizaciones validas en el repo.
- En fp16 requiere aproximadamente 6-8 GB de VRAM contando activaciones y contexto, por lo que encaja en RTX 4090, RTX A4000, A10, L4 y similares; para inferencia a escala se recomienda A100/H100 con vLLM o TGI.
- Herramientas de despliegue compatibles: transformers + PEFT (fusionando adaptador), vLLM (tras fusionar pesos), llama.cpp y Ollama solo si se convierte a GGUF (no documentado).
- No hay datos de latencia ni throughput publicados en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/dev-gsm8k-su-dpo-sigmoid-lr5e6-e3-s01a-qwen35-2b-pref-r1 | LoRA sobre Qwen3.5-2B | No disponible | su, en (evaluados) | MIT | Hugging Face (87 descargas) |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | Multilingue (segun modelo base) | Segun modelo base | Hugging Face |
| Adaptadores DPO equivalentes para GSM8K en indonesio | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion consultada |

No se dispone de comparaciones numericas publicadas frente al modelo base ni frente a otros checkpoints del mismo estudio en la informacion disponible.

## Limitaciones y advertencias

- Checkpoint de desarrollo (piloto) segun el propio autor; no esta pensado para produccion.
- Brecha idiomatica muy marcada: 0,3093 en sunda frente a 0,8089 en ingles en GSM8K, con una muestra de 1319 ejemplos por condicion.
- Riesgo de alucinacion no cuantificado; el ajuste por preferencias no corrige errores aritmeticos de fondo del modelo base.
- No se documenta el dataset de entrenamiento ni la composicion del corpus de preferencias, lo que dificulta evaluar sesgos.
- Una licencia MIT del adaptador no implica necesariamente que el uso comercial del modelo base Qwen3.5-2B este permitido en las mismas condiciones; consultar la licencia del modelo base antes de uso comercial.
- Solo se evaluan los idiomas `su` y `en`; no hay evidencia experimental de transferencia a otros idiomas.
- Tamanos de contexto y cuantizaciones validas no estan documentados en el repo.
- Hiperparametros fuera de la configuracion LoRA no se registran, lo que limita la reproducion exacta del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-su-dpo-sigmoid-lr5e6-e3-s01a-qwen35-2b-pref-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset GSM8K sunda: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset GSM8K ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Repositorio del estudio (referencias en la model card): configuraciones `configs/series/s01a_language_medium.yaml`, `data/dataset_revisions.json` y `docs/experiments.md` (seccion 3); no se incluyen enlaces directos en la informacion disponible.
