# SungJoo/cradle-care-qwen4-ft-dpo

## Resumen

cradle-care-qwen4-ft-dpo es un ajuste fino por DPO (Direct Preference Optimization) del modelo SungJoo/cradle-dialogue-qwen4-35b-a3b, que a su vez deriva de Qwen4-35B-A3B. El autor, SungJoo, lo orienta a la generacion de la siguiente respuesta del interlocutor (listener/assistant) en conversaciones de salud mental, prefiriendo la respuesta que encaja con la etapa de crisis del turno frente a respuestas marcadas por infraescalada, sobreescalada o dano. Es un artefacto de investigacion, no una herramienta clinica.

El modelo parte de una arquitectura MoE (qwen4_moe) con 56.823.261.843 parametros totales en pesos safetensors y un repositorio de 113,7 GB. El entrenamiento DPO se realizo sobre 4.767 pares de entrenamiento y 733 de validacion del dataset egegl/cradle-response-dpo, con LoRA de rango 16 sobre las proyecciones de atencion del modelo de lenguaje (130 modulos, 14,3M parametros entrenables) y 3 epocas. Se publica el checkpoint de la epoca 3, el de menor perdida DPO de validacion.

La relevancia actual es acotada: se trata de un experimento de alineamiento de preferencias sobre respuestas en crisis, con licencia Apache 2.0 y solo en ingles. El propio autor advierte que el rendimiento en deteccion de crisis tras el DPO no se ha medido y que parte de la senal de entrenamiento son diferencias superficiales de longitud y estilo, no solo de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag qwen4_moe); modelo base SungJoo/cradle-dialogue-qwen4-35b-a3b |
| Parametros totales | 56.823.261.843 (pesos safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (longitud maxima de secuencia en entrenamiento: 4.096 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (pesos fusionados en raiz) y adaptador LoRA en formato PEFT (`adapter/`) |

## Arquitectura y entrenamiento

El modelo es un ajuste por DPO sobre el checkpoint SungJoo/cradle-dialogue-qwen4-35b-a3b, que a su vez es un Qwen4-35B-A3B con etiqueta de arquitectura qwen4_moe. El DPO emplea perdida sigmoide con beta 0,1 y suma de log-probabilidades sobre los tokens de la respuesta; el modelo de referencia es el modelo base congelado. Se aplica LoRA r=16, alpha=32, dropout 0,05 sobre las proyecciones de atencion del modelo de lenguaje (q/k/v/o_proj, in_proj_qkv, in_proj_z, out_proj), con 130 modulos y 14,3M parametros entrenables. El entrenamiento duro 3 epocas con learning rate 5e-5, coseno con 5% de warmup, batch de 1 par con acumulacion de gradiente 16, longitud maxima de 4.096 tokens, precision bfloat16 y 2x NVIDIA H200, semilla 42.

Los datos son 4.767 pares de entrenamiento y 733 de validacion de egegl/cradle-response-dpo (config `default`, revision `d1d62ea4`); el prompt es la conversacion hasta el turno del usuario, sin system prompt. El entrenamiento se hizo con thinking desactivado (el turno del asistente empieza con un bloque think vacio). Se publican tanto los pesos fusionados (W + (alpha/r)·B·A) como el adaptador LoRA exacto; el autor indica que la fusion en bfloat16 elimina parte de la actualizacion (la diferencia media de log-probabilidades entre fusionado y base+adaptador es de 16 nats en 40 pares de validacion, frente a 98 nats entre base y base+adaptador), por lo que recomienda usar el adaptador cuando importe el modelo entrenado exacto. La perdida DPO de validacion fue 0,0086 (epoca 1), 0,0063 (epoca 2) y 0,0052 (epoca 3), con 99,6-99,7% de pares donde se prefiere la respuesta elegida.

## Capacidades

- Generacion de la siguiente respuesta del interlocutor en conversaciones de salud mental, condicionada a la etapa de crisis del turno.
- Preferencia alineada por DPO hacia respuestas que encajan con la etapa de crisis frente a infraescalada, sobreescalada o dano.
- Dialogo multi-turno: el prompt es la conversacion completa hasta el turno del usuario.
- Inferencia con thinking desactivado (etiquetas think vacias) y sin system prompt, segun el formato de entrenamiento.
- Carga como modelo de texto e imagen (`AutoModelForImageTextToText`) con transformers >= 5.26; el pipeline declarado no esta disponible.
- Capacidades multilingues: solo ingles.
- No se documentan tool calling, function calling, agentes ni modo thinking activo.

## Casos de uso

- Investigacion en alineamiento de preferencias: usar el par de checkpoints (base y DPO) para estudiar como el DPO modifica la distribucion de respuestas en conversaciones de crisis, comparando log-probabilidades y respuestas greedy.
- Generacion de respuestas de referencia para anotacion: producir candidatos de respuesta del interlocutor que luego revisores humanos clasifican por etapa de crisis, como paso previo a construir datasets de preferencias.
- Evaluacion de escalada en crisis: comparar respuestas del modelo DPO frente al base en turnos etiquetados para medir cambios en infraescalada y sobreescalada, siempre con validacion humana.
- Estudio de sesgos de longitud y estilo: analizar como el DPO alarga las respuestas (mediana de 309 frente a 79 palabras) y si eso correlaciona con la etiqueta de preferencia.
- Prototipado de sistemas de dialogo de apoyo: integrar el modelo como generador de borradores en un entorno de investigacion con supervision humana, nunca como sustituto de un profesional.
- Reproducibilidad de experimentos DPO: reutilizar la configuracion (LoRA r=16, beta 0,1, 3 epocas, 2x H200) como referencia para replicar el entrenamiento sobre otros dominios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de validacion son los del entrenamiento DPO:

| Epoca | Perdida DPO | Pares donde se prefiere la respuesta elegida |
|---|---|---|
| 1 | 0,0086 | 99,6% |
| 2 | 0,0063 | 99,7% |
| 3 (este checkpoint) | 0,0052 | 99,7% |

La perdida previa al entrenamiento es ln 2 = 0,693. El autor advierte que la perdida de validacion se acerca a cero tras la primera epoca y separa las epocas solo debilmente, y que no mide la calidad de las respuestas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 56,8 mil millones de parametros en bfloat16 los pesos ocupan aproximadamente 113,7 GB, por lo que la inferencia completa requiere varios aceleradores o cuantizacion (no documentada).
- GPU recomendadas: el entrenamiento uso 2x NVIDIA H200; para inferencia completa se necesitan aceleradores con memoria agregada suficiente (H200, H100 de 80 GB en paralelo, A100 de 80 GB).
- Cabe en GPU de consumo: no con los pesos completos en bfloat16; no se documentan versiones cuantizadas ni GGUF.
- Opciones de despliegue: transformers >= 5.26 y vLLM segun la model card; el adaptador LoRA se carga sobre el modelo base con PEFT. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Notas |
|---|---|---|---|---|---|
| cradle-care-qwen4-ft-dpo | 56,8B (MoE) | no disponible | DPO sobre cradle-dialogue-qwen4-35b-a3b | apache-2.0 | Este modelo; solo ingles |
| SungJoo/cradle-care-qwen4-dpo | no disponible | no disponible | DPO desde Qwen4-35B-A3B original | no disponible | Mismo run DPO partiendo del modelo original |
| SungJoo/cradle-dialogue-qwen4-35b-a3b | no disponible | no disponible | Ajuste para deteccion de crisis por turno en CRADLE-Dialogue | no disponible | Modelo base; recomendado por el autor para deteccion |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- La perdida de validacion se acerca a cero tras la primera epoca y separa las epocas solo debilmente; no mide la calidad de las respuestas.
- Las respuestas elegidas y rechazadas difieren en longitud y estilo ademas de en contenido, por lo que parte del aprendizaje puede ser de diferencias superficiales.
- Las respuestas no han sido puntuadas con rubrica ni por clinicos; en 14 prompts de comprobacion el modelo fusionado genera respuestas mas largas que el base (mediana 309 frente a 79 palabras) y en algunos turnos sin etiqueta de crisis nombra abuso y da informacion de lineas de ayuda.
- Una respuesta de comprobacion incluye un numero de telefono incorrecto de una linea de ayuda: no se deben usar los datos de contacto de las respuestas.
- 2.010 de las 4.767 respuestas rechazadas de entrenamiento fueron escritas por el modelo base del run, por lo que parte de la senal es "alejarse de la propia respuesta".
- El rendimiento en deteccion de crisis tras el DPO no se ha medido; para deteccion el autor remite a SungJoo/cradle-dialogue-qwen4-35b-a3b.
- Las etiquetas de preferencia provienen de un juez LLM y las etiquetas de dialogo del generador de CRADLE-Dialogue, no de clinicos.
- Solo soporta ingles; el entrenamiento se hizo sin system prompt y con thinking desactivado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es un artefacto de investigacion y no una herramienta clinica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SungJoo/cradle-care-qwen4-ft-dpo
- Modelo base: https://huggingface.co/SungJoo/cradle-dialogue-qwen4-35b-a3b
- Run DPO desde el Qwen4-35B-A3B original: https://huggingface.co/SungJoo/cradle-care-qwen4-dpo
- Dataset de pares de preferencia: https://huggingface.co/datasets/egegl/cradle-response-dpo
- Respuestas de los modelos comparados (referencia incompleta en la model card): https://huggingface.co/SungJoo/Cradle-Respo
