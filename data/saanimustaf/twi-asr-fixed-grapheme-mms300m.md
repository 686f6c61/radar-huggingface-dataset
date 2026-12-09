# saanimustaf/twi-asr-fixed-grapheme-mms300m

## Resumen

El modelo `twi-asr-fixed-grapheme-mms300m` es un ajuste fino de `facebook/mms-300m` para reconocimiento automatico del habla (ASR) en asante twi, una lengua hablada en Ghana. Lo publica el usuario saanimustaf y esta disenado como un modelo de investigacion y prueba piloto, no como un sistema listo para produccion. Su particularidad es que las transcripciones de entrenamiento se normalizaron con la herramienta twi-grapheme-fixer, lo que busca corregir la ortografia del twi antes del ajuste fino.

La arquitectura subyacente es wav2vec2 con una cabeza CTC, con 315,5 millones de parametros totales y un encoder de caracteristicas congelado durante el entrenamiento. El modelo trabaja con audio muestreado a 16 kHz y se ha entrenado sobre un subconjunto filtrado del dataset ghananlpcommunity/ghana-speech, en su configuracion Asante_Twi_twi, con unas 2.432 muestras de entrenamiento y 388 de validacion.

Su relevancia es doble: por un lado, aporta un recurso abierto (licencia MIT) para una lengua de bajos recursos como el twi; por otro, documenta de forma transparente una comparacion entre normalizacion ortografica y ortografia original, mostrando que el modelo con grafe mas corregido obtiene peor tasa de error que el modelo de referencia entrenado en las mismas condiciones. Es, por tanto, una pieza util para investigar el impacto de la normalizacion de texto en ASR de lenguas africanas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (encoder convolucional de caracteristicas + transformer + cabeza CTC) |
| Parametros totales | 315.520.720 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada determinada por la duracion del audio, no se especifica limite) |
| Tipos de cuantizacion | no disponible (el autor no documenta cuantizaciones publicadas; al ser safetensors, admite cuantizacion estandar de transformers, pero no se detalla) |
| Idiomas soportados | asante twi (`tw`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `facebook/mms-300m`, un wav2vec2 preentrenado multilingue de Meta. Sobre esa base se realiza un ajuste fino completo del transformer y de la cabeza CTC, manteniendo congelado el encoder de caracteristicas convolucional. La tarea es ASR con CTC, sin fusion con modelo de lenguaje. La tasa de aprendizaje fue 1e-4, con batch de 8 y acumulacion de gradientes de 2 (batch efectivo 16), 300 pasos de warmup, 10 epocas, FP16 y gradient checkpointing. La seleccion del mejor modelo se hizo por CER en validacion.

Los datos provienen de `ghananlpcommunity/ghana-speech`, configuracion `Asante_Twi_twi`, con un filtro de duracion minima de 1,0 segundo. Tras el filtrado quedaron unas 2.432 muestras de entrenamiento y 388 de validacion, a 16 kHz. La innovacion tecnica principal no esta en la arquitectura sino en el preprocesado: las transcripciones se normalizaron con twi-grapheme-fixer antes del entrenamiento, de modo que el modelo aprende una ortografia corregida del twi. El autor reporta que este modelo con grafe corregido obtiene peor error que el modelo de referencia con ortografia original entrenado en las mismas condiciones, lo que sugiere que la normalizacion aplicada no beneficia al sistema en este regimen de datos.

## Capacidades

- Transcripcion de voz a texto en asante twi a partir de audio a 16 kHz.
- Reconocimiento con CTC, adecuado para audio de duracion variable sin necesidad de alineamientos previos.
- Manejo de la ortografia normalizada del twi gracias al preprocesado con twi-grapheme-fixer.
- Inferencia via `transformers` con `Wav2Vec2Processor` y `Wav2Vec2ForCTC`.
- No soporta tool calling ni function calling.
- No esta disenado para razonamiento multi-paso ni uso como agente.
- Capacidad multilingue limitada al twi; no se documentan otros idiomas.
- No dispone de modo thinking, vision ni audio de salida.

## Casos de uso

- Investigacion en ASR de lenguas de bajos recursos: sirve como punto de partida reproducible para estudiar el efecto de la normalizacion ortografica en twi, comparando directamente con el modelo de ortografia original.
- Prototipado de transcripcion de entrevistas en twi: para equipos que recopilan audio de campo en Ghana y necesitan un borrador automatico antes de la revision humana, aceptando el coste de correccion por el WER elevado.
- Evaluacion comparativa de preprocesado: util para medir, con el mismo dataset y hiperparametros, si twi-grapheme-fixer mejora o empeora el CER frente a la ortografia sin normalizar.
- Generacion de subtitulos experimentales para contenido audiovisual en twi: con post-edicion humana obligatoria, dado el 61,3 % de WER reportado en validacion.
- Base para ajuste fino adicional: al estar en safetensors y con licencia MIT, puede reentrenarse con mas datos o con fusion de modelo de lenguaje para reducir errores.
- Docencia y demostraciones de ASR con wav2vec2: ejemplo sencillo de ajuste fino con encoder congelado y cabeza CTC para cursos sobre speech.
- Analisis de calidad de datos: permite cuantificar como afecta el filtrado por duracion (minimo 1 s) y la normalizacion de transcripciones al rendimiento final.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados), sobre el split de validacion de Ghana Speech (Asante Twi, config `Asante_Twi_twi`):

| Metrica | Valor |
|---|---|
| CER | 0,206 |
| WER | 0,613 |

Evolucion del entrenamiento reportada por el autor (validacion):

| Epoca | Training loss | Validation loss | CER | WER |
|---|---|---|---|---|
| 1 | 4,234 | 4,405 | 1,000 | 1,000 |
| 2 | 3,400 | 3,334 | 1,000 | 1,000 |
| 3 | 3,280 | 3,166 | 0,986 | 1,000 |
| 4 | 3,175 | 3,171 | 0,987 | 1,000 |
| 5 | 2,741 | 2,754 | 0,907 | 1,000 |
| 6 | 1,709 | 1,504 | 0,442 | 0,970 |
| 7 | 1,208 | 1,130 | 0,296 | 0,785 |
| 8 | 0,912 | 0,881 | 0,215 | 0,642 |
| 9 | 0,821 | 0,773 | 0,210 | 0,615 |
| 10 | 0,901 | 0,784 | 0,206 | 0,613 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en formato de tabla mas alla de la mencion cualitativa del autor de que este modelo supera en error al modelo de referencia con ortografia original.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: en torno a 0,7-0,9 GB para los pesos (315,5 M de parametros), mas overhead de activaciones y del procesador; en la practica, menos de 2 GB en la mayoria de configuraciones.
- En FP32: aproximadamente 1,3 GB solo de pesos, mas activaciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema, pero el modelo es pequeno y no aprovecha GPUs de gama alta.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para audio corto.
- Opciones de despliegue: `transformers` (referencia oficial), y por compatibilidad de arquitectura wav2vec2 tambien `Optimum`/ONNX y servidores de inferencia que soporten wav2vec2; no se documenta integracion especifica con vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | CER (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| twi-asr-fixed-grapheme-mms300m | 315,5 M | audio 16 kHz, duracion variable | 0,206 | MIT | Hugging Face |
| facebook/mms-300m (base) | ~315 M | audio 16 kHz | no disponible para twi en esta ficha | CC-BY-NC 4.0 (modelo base de Meta; consultar) | Hugging Face |
| Modelo de referencia con ortografia original (mismo autor, mismas condiciones) | no disponible | audio 16 kHz | mejor que 0,206 segun el autor (sin cifra exacta) | no disponible | no disponible |

No se dispone de datos numericos de otros modelos ASR para twi en la informacion proporcionada, por lo que la comparativa cuantitativa con alternativas externas queda como no disponible.

## Limitaciones y advertencias

- Modelo de investigacion y prueba piloto: el propio autor indica que no debe considerarse listo para produccion.
- Entrenado con solo unas 2.432 utterances, lo que limita la generalizacion.
- Peor tasa de error que el modelo de referencia con ortografia original entrenado en las mismas condiciones, segun el autor.
- WER de 0,613 en validacion: mas de la mitad de las palabras pueden salir mal; requiere post-edicion humana.
- Sin fusion con modelo de lenguaje, lo que penaliza la fluidez y la correccion ortografica de las salidas.
- Rendimiento degradado previsible en audio ruidoso o fuera de dominio.
- Sesgos: no documentados; al entrenar sobre un corpus de Ghana Speech, puede reflejar sesgos de hablantes, acentos y condiciones de grabacion del dataset.
- Riesgo de alucinacion: en ASR, el riesgo se traduce en sustituciones y omisiones plausibles; con CER 0,206 y WER 0,613 el riesgo es alto.
- Limitacion de idioma: solo asante twi; no cubre otras variantes del twi ni otras lenguas.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo base `facebook/mms-300m` tiene su propia licencia (CC-BY-NC 4.0), cuya compatibilidad con uso comercial debe verificarse antes de desplegar.
- Los resultados de benchmarks estan marcados como no verificados (`verified: false`) en el model-index.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saanimustaf/twi-asr-fixed-grapheme-mms300m
- Modelo base: https://huggingface.co/facebook/mms-300m
- Dataset: https://huggingface.co/datasets/ghananlpcommunity/ghana-speech
- Herramienta de normalizacion: https://github.com/GhanaOpenAI/twi-grapheme-fixer
