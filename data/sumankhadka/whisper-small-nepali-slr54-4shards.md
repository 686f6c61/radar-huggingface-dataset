# sumankhadka/whisper-small-nepali-slr54-4shards

## Resumen

Whisper Small Nepali (OpenSLR SLR54, 4 shards) es un ajuste fino del modelo `openai/whisper-small` de OpenAI para reconocimiento automatico del habla (ASR) en nepalí, con salida en escritura devanagari. Lo desarrolla sumankhadka dentro del proyecto Nepali Voice Lab, una iniciativa de investigacion abierta sobre tecnologia del habla en nepalí. El modelo resuelve el problema de la transcripcion automatica de audio en nepalí, un idioma con pocos recursos en comparacion con las lenguas mayoritarias, y sustituye a una version anterior entrenada con un solo shard (~8 horas de audio).

El modelo parte de la arquitectura encoder-decoder transformer de Whisper Small, con 241,7 millones de parametros reales en pesos safetensors, y se ha entrenado sobre aproximadamente 32 horas de habla leida procedentes de los shards 0 a 3 del corpus OpenSLR SLR54. La ventana de contexto de audio es de 30 segundos por defecto, procesando audio mono remuestreado a 16 kHz.

Su relevancia actual radica en que reduce el error de caracter del 10,3 % al 6,5 % respecto a la version de un solo shard, con un 51,8 % de transcripciones exactas sobre un conjunto de prueba de hablantes no vistos, y elimina por completo los bucles de salida que afectaban al modelo base en nepalí. Es una pieza util para prototipado e investigacion de ASR en nepalí, aunque limitada a dominios de habla leida y frases cortas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small) |
| Parametros totales | 241.734.912 (dato real de safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por defecto; soporta chunking con `chunk_length_s=30` para audio largo |
| Tipos de cuantizacion | No disponible (repo en safetensors; no se documentan variantes GGUF ni otras) |
| Idiomas soportados | Nepalí (ne), salida en devanagari |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `openai/whisper-small`, un transformer encoder-decoder con 244 millones de parametros nominales que procesa audio en ventanas de 30 segundos y genera transcripciones autoregresivamente. Se fija el token de idioma `ne` y la tarea `transcribe`. No se introduce ninguna innovacion arquitectonica respecto al modelo base: el trabajo se centra en el ajuste fino supervisado sobre datos de habla nepalí.

El entrenamiento utilizo los shards 0 a 3 del corpus OpenSLR SLR54 (~157k utterances en total, de los cuales se emplearon 32.924 utterances de entrenamiento, 3.807 de validacion y 2.791 de prueba, con 436 hablantes en entrenamiento y 39 en prueba). Los splits se asignaron por hablante mediante un hash estable del identificador anonimizado (80/10/10), garantizando que ningun hablante de prueba aparezca en entrenamiento. Se realizaron 6.000 pasos (~2,9 epocas) con batch de 16, AdamW, tasa de aprendizaje 1e-5, schedule lineal, 200 pasos de warmup y semilla 42, en precision mixta fp16 con gradient checkpointing sobre una unica NVIDIA T4 durante 240 minutos. La seleccion del modelo se hizo por menor CER de validacion (paso 6000, con CER de validacion del 6,2 % y WER del 24,4 %). No se documenta RLHF ni DPO.

## Capacidades

- Transcripcion de voz a texto en nepalí con salida en escritura devanagari.
- Reconocimiento de habla leida de frase corta (~3,5 s de media) y audio de hasta 30 segundos por ventana.
- Procesamiento de audio largo mediante chunking (`chunk_length_s=30`).
- Manejo de hablantes no vistos en entrenamiento (evaluacion con separacion por hablante).
- Generacion de transcripciones sin bucles de salida (0 % de salidas en bucle en el conjunto de prueba).
- Capacidad de producir digitos o palabras para numeros hablados, con cierta inconsistencia.
- No soporta tool calling, function calling, agentes, vision, audio de entrada mas alla de ASR ni modo de razonamiento explicito.

## Casos de uso

- Prototipado de asistentes de voz en nepalí: el modelo transcribe frases cortas y claras con un CER del 6,5 %, adecuado para demos y validacion de concepto de interfaces de voz.
- Subtitulado de audios de habla leida: para grabaciones de locucion, narracion o material educativo en nepalí de menos de 30 segundos por segmento, con chunking para piezas mas largas.
- Investigacion en ASR de bajos recursos: sirve como linea base reproducible para comparar tecnicas de ajuste fino sobre SLR54 con separacion por hablante.
- Transcripcion de encuestas o entrevistas estructuradas: en dominios de habla leida y con revisión humana, util para digitalizar respuestas grabadas.
- Generacion de corpus anotados: permite pre-anotar audio nepalí para su posterior correccion manual, acelerando la creacion de datasets.
- Integracion en pipelines de Hugging Face: al ser compatible con `transformers` y endpoints, se puede desplegar como servicio de transcripcion en prototipos web o moviles.
- Evaluacion comparativa de modelos Whisper en nepalí: su model-index y sus metricas por hablante facilitan la comparacion con el modelo base y con la version de un solo shard.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el conjunto de prueba con separacion por hablante de OpenSLR SLR54:

| Modelo | WER (%) | CER (%) | Salidas en bucle (%) | Utterances exactas (%) |
|---|---|---|---|---|
| `openai/whisper-tiny` (zero-shot) | 213,1 | 152,1 | 2,7 | 0 |
| `openai/whisper-small` (zero-shot) | 243,5 | 134,1 | 9,5 | 0,6 |
| `whisper-small-nepali-slr54` (1 shard, ~8 h) | 36,8 | 10,3 | 0 | 34,3 |
| Este modelo (4 shards, ~32 h) | 24,0 | 6,5 | 0 | 51,8 |

Metricas detalladas del model-index:

| Conjunto | Utterances | WER normalizado (%) | CER normalizado (%) | WER estricto (%) | CER estricto (%) |
|---|---|---|---|---|---|
| Shard 0 (39 hablantes no vistos) | 703 | 24,04 | 6,47 | 24,23 | 6,52 |
| Shards 0-3 (39 hablantes no vistos) | 2.791 | 25,03 | 6,44 | No disponible | No disponible |

El CER por hablante en prueba oscila entre el 0,8 % y el 13,4 %, con mediana del 6,3 %. Respecto al modelo de un solo shard, el CER cae un 37 % (10,3 % a 6,5 %) y 37 de los 39 hablantes de prueba mejoran.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp16 para los 241,7 millones de parametros, mas el overhead del pipeline y del audio; en la practica cabe en GPUs de 4-6 GB.
- GPU recomendadas: NVIDIA T4 (la usada en entrenamiento), RTX 3060, RTX 4060, RTX 4090, A100 o H100; cualquier GPU con al menos 4 GB de VRAM es suficiente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 30/40 series, incluso modelos de gama baja).
- Opciones de despliegue: `transformers` con pipeline de `automatic-speech-recognition`, endpoints de Hugging Face, y potencialmente llama.cpp/Ollama si se generan pesos GGUF (no documentado en el repo).
- Latencia y throughput: no disponible. El entrenamiento requirio 240 minutos en una T4 para 6.000 pasos, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER/CER en nepalí (SLR54) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (4 shards) | 241,7 M | 30 s audio | 24,0 % WER / 6,5 % CER | CC BY-SA 4.0 | Hugging Face |
| `sumankhadka/whisper-small-nepali-slr54` (1 shard) | ~244 M | 30 s audio | 36,8 % WER / 10,3 % CER | CC BY-SA 4.0 | Hugging Face |
| `openai/whisper-small` (zero-shot) | ~244 M | 30 s audio | 243,5 % WER / 134,1 % CER | MIT (modelo base) | Hugging Face |
| `openai/whisper-tiny` (zero-shot) | ~39 M | 30 s audio | 213,1 % WER / 152,1 % CER | MIT (modelo base) | Hugging Face |

La comparacion se limita a variantes de Whisper evaluadas sobre el mismo split de SLR54; no se dispone de datos de otros modelos ASR en nepalí en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio restringido: entrenado solo con frases leidas cortas (~3,5 s) grabadas por crowdsourcing; se esperan tasas de error mayores en habla conversacional, audio largo, grabaciones con ruido, cambio de codigo con ingles y dialectos infrarrepresentados en SLR54.
- El WER (24 %) es mucho mayor que el CER (6,5 %) porque un solo caracter erroneo (marca de longitud vocalica, consonante confundible como ख/क o थ/त, o un limite de palabra mal segmentado) invalida la palabra completa; muchas "errores" son variantes ortograficas comprensibles.
- Inconsistencia en numeros: los numeros hablados a veces se escriben como digitos (por ejemplo, "चार" como "४") o se transcriben mal; las transcripciones de SLR54 no son coherentes al respecto.
- Variacion por hablante: el CER de prueba por hablante va del 0,8 % al 13,4 % (mediana 6,3 %).
- Escala limitada: solo se usaron 4 de los 16 shards de SLR54; no debe emplearse en transcripcion de alto riesgo (medico, legal, emergencias) sin revision humana.
- Las metricas proceden de un split propio del proyecto y no son directamente comparables con cifras publicadas en otros conjuntos de prueba en nepalí.
- Licencia CC BY-SA 4.0: permite uso comercial pero obliga a compartir las obras derivadas bajo la misma licencia y a atribuir; conviene revisar las implicaciones para productos propietarios.
- Riesgo de alucinacion y de salidas incorrectas en audio fuera de dominio, aunque el modelo elimina los bucles de token que afectaban al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sumankhadka/whisper-small-nepali-slr54-4shards
- Modelo predecesor (1 shard): https://huggingface.co/sumankhadka/whisper-small-nepali-slr54
- Demo en el navegador: https://huggingface.co/spaces/sumankhadka/nepali-speech-to-text
- Corpus OpenSLR SLR54: https://www.openslr.org/54/
- Modelo base: https://huggingface.co/openai/whisper-small
- Paper de Whisper (arXiv:2212.04356): https://arxiv.org/abs/2212.04356
