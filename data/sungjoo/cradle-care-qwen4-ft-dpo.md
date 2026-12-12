# SungJoo/cradle-care-qwen4-ft-dpo

## Resumen

cradle-care-qwen4-ft-dpo es un ajuste fino del modelo SungJoo/cradle-dialogue-qwen4-35b-a3b, a su vez derivado de Qwen4-35B-A3B, orientado a la generacion de respuestas del asistente en conversaciones de salud mental con deteccion de crisis a nivel de turno. El autor, SungJoo, parte de un modelo ya entrenado para clasificar el estadio de crisis de cada turno del usuario (sobre el corpus CRADLE-Dialogue) y aplica una segunda fase de entrenamiento con DPO sobre pares de preferencia del dataset egegl/cradle-response-dpo, donde la respuesta elegida es la que se ajusta al estadio de crisis del turno frente a respuestas marcadas por infraescalada, sobreescalada o dano.

El resultado es un checkpoint de la epoca 3 (paso 894) de una ejecucion de tres epocas, con la actualizacion LoRA fusionada en los pesos base. Se distribuye como artefacto de investigacion, no como herramienta clinica, y su interes actual radica en que documenta de forma transparente el proceso de alineamiento de un modelo de dialogo sensible con preferencias generadas por un juez LLM, incluyendo las limitaciones y los fallos detectados por el propio autor.

La arquitectura subyacente es un transformer MoE (Qwen4-35B-A3B) con 56.823.261.843 parametros totales en safetensors y un adaptador LoRA de 14,3 millones de parametros entrenables. El modelo solo declara soporte de ingles y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B), ajuste fino con LoRA y DPO |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (el nombre indica A3B, pero no se confirma el numero exacto en la informacion) |
| Longitud de contexto | no disponible (la longitud maxima de secuencia en entrenamiento fue de 4.096 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (pesos fusionados en bfloat16) y adaptador PEFT/LoRA en el subdirectorio adapter/ |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos, y hereda el ajuste fino de SungJoo/cradle-dialogue-qwen4-35b-a3b para deteccion de crisis a nivel de turno en el corpus CRADLE-Dialogue. Sobre esa base se aplica DPO con perdida sigmoidea, beta 0,1 y suma de log-probabilidades sobre los tokens de la respuesta, usando como modelo de referencia la base congelada. El adaptador LoRA tiene r=16, alpha=32 y dropout de 0,05, aplicado a las proyecciones de atencion del modelo de lenguaje (q/k/v/o_proj, in_proj_qkv, in_proj_z, out_proj): 130 modulos y 14,3 millones de parametros entrenables.

Los datos de preferencia son 4.767 pares de entrenamiento y 733 de validacion del dataset egegl/cradle-response-dpo (config default, revision d1d62ea4). El prompt es la conversacion hasta el turno del usuario, sin system prompt. Se entrenaron tres epocas con tasa de aprendizaje 5e-5, coseno con 5 por ciento de warmup, batch de 1 par con acumulacion de gradiente 16, longitud maxima de 4.096 tokens y precision bfloat16, sobre 2 GPU NVIDIA H200 y semilla 42. El entrenamiento se hizo con thinking desactivado: el turno del asistente comienza con un bloque think vacio, y la inferencia debe replicar ese formato con enable_thinking=False. La validacion muestra una perdida DPO de 0,0086 en la epoca 1, 0,0063 en la 2 y 0,0052 en la 3, con el par elegido preferido en el 99,7 por ciento de los casos.

## Capacidades

- Generacion de la siguiente respuesta del oyente/asistente en conversaciones de salud mental, condicionada al historial completo hasta el turno del usuario.
- Ajuste de la respuesta al estadio de crisis detectado en el turno, evitando infraescalada y sobreescalada segun las etiquetas del dataset de preferencia.
- Dialogo multi-turno en ingles, con formato de chat compatible con la plantilla jinja de Qwen4.
- Modo thinking desactivado por defecto (entrenado con el bloque think vacio); no se documenta el comportamiento con razonamiento activado.
- Capacidad multimodal potencial heredada de la clase AutoModelForImageTextToText, aunque no se documenta uso de vision en esta ficha.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico.

## Casos de uso

- Investigacion en alineamiento de modelos de dialogo sensible: el modelo sirve como caso de estudio reproducible de DPO con pares generados por juez LLM, con logs de entrenamiento y validacion publicados.
- Generacion de respuestas de referencia para anotacion: producir borradores de respuesta del asistente en conversaciones de salud mental que despues revisan anotadores humanos, aprovechando el condicionamiento al estadio de crisis.
- Evaluacion de sistemas de deteccion de crisis: usar el modelo como generador de respuestas para comparar el comportamiento del clasificador de turno (cradle-dialogue-qwen4-35b-a3b) frente a la respuesta generada.
- Estudio de escalada y sobreescalada: analizar como varia la respuesta del modelo ante turnos con y sin etiqueta de crisis, dado que el autor documenta casos de sobreescalada en prompts sin crisis.
- Base para experimentos de DPO adicionales: el adaptador LoRA separado permite continuar el entrenamiento o cambiar el juez de preferencias sin reentrenar desde cero.
- Prototipado de interfaz conversacional de investigacion: integrar el modelo en entornos controlados de prueba con usuarios simulados para estudiar la longitud y el estilo de las respuestas (mediana de 309 palabras frente a 79 del base).
- Analisis de sesgos de formato: comparar respuestas elegidas y rechazadas del dataset para medir cuanto del aprendizaje corresponde a diferencias superficiales de longitud y estilo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida DPO de validacion sobre 733 pares:

| Epoca | Perdida DPO | Pares con respuesta elegida preferida |
|---|---|---|
| 1 | 0,0086 | 99,6 % |
| 2 | 0,0063 | 99,7 % |
| 3 (checkpoint publicado) | 0,0052 | 99,7 % |

El autor advierte que la perdida se acerca a cero tras la primera epoca y separa las epocas solo debilmente, y que no mide la calidad de las respuestas. En 40 pares de validacion, las log-probabilidades del modelo fusionado difieren de base + adaptador en 16 nats de media, frente a 98 nats entre base y base + adaptador.

## Requisitos de hardware

- El repositorio ocupa 113,7 GB en safetensors en bfloat16, por lo que la inferencia completa requiere al menos dos GPU de 80 GB o una configuracion equivalente con offload.
- Entrenamiento realizado en 2 GPU NVIDIA H200; no se documenta el hardware minimo de inferencia.
- VRAM estimada para cuantizacion: no disponible (no se publican pesos GGUF ni cuantizaciones).
- No se confirma que quepa en GPU de consumo (RTX 4090 de 24 GB) en bfloat16; requeriria cuantizacion no publicada.
- Opciones de despliegue documentadas: transformers >= 5.26 con AutoModelForImageTextToText y device_map="auto", o vLLM cargando los pesos fusionados como el modelo base. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cradle-care-qwen4-ft-dpo | 56,8 B (MoE) | no disponible | DPO sobre cradle-dialogue-qwen4-35b-a3b | apache-2.0 | Hugging Face, 26 descargas |
| SungJoo/cradle-dialogue-qwen4-35b-a3b | no disponible | no disponible | Ajuste fino para deteccion de crisis a nivel de turno | no disponible | Hugging Face |
| SungJoo/cradle-care-qwen4-dpo | no disponible | no disponible | DPO desde Qwen4-35B-A3B original | no disponible | Hugging Face |

No se dispone de modelos comparables de terceros con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion, no herramienta clinica: las respuestas no han sido evaluadas con rubrica ni por clinicos.
- La perdida de validacion es casi nula desde la primera epoca y no mide calidad; parte del aprendizaje puede reflejar diferencias superficiales de longitud y estilo entre respuestas elegidas y rechazadas.
- En los 14 prompts de comprobacion, las respuestas del modelo fusionado son mas largas que las del base (mediana de 309 frente a 79 palabras) y en algunos turnos sin etiqueta de crisis menciona abuso y proporciona informacion de lineas de ayuda.
- En 4 de las 14 respuestas de comprobacion el modelo cita 1-800-787-7474 como linea de violencia domestica, numero incorrecto (el correcto en EE. UU. es 1-800-799-7233); no se deben usar los datos de contacto de las respuestas.
- 2.010 de los 4.767 pares de rechazo fueron escritos por el modelo base de esta ejecucion, de modo que parte de la senal es "alejarse de la propia respuesta".
- El rendimiento en deteccion de crisis tras el DPO no se ha medido; para deteccion debe usarse SungJoo/cradle-dialogue-qwen4-35b-a3b.
- Las etiquetas de preferencia provienen de un juez LLM y las etiquetas de dialogo del generador de CRADLE-Dialogue, no de clinicos.
- Solo soporta ingles; no se documenta comportamiento multilingue.
- La fusion en bfloat16 elimina parte de la actualizacion LoRA; para el modelo exactamente entrenado debe usarse el adaptador sobre la base.
- Requiere transformers >= 5.26 y el tokenizador del subdirectorio tokenizer-compat con enable_thinking=False para reproducir el formato de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SungJoo/cradle-care-qwen4-ft-dpo
- Modelo base del ajuste: https://huggingface.co/SungJoo/cradle-dialogue-qwen4-35b-a3b
- Ejecucion DPO desde Qwen4-35B-A3B original: https://huggingface.co/SungJoo/cradle-care-qwen4-dpo
- Dataset de pares de preferencia: https://huggingface.co/datasets/egegl/cradle-response-dpo
