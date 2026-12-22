# sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-dpo-r8

## Resumen

Checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti como parte de un estudio de ajuste nativo de preferencias (`s01c_language_medium`). El objetivo concreto es mejorar el rendimiento en tareas de razonamiento matematico (GSM8K) en idioma balines (`ban`), un idioma de bajos recursos, sin degradar significativamente el rendimiento en ingles.

Se trata de un adaptador LoRA (r=16, alpha=32) entrenado sobre 364 pares de preferencia del dataset `sanggusti/gsm8k-ban-rft-pairs`, con 3 epocas y una longitud maxima de 3072 tokens. El checkpoint es un artefacto de investigacion: su relevancia radica en documentar el efecto de DPO sobre un modelo de 2B parametros en un idioma de bajos recursos, con evaluacion controlada frente al modelo base en el mismo split.

El resultado principal es una mejora de +2,81 puntos de exactitud numerica en balines (de 0,1827 a 0,2108) y de +0,76 puntos en ingles (de 0,7908 a 0,7983), lo que sugiere que el ajuste no provoca olvido catastrofico en la tarea de control en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, `qwen3_5_text`), adaptador LoRA sobre modelo base |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; tamano del repo 3,9 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (longitud maxima de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Balines (`ban`); evaluado tambien en ingles (`en`) como control de regresion |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y aplica un adaptador LoRA con rango 16, alpha 32 y dropout 0,05 sobre todos los modulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`), lo que indica que el modelo base incorpora capas con proyecciones de estado tipo Mamba/SSM o hibridas junto con atencion estandar. El entrenamiento usa DPO con perdida sigmoide (`beta` = 0,1), tasa de aprendizaje 5e-06 con scheduler coseno, 3 epocas, batch efectivo de 16 (batch 4 x acumulacion 4), `max_grad_norm` 1,0, `warmup_ratio` 0,03 y truncado `keep_end`. Se entrena sobre las entradas (`train_on_inputs: True`), lo cual es relevante para el calculo de la perdida DPO.

Los datos de entrenamiento son 364 filas del dataset `sanggusti/gsm8k-ban-rft-pairs` (revision `c8727510c990e33585e938b9f9c8461d2ec12a66`), con cobertura 0,364. La evaluacion se realiza con el scorer `numeric_match_locale`, temperatura de decodificacion 0,0 y maximo de 2048 tokens generados, con intervalos de confianza Wilson al 95 % sobre 1319 ejemplos.

## Capacidades

- Generacion de texto conversacional en balines y en ingles.
- Razonamiento matematico de nivel escolar (GSM8K) con respuesta numerica verificable.
- Ajuste de preferencias orientado a mejorar la exactitud numerica en un idioma de bajos recursos.
- Capacidad multilingue limitada: el entrenamiento se centra en `ban`, con evaluacion de regresion en `en`.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- No se documenta soporte de etiquetas think en la informacion disponible.

## Casos de uso

- Investigacion sobre ajuste de preferencias en idiomas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 88, configuracion `s01c_language_medium`) para medir el efecto de DPO sigmoide frente a otros metodos sobre el mismo modelo base.
- Evaluacion de regresion multilingue: util para comprobar que el ajuste en balines no degrada el rendimiento en ingles, con datos de control sobre 1319 ejemplos.
- Generacion de respuestas matematicas en balines para benchmarks academicos: el modelo produce respuestas numericas evaluables con `numeric_match_locale`, adecuado para pipelines de evaluacion automatizada.
- Estudio de olvido catastrofico: al comparar la exactitud en ingles antes y despues del ajuste (+0,76 puntos), sirve para analizar si el DPO sobre un idioma de bajos recursos afecta a capacidades previas.
- Base para experimentos de destilacion o ajuste adicional: el adaptador LoRA puede fusionarse o combinarse con otros adaptadores en estudios de composicion de preferencias.
- Prototipado de asistentes conversacionales en balines: aunque con exactitud limitada (0,2108 en GSM8K balines), permite explorar respuestas en un idioma con escasa cobertura en modelos comerciales.

## Benchmarks y rendimiento

| Eval | Condicion | Exactitud | n | Base | Delta |
|---|---|---|---|---|---|
| ban | Checkpoint DPO sigmoide nativo | 0,2108 [0,190; 0,234] | 1319 | 0,1827 | +2,81 |
| en | Regresion en ingles, checkpoint DPO | 0,7983 [0,776; 0,819] | 1319 | 0,7908 | +0,76 |

Intervalos de confianza Wilson al 95 %. Evaluacion con temperatura 0,0 y maximo de 2048 tokens. Datos de evaluacion: `sanggusti/gsm8k-ban@cfd6043c` y `sanggusti/gsm8k-en@675872dd`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada (el tamano del repo es 3,9 GB, pero el recuento de parametros no esta verificado y no se debe inferir de ese dato).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: transformers (libreria declarada); el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K ban | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-ban-s01c_language_medium-qwen35-2b-dpo-r8 | No disponible | No disponible | 0,2108 | MIT | Hugging Face (50 descargas) |
| Qwen/Qwen3.5-2B (base) | No disponible | No disponible | 0,1827 | No disponible en esta ficha | Hugging Face |
| Alternativas de ajuste DPO sobre Qwen3.5-2B | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion documentada es frente al modelo base en el mismo split y con el mismo scorer. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la model card indica explicitamente "Research artifact; see the study reports for scope". No esta pensado para produccion.
- Exactitud baja en la tarea objetivo: 0,2108 en GSM8K balines, lo que implica que aproximadamente 4 de cada 5 respuestas no coinciden numericamente con la referencia.
- Datos de entrenamiento muy reducidos: 364 filas con cobertura 0,364, lo que limita la generalizacion.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; el modelo base de 2B parametros presenta riesgo de respuestas incorrectas en razonamiento matematico.
- Cobertura idiomatica limitada: solo se documenta balines y evaluacion de control en ingles; no hay datos de otros idiomas.
- Licencia MIT: permite uso comercial, pero el caracter de artefacto de investigacion desaconseja su despliegue sin evaluacion adicional.
- No se documentan cuantizaciones, requisitos de hardware ni opciones de despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-dpo-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-ban-rft-pairs
- Dataset de evaluacion (balines): https://huggingface.co/datasets/sanggusti/gsm8k-ban
- Dataset de evaluacion (ingles): https://huggingface.co/datasets/sanggusti/gsm8k-en
