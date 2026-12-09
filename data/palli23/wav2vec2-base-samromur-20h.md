# palli23/wav2vec2-base-samromur-20h

## Resumen

wav2vec2-base-samromur-20h es un modelo de reconocimiento automatico del habla (ASR) en islandes, desarrollado por Páll Rúnarsson en el HUMI Laboratory (Language and Voice Laboratory) de la Universidad de Reikiavik. Se trata de un ajuste fino del checkpoint base de wav2vec2 (94 millones de parametros) sobre un subconjunto anidado de 20 horas del corpus Samrómur, que forma parte de la familia de checkpoints de escalado del articulo "Scaling Smaller ASR Models Against Multilingual ASR Giants" (en revision para ICASSP 2027).

El modelo aborda un problema clasico de las lenguas de bajos recursos: demostrar hasta que punto un modelo acustico pequeno y especializado puede competir con sistemas multilingues de gran tamano cuando se dispone de pocos datos etiquetados. Al estar ajustado exclusivamente sobre 20 horas de audio islandes, sirve como punto de referencia en la curva de escalado de datos que el articulo evalua.

Es relevante ahora porque forma parte de un conjunto coordinado de checkpoints (con distintos volumenes de datos de entrenamiento) que permiten estudiar empiricamente la relacion entre horas de audio y calidad de transcripcion para el islandes, un idioma con cobertura limitada en los sistemas ASR comerciales. El modelo se distribuye con licencia CC BY-SA 4.0 en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer convolucional + encoder Transformer) |
| Parametros totales | 94.402.472 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | islandes (is) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del checkpoint base de wav2vec2 (94M de parametros), una arquitectura compuesta por un extractor de caracteristicas convolucional que procesa la onda de audio cruda y un encoder Transformer que produce representaciones contextualizadas del habla. Sobre esta base se realiza un ajuste fino supervisado para la tarea de reconocimiento del habla en islandes.

El entrenamiento se llevo a cabo sobre un subconjunto anidado de 20 horas del pool de escalado principal Miljón/samromur-500h. El autor no detalla en la model card el numero total de tokens de audio, la composicion exacta del dataset ni si se aplicaron tecnicas de aumento de datos, decodificacion especulativa o ajuste con RLHF (no aplicable en ASR). Tampoco se especifican hiperparametros de entrenamiento ni la estrategia de tokenizacion (probablemente vocabulario de caracteres o BPE a nivel de fonema, pero no se confirma). Para la metodologia completa y los resultados de WER/CER se remite al articulo asociado, aun en revision.

## Capacidades

- Transcripcion de voz a texto en islandes sobre audio de dominio general.
- Reconocimiento del habla con modelos acusticos ligeros (94M de parametros), adecuado para despliegue con recursos limitados.
- Punto de referencia en estudios de escalado de datos: permite comparar el efecto de 20 horas frente a otros checkpoints de la misma familia.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente acustico.
- No dispone de capacidades multilingues: el vocabulario y el ajuste estan restringidos al islandes.
- No incorpora vision, audio generativo ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en ASR de bajos recursos: utilizar el checkpoint como punto de la curva de escalado para medir como varia el WER al aumentar las horas de entrenamiento en islandes.
- Transcripcion de entrevistas o notas de voz en islandes en entornos con GPU modesta, gracias a los 94M de parametros.
- Generacion de subtitulos para contenido audiovisual islandes en pipelines internos, con revision humana posterior por la licencia share-alike.
- Baseline para comparativas academicas: enfrentar este modelo de 20 horas contra sistemas multilingues grandes (Whisper, MMS) en el mismo conjunto de evaluacion islandes.
- Prototipado de asistentes de voz en islandes dentro de entornos de investigacion, usando el modelo como componente ASR inicial.
- Ajuste fino posterior (continued fine-tuning) sobre dominios especificos (medico, legal) partiendo de este checkpoint como inicializacion.
- Evaluacion de robustez acustica: analizar el comportamiento del modelo con vocabulario limitado o ruido de fondo en condiciones controladas de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al articulo "Scaling Smaller ASR Models Against Multilingual ASR Giants" (en revision para ICASSP 2027) para los valores de WER y CER, pero no incluye cifras concretas en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,4 GB (94M de parametros x 4 bytes); en fp16, unos 0,2 GB.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) e incluso en CPU para audios cortos.
- GPU recomendadas para procesamiento por lotes: RTX 3090/4090, A10, A100 o H100 si se necesita alto throughput.
- Opciones de despliegue: transformers (pipeline de automatic-speech-recognition), vLLM no aplica (no es un modelo generativo de texto), llama.cpp no aplica; se puede servir con FastAPI o TorchServe envolviendo el pipeline de transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wav2vec2-base-samromur-20h | 94M | no disponible | islandes | CC BY-SA 4.0 | Hugging Face |
| wav2vec2-base (facebook) | 94M | no disponible | multilingue (preentrenamiento) | Apache 2.0 | Hugging Face |
| Whisper small | 244M | 30 s de audio | multilingue (99 idiomas) | MIT | Hugging Face / OpenAI |
| MMS (facebook/mms-1b-all) | ~1B | no disponible | 1000+ idiomas | CC BY-NC 4.0 | Hugging Face |

La comparacion de rendimiento (WER/CER) no esta disponible en la informacion proporcionada. La ventaja principal de este checkpoint frente a alternativas multilingues es su tamano reducido y su especializacion en islandes; la desventaja es la ausencia de cifras publicadas y la licencia share-alike, que limita su uso comercial sin compartir derivados.

## Limitaciones y advertencias

- Entrenado solo con 20 horas de audio: la cobertura de acentos, dominios y condiciones acusticas es limitada, con riesgo elevado de errores fuera del dominio de Samrómur.
- Restringido al islandes; no transcribe otros idiomas ni cambia de idioma dinamicamente.
- No se han publicado cifras de WER/CER en la model card, por lo que el rendimiento real debe validarse antes de usarlo en produccion.
- Sesgos desconocidos: no se documenta la composicion demografica de los hablantes del corpus, lo que puede introducir sesgos de edad, genero o region.
- La licencia CC BY-SA 4.0 obliga a atribuir y a compartir bajo la misma licencia cualquier obra derivada, lo que puede ser incompatible con productos comerciales cerrados.
- Alucinacion en ASR: en segmentos con ruido o silencio el modelo puede generar transcripciones plausibles pero incorrectas; se recomienda umbral de confianza y revision humana.
- No es un modelo generativo: no admite instrucciones en lenguaje natural ni tool calling.
- El repositorio ocupa 61,6 GB, muy por encima de lo esperado para 94M de parametros, lo que sugiere la presencia de artefactos adicionales (checkpoints intermedios, optimizador, etc.); conviene revisar los archivos antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/palli23/wav2vec2-base-samromur-20h
- Corpus Samrómur (referencia del dataset): https://samromur.is
- Articulo asociado (en revision, ICASSP 2027): no disponible enlace directo en la informacion proporcionada
- Glóð (financiador): https://glod.ai
- wav2vec2 base original: https://huggingface.co/facebook/wav2vec2-base
