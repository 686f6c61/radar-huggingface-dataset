# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r3

## Resumen

`gsm8k-id-s01c_language_medium-qwen35-2b-kto-r3` es un adaptador LoRA de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimization) sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario sanggusti como parte de un estudio de ajuste nativo de preferencias orientado a lenguas de bajos recursos (en concreto, indonesio). El checkpoint corresponde a la configuracion de serie `s01c_language_medium`, semilla 33, con el idioma de entrenamiento `id`.

El objetivo del modelo es mejorar el rendimiento en razonamiento aritmetico en indonesio (tarea GSM8K traducida) sin degradar la capacidad del modelo base en ingles. Ademas del adaptador, el autor publica datos de evaluacion con intervalos de confianza de Wilson al 95 %, lo que permite verificar la mejora respecto al base de forma cuantitativa.

Es relevante ahora porque muestra una metodologia reproducible para transferir capacidades de razonamiento matematico a idiomas de bajos recursos mediante preferencias, con un coste de entrenamiento bajo (LoRA, ~388 filas, 3 epocas) sobre un modelo de ~2B parametros, y con evaluacion dual (idioma nativo + regresion en ingles).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura `qwen3_5_text` segun tags de HF); adaptador LoRA sobre Qwen/Qwen3.5-2B |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; el autor advierte de no inferir tamano de pesos ni VRAM a partir de el) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; `max_length` de entrenamiento = 3072 tokens |
| Tipos de cuantizacion | No disponible (safetensors; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | `id` (indonesio) segun la model card; el base Qwen3.5-2B es multilingue, pero no se detalla la cobertura |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`); adaptador LoRA |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=16, alpha=32, dropout=0.05, `all-linear`, `train_on_inputs=True`) entrenado con KTO (`loss_type=kto`, beta=0.1) sobre el modelo base Qwen/Qwen3.5-2B. Los modulos objetivo incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y proyecciones lineales internas (`in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`, `out_proj`), lo que sugiere una arquitectura con proyecciones internas adicionales propias de la familia Qwen3.5. El ajuste se realizo durante 3 epocas con `batch_size` global 4 (`per_device_batch_size` 2, `gradient_accumulation_steps` 2), learning rate 5e-06 con scheduler coseno (`scheduler_num_cycles` 0.5, `warmup_ratio` 0.03), `weight_decay` 0.0, `max_grad_norm` 1.0 y `max_length` 3072.

Los datos de entrenamiento provienen del dataset `sanggusti/gsm8k-id-rft-pairs` (revision `8452b953798faa5f9a3fcbc00afdb335d270a1b3`), con 388 filas (cobertura 0.388). El autor indica que el checkpoint forma parte de un estudio de ajuste nativo de preferencias (`s01c_language_medium`) y remite a la documentacion del estudio (configuraciones, pines de datasets, exports de evaluacion y ledger de experimentos) para el alcance completo. No se detalla la composicion completa del dataset ni si hubo etapas adicionales de RLHF/DPO mas alla de KTO.

## Capacidades

- Generacion de texto conversacional (`conversational`, pipeline `text-generation`).
- Razonamiento aritmetico y resolucion de problemas matematicos tipo GSM8K, con mejora especifica en indonesio.
- Evaluacion en ingles: el checkpoint mantiene (y mejora ligeramente) el rendimiento del base en GSM8K en ingles.
- Soporte de tool calling / function calling: no disponible (no se menciona en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; la tarea GSM8K implica razonamiento multi-paso.
- Capacidades multilingues: el idioma objetivo declarado es `id`; el base Qwen3.5-2B es multilingue, pero la model card no detalla cobertura.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Evaluacion de investigacion en ajuste por preferencias: el checkpoint sirve como punto de comparacion reproducible (semilla 33, config `s01c_language_medium`) para medir el efecto de KTO frente a otros metodos en lenguas de bajos recursos.
- Razonamiento matematico en indonesio para tutoria educativa: el modelo puede resolver problemas aritmeticos de varios pasos en indonesio, con una precision medida de 0.6793 en GSM8K-id, adecuada para asistencia en ejercicios escolares.
- Generacion de datos sinteticos en indonesio: al mejorar la precision aritmetica en `id`, puede usarse para producir pares pregunta-respuesta de calidad en ese idioma para posteriores ajustes.
- Regresion de capacidades tras ajuste: el checkpoint incluye evaluacion en ingles (0.7983 en GSM8K-en), lo que permite usarlo como referencia para detectar olvido catastrofico al adaptar modelos a nuevos idiomas.
- Integracion en pipelines de `transformers`: al ser un adaptador LoRA con licencia MIT y formato safetensors, se puede cargar sobre Qwen/Qwen3.5-2B en entornos de investigacion con recursos limitados.
- Prototipado de asistentes conversacionales en indonesio: con `max_length` de entrenamiento de 3072 tokens, es adecuado para conversaciones de contexto medio en ese idioma.
- Comparacion de metodos de preferencia (KTO vs. otros): el ledger del estudio y los exports de evaluacion permiten reproducir y contrastar resultados entre configuraciones.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale` (principal), temperatura de decodificacion 0.0 y max tokens 2048. Intervalos de Wilson al 95 %. La referencia base es el modelo base evaluado en el mismo split; delta = checkpoint menos base en puntos de precision.

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0.7983 [0.776, 0.819] | 1319 | 0.7908 | +0.76 | `sanggusti/gsm8k-en@7b1298ef` |
| id | Checkpoint KTO nativo | 0.6793 [0.654, 0.704] | 1319 | 0.6619 | +1.74 | `sanggusti/gsm8k-id@4123fdb5` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El autor advierte explicitamente de no inferir tamano de pesos ni VRAM a partir del recuento de parametros del repo. El tamano del repo es de 3.9 GB (incluye adaptador y artefactos del estudio).
- GPU recomendadas: no disponible en la model card. Al ser un adaptador LoRA sobre un modelo de ~2B, en principio es desplegable en GPU de consumo, pero no se proporcionan recomendaciones concretas.
- Cabe en GPU de consumo: no confirmado por el autor; el modelo base Qwen/Qwen3.5-2B es de ~2B parametros, lo que sugiere viabilidad en GPUs de consumo con cuantizacion, pero no hay datos verificados en la informacion disponible.
- Opciones de despliegue: `transformers` (libreria declarada), con compatibilidad de endpoints (`endpoints_compatible` en tags). No se listan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. El unico punto de comparacion documentado es el modelo base Qwen/Qwen3.5-2B, frente al que el checkpoint mejora +1.74 puntos en GSM8K-id y +0.76 puntos en GSM8K-en.

| Modelo | Parametros | Contexto | GSM8K-id | GSM8K-en | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gsm8k-id-s01c_language_medium-qwen35-2b-kto-r3 | No disponible (base ~2B) | No disponible | 0.6793 | 0.7983 | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | ~2B (segun nombre) | No disponible | 0.6619 | 0.7908 | No disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Artefacto de investigacion: el autor lo declara explicitamente como `Research artifact` y remite a los informes del estudio para el alcance; no esta pensado como modelo de produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la model card; al ser un modelo de ~2B y estar ajustado en un dominio acotado (GSM8K en indonesio), el riesgo de errores en otros dominios es relevante.
- Limitaciones de contexto o idioma: el idioma objetivo es `id`; no se detalla cobertura multilingue del checkpoint. El contexto maximo de entrenamiento es 3072 tokens, pero no se declara la longitud de contexto soportada en inferencia.
- Restricciones de licencia: MIT, permisiva para uso comercial; no obstante, el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe verificarse por separado.
- Caveats para produccion: el recuento de parametros del repo no esta verificado y el autor advierte de no inferir tamano de pesos ni VRAM a partir de el; el dataset de entrenamiento tiene solo 388 filas; la evaluacion se limita a GSM8K en `en` e `id` con 1319 ejemplos por split; no hay datos de latencia, throughput ni cuantizaciones disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r3
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs (revision `8452b953798faa5f9a3fcbc00afdb335d270a1b3`)
- Dataset de evaluacion (indonesio): https://huggingface.co/datasets/sanggusti/gsm8k-id (revision `4123fdb5`)
- Dataset de evaluacion (ingles): https://huggingface.co/datasets/sanggusti/gsm8k-en (revision `7b1298ef`)
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Referencias del estudio citadas en la model card: `configs/series/s01c_language_medium.yaml`, `data/dataset_revisions.json`, `logs/<series>/<benchmark>/<lang>/<condition>/`, `docs/experiments.md` (seccion 3)
