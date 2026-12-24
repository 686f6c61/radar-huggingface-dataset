# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r2

## Resumen

`gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r2` es un checkpoint de ajuste fino por preferencias (KTO mediante LoRA) publicado por el usuario de Hugging Face sanggusti sobre el modelo base Qwen/Qwen3.5-2B. Forma parte de un estudio de ajuste por preferencias nativo (`s01c_language_medium`) orientado a lenguas de bajos recursos, en concreto el javanés (`jv`), y evalúa la mejora en aritmética escolar del conjunto GSM8K traducido a javanés frente al modelo base sin ajustar.

El checkpoint no es un modelo nuevo: es un adaptador LoRA de rango 16 entrenado con KTO sobre 325 filas del conjunto `sanggusti/gsm8k-jv-rft-pairs` (cobertura 0.325) y exportado en formato transformers/safetensors. Su relevancia es metodológica: documenta con intervalos de Wilson al 95 % cuánto gana un modelo de 2B en javanés (+4,78 puntos, de 0,2350 a 0,2828) y cuánto preserva en inglés (+0,76 puntos, de 0,7908 a 0,7983) al aplicar preferencias con una temperatura de decodificación 0,0 y 2048 tokens de salida.

Al tratarse de un artefacto de investigación con 100 descargas y sin likes, debe entenderse como una pieza reproducible de un estudio de alineamiento multilingüe, no como un modelo listo para producción. La licencia es MIT y los pesos están en safetensors, aunque el repositorio ocupa 3,9 GB, lo que sugiere que incluye más que un simple adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No especificada en la model card; transformador derivado de Qwen/Qwen3.5-2B (el campo `transformers` indica `qwen3_5_text`) |
| Parametros totales | No verificado; el modelo base se identifica como Qwen/Qwen3.5-2B, sin cifra confirmada en la informacion disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible como spec; `max_length` de entrenamiento = 3072 tokens, `max_tokens` de evaluacion = 2048 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Javanés (`jv`) como idioma objetivo de entrenamiento; inglés evaluado como regresion |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint se construye sobre `Qwen/Qwen3.5-2B` mediante LoRA con `lora_r` = 16, `lora_alpha` = 32, `lora_dropout` = 0.05 y modulos lineales completos (`all-linear`). Los modulos objetivo son `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` e `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, lo que indica que el adaptador cubre tanto los bloques de atencion como los modulos recurrentes o lineales del backbone. El ajuste usa KTO (`loss_type` = kto) con `beta` = 0.1, `learning_rate` = 5e-6, `lr_scheduler_type` = cosine con `scheduler_num_cycles` = 0.5, `min_lr_ratio` = 0.0, `warmup_ratio` = 0.03, `max_grad_norm` = 1.0, `weight_decay` = 0.0, `n_epochs` = 3, `per_device_batch_size` = 2, `gradient_accumulation_steps` = 2 (batch efectivo 4), semilla 22 y `train_on_inputs` = True.

Los datos de entrenamiento son 325 filas del repositorio `sanggusti/gsm8k-jv-rft-pairs` en la revision `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`, con una cobertura declarada de 0.325. La evaluacion emplea el scorer `numeric_match_locale` con temperatura de decodificacion 0.0 y 2048 tokens maximos, e informa intervalos de Wilson al 95 % frente a la referencia del modelo base fijado en el mismo split. La linea de trabajo se documenta en `configs/series/s01c_language_medium.yaml`, `data/dataset_revisions.json`, `logs/<series>/<benchmark>/<lang>/<condition>/` y `docs/experiments.md` (seccion 3).

## Capacidades

- Generacion de texto conversacional en javanés, afinada especificamente para resolver problemas aritmeticos de estilo GSM8K.
- Razonamiento matematico de nivel escolar: la evaluacion con `numeric_match_locale` mide la exactitud de la respuesta numerica final en problemas de varios pasos.
- Regresion controlada en ingles: el checkpoint mantiene y mejora ligeramente el rendimiento en GSM8K en ingles tras el ajuste en javanés.
- Ajuste por preferencias KTO con etiquetas binarias de aceptacion/rechazo sobre pares de respuestas.
- Soporte de conversacion multi-turno heredado del modelo base (tag `conversational`).
- No se declaran capacidades de vision, audio, tool calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Investigacion en alineamiento multilingue: reproducir el experimento `s01c_language_medium` con la semilla 22, el adaptador LoRA documentado y las revisiones de datos fijadas para comparar KTO frente a otros metodos en lenguas de bajos recursos.
- Evaluacion de regresion de idioma: usar el par de resultados en/`jv` (0,7983 frente a 0,7908 en ingles; 0,2828 frente a 0,2350 en javanés) como linea base del efecto de un ajuste en un idioma de bajos recursos sobre el idioma dominante del modelo base.
- Prototipado de tutoria matematica en javanés: el modelo puede generar soluciones paso a paso a problemas de aritmetica escolar con exactitud numerica verificable automaticamente, aunque con un techo de rendimiento bajo (28,3 % en el split de evaluacion).
- Generacion de datos sinteticos para ampliar `gsm8k-jv-rft-pairs`: el checkpoint puede muestrear respuestas en javanés que luego se filtran con el scorer `numeric_match_locale` para construir nuevos pares de preferencia.
- Auditoria de tecnicas de bajo rango: al estar publicados `lora_r`, `lora_alpha`, `target_modules` y la lista completa de hiperparametros, permite estudiar que modulos del backbone contribuyen a la ganancia observada en `jv`.
- Analisis de degradacion en contexto largo: con `max_length` de entrenamiento de 3072 y `max_tokens` de evaluacion de 2048, sirve para medir la perdida de exactitud al alargar las cadenas de razonamiento en javanés.

## Benchmarks y rendimiento

Datos publicados en la model card (scorer `numeric_match_locale`, temperatura 0.0, `max_tokens` 2048, intervalos de Wilson al 95 %, n = 1319 en ambos conjuntos):

| Evaluacion | Condicion | Exactitud | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0.7983 [0.776, 0.819] | 1319 | 0.7908 | +0.76 |
| jv | Checkpoint KTO nativo | 0.2828 [0.259, 0.308] | 1319 | 0.2350 | +4.78 |

Conjuntos de evaluacion: `sanggusti/gsm8k-en@675872dd` y `sanggusti/gsm8k-jv@2b92d78b`. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible, ni comparativas con modelos de terceros.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; el tamano del repositorio es de 3,9 GB, dato que no permite inferir la huella de inferencia porque el recuento de parametros no esta verificado y el repositorio puede contener adaptadores y artefactos adicionales.
- GPU recomendadas: no disponibles; al derivar de un modelo base de 2B, cabe esperar que se ejecute en GPU de consumo, pero no hay cifras confirmadas en la informacion proporcionada.
- Encaje en GPU de consumo: plausible por el tamano del modelo base (2B), no confirmado con datos de la card.
- Opciones de despliegue: transformers (libreria declarada, con `endpoints_compatible` en las etiquetas); vLLM, llama.cpp, Ollama o TGI no estan documentados para este checkpoint y no se ha publicado formato GGUF.
- Latencia y throughput: no disponibles.
- Restriccion practica: la evaluacion usa `max_tokens` 2048 y el entrenamiento `max_length` 3072, por lo que conviene reservar memoria para secuencias largas de razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (KTO sobre Qwen/Qwen3.5-2B) | Modelo base 2B, sin verificar | No disponible (entrenamiento a 3072) | GSM8K jv 0.2828; GSM8K en 0.7983 | MIT | Hugging Face, 100 descargas |
| Qwen/Qwen3.5-2B (base) | 2B, sin verificar | No disponible | GSM8K jv 0.2350; GSM8K en 0.7908 | Segun el modelo base (no disponible en esta informacion) | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | MIT (segun el patron de la serie) | No disponible en la informacion proporcionada |

No hay modelos comparables de terceros con resultados de GSM8K en javanés en la informacion disponible.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo etiqueta como `research artifact` y remite a los informes del estudio para conocer su alcance.
- Exactitud baja en javanés: 0,2828 (IC 95 % [0,259, 0,308]) sobre 1319 ejemplos; no es apto para uso educativo o productivo sin verificacion humana.
- Datos de entrenamiento muy reducidos: 325 filas con cobertura 0,325 del conjunto de pares, lo que limita la generalizacion.
- Sesgos y alucinacion: no hay evaluacion de sesgos ni de tasa de alucinacion en la informacion disponible; en problemas matematicos de varios pasos la respuesta final puede ser numericamente correcta por casualidad o erronea sin aviso.
- Cobertura idiomatica: solo javanés e inglés; no se documenta comportamiento en otras lenguas de Indonesia ni en castellano.
- Sin datos de cuantizacion: no se han publicado pesos GGUF ni versiones cuantizadas, por lo que el despliegue en CPU o en entornos con poca memoria no esta soportado oficialmente.
- Licencia MIT: permite uso comercial, pero no exime de las obligaciones de la licencia del modelo base, que no se detalla en la informacion proporcionada.
- Sin garantias de produccion: no hay informes de latencia, throughput, ni pruebas de robustez frente a entradas adversarias.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Conjunto de evaluacion en javanés: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Conjunto de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
