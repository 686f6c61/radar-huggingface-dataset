# samuelolubukun/moonshine-tiny-igbo-openbible

## Resumen

Moonshine-tiny Igbo (OpenBible Fine-Tune) es un modelo de reconocimiento automatico del habla (ASR) especializado en igbo (`ig`), una lengua tonal de la familia niger-congo hablada por unos 30 millones de personas en el sureste de Nigeria. Lo desarrolla el usuario samuelolubukun a partir del checkpoint base `UsefulSensors/moonshine-tiny` (~27 millones de parametros), un encoder-decoder transformer de Useful Sensors disenado para inferencia de baja latencia en dispositivos. El fine-tune adapta el modelo a la ortografia igbo con subpuntos (Ọnwụ) y a la armonia vocalica, anadiendo 32 tokens especificos al vocabulario del tokenizer.

El problema que resuelve es la escasez de ASR de calidad para igbo con ortografia diacritica correcta. La mayoria de sistemas multilingues neutralizan los diacriticos y los subpuntos, perdiendo informacion fonemica y tonal que en igbo es distintiva. Este modelo se entrena sobre el corpus `multilingual-tts/open-bible` (configuracion igbo), con 27.557 segmentos de audio de 16 kHz grabados en estudio, y aplica un proceso de "curacion ortografica" para corregir artefactos de OCR y tipografia en las transcripciones de referencia.

Es relevante ahora por su tamano reducido (27 M de parametros, repo de 0,1 GB) que permite despliegue en CPU y GPUs de consumo, y por publicar metricas de WER y CER con tres regimenes de normalizacion distintos, algo poco habitual en fine-tunes de lenguas africanas de bajo recursos. La licencia CC BY-NC-SA 4.0 restringe el uso comercial, lo que limita su adopcion en produccion sin un acuerdo adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Moonshine de Useful Sensors) |
| Parametros totales | 27.097.920 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana dependiente de la duracion del audio de entrada) |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors FP16/FP32 es convertible a int8/GGUF con herramientas externas |
| Idiomas soportados | igbo (`ig`) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |
| Frecuencia de muestreo | 16.000 Hz mono |
| Vocabulario extendido | 32 tokens igbo (subpuntos y tonos: `ị, ụ, ọ, ṅ`, mayusculas, tonos agudo/grave, token `<|ig|>`) |
| Modelo base | `UsefulSensors/moonshine-tiny` |
| Dataset de entrenamiento | `multilingual-tts/open-bible` (config igbo), 27.557 segmentos WAV 16 kHz |
| Pasos de entrenamiento | 5.000 (~3,05 epocas) |
| Hardware de entrenamiento | NVIDIA A10G (24 GB VRAM), FP16 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Moonshine, un encoder-decoder transformer orientado a ASR de baja latencia que procesa audio a 16 kHz y genera texto de forma autorregresiva. El fine-tune parte del checkpoint `UsefulSensors/moonshine-tiny` y anade 32 tokens al tokenizer para representar las vocales con subpunto (`ị, ụ, ọ`), la nasal velar `ṅ`, sus variantes mayusculas y combinaciones con tonos agudo y grave, ademas de un token de identificacion de idioma `<|ig|>`. Esta extension es necesaria porque el tokenizer original no cubre la ortografia Ọnwụ completa del igbo.

El entrenamiento se realizo durante 5.000 pasos (aproximadamente 3,05 epocas) con batch efectivo de 16, learning rate 5e-5 con warmup lineal, precision mixta FP16 y 4 workers de dataloader, sobre una NVIDIA A10G. La perdida de entrenamiento bajo de 2,928 a 0,2281 y la perdida de validacion final fue 0,283, sin senales de sobreajuste segun la model card. Antes del entrenamiento se aplico un proceso de "curacion ortografica" con expresiones regulares para reparar artefactos tipograficos del corpus: pronombres y preposiciones pegados (`n'ime`, `n'ụlọ`), fragmentos de particulas compuestas (`ma ọ bụ` frente a `maọbụ`) y guiones espurios en auxiliares (`na - a`, `ga - e`). Tambien se sincronizaron los volumenes de audio de forma atomica mediante un callback (`VolumeCommitCallback`). No se menciona RLHF ni DPO; el ajuste es supervisado sobre transcripciones.

## Capacidades

- Transcripcion de voz a texto en igbo con ortografia diacritica completa (subpuntos y tonos).
- Reconocimiento de habla continua a nivel de frase, no solo palabras aisladas.
- Manejo de armonia vocalica y distinciones fonemicas dependientes de subpunto (`ị/ụ/ọ/ṅ`).
- Salida con limites de palabra gramaticales gracias a la curacion de compuestos y cliticos.
- Inferencia ligera: 27 M de parametros permiten ejecucion en CPU y GPUs modestas.
- Sin soporte documentado de tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo ASR puro).
- Sin capacidades de vision, audio generativo ni modo de razonamiento explicito.
- Capacidad multilingue limitada al igbo; no se documenta transferencia a otras lenguas.

## Casos de uso

- Transcripcion de sermones y contenido religioso: el modelo se entreno sobre el corpus Open Bible igbo, por lo que transcribe con precision vocabulario y registro biblicos; util para digitalizar archivos de audio de iglesias y comunidades.
- Subtitulado automatico de videos en igbo: con 27 M de parametros se puede ejecutar en un servidor modesto o incluso en el borde para generar subtitulos de contenido educativo o divulgativo.
- Preservacion linguistica y archivo: transcripcion de grabaciones orales de hablantes nativos para construir corpus escritos con ortografia Ọnwụ correcta, algo que los ASR multilingues genericos suelen degradar.
- Herramientas de accesibilidad para hablantes de igbo: dictado y conversion de voz a texto en aplicaciones de asistencia, dado el bajo coste computacional del modelo.
- Investigacion en ASR de bajos recursos: sirve como linea base reproducible (WER 37,73 % en habla limpia normalizada) para comparar tecnicas de adaptacion en lenguas africanas.
- Preprocesamiento en pipelines de NLP: transcripcion masiva de audio igbo antes de tareas posteriores de traduccion, analisis o indexacion de contenido.
- Prototipado en dispositivos de consumo: su tamano permite integrarlo en aplicaciones de escritorio o moviles con cuantizacion adicional, aunque la licencia no comercial restringe el producto final.

## Benchmarks y rendimiento

Evaluacion sobre 100 muestras de test no vistas (hablantes y capitulos distintos), con beam search (`num_beams=5`, `repetition_penalty=1.05`, `length_penalty=1.0`, `no_repeat_ngram_size=4`):

| Metrica | Raw / Verbatim | Clean / Standardized | Diacritic & Tone-Neutralized |
|---|---|---|---|
| WER | 47,28 % | 37,73 % | 36,99 % |
| CER | 14,64 % | 12,22 % | 11,32 % |
| Alucinaciones de cita | 0 % | 0 % | 0 % |

La normalizacion "Clean / Standardized" aplica minusculas, elimina puntuacion y colapsa espacios, conservando subpuntos y diacriticos. La "Diacritic & Tone-Neutralized" aplica descomposicion NFD y elimina marcas combinantes (categoria Unicode `Mn`), convirtiendo `ị, ụ, ọ, ṅ` en `i, u, o, n`; el CER de 11,32 % equivale a 88,68 % de precision a nivel de caracter. No se han publicado comparaciones con otros modelos igbo en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 (27 M de parametros, ~54 MB de pesos mas overhead de activaciones y buffers de audio); en la practica cabe en cualquier GPU moderna.
- GPU recomendadas: no requiere GPU dedicada; una NVIDIA A10G (usada en entrenamiento) es sobredimensionada para inferencia. Cualquier GPU con 2 GB o mas es suficiente.
- Cabe en GPU de consumo: si, en cualquier modelo (GTX 1050, RTX 3050, RTX 4090) e incluso en CPU.
- Opciones de despliegue: pipelines de Transformers, vLLM no aplica de forma nativa a ASR, llama.cpp/Ollama no soportan Moonshine de forma estandar; la via documentada es `transformers` con `pipeline("automatic-speech-recognition")`.
- Latencia y throughput estimados: no disponibles en la model card; por el tamano del modelo se espera latencia de decenas de milisegundos por fragmento corto en GPU y de orden de segundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| moonshine-tiny-igbo-openbible | 27 M | 16 kHz, ventana no especificada | igbo | CC BY-NC-SA 4.0 | Hugging Face |
| UsefulSensors/moonshine-tiny (base) | ~27 M | 16 kHz | ingles principalmente | no disponible en la informacion | Hugging Face |
| Whisper tiny (OpenAI) | ~39 M | 16 kHz, ventana de 30 s | multilingue (99 idiomas, igbo con cobertura limitada) | MIT | Hugging Face, OpenAI |
| Whisper small | ~244 M | 16 kHz, ventana de 30 s | multilingue | MIT | Hugging Face |

La comparativa con Whisper se basa en caracteristicas publicas conocidas de esos modelos; no hay resultados de WER comparativos en igbo publicados en la informacion disponible. La ventaja de este fine-tune es la ortografia diacritica especifica de igbo y su licencia de pesos abiertos, frente a la licencia MIT de Whisper pero con menor especializacion linguistica.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial sin autorizacion; ademas obliga a compartir bajo la misma licencia las obras derivadas.
- WER alto en condiciones sin normalizar (47,28 % en raw/verbatim), lo que refleja dificultad con puntuacion, mayusculas y diacriticos exactos; no es adecuado para transcripcion literal sin revision.
- Entrenado sobre un unico corpus (Open Bible igbo) de dominio religioso y audio de estudio; probable degradacion en audio ruidoso, telefonico o con acentos dialectales no representados.
- Sesgo de dominio: vocabulario y estilo biblicos pueden filtrarse en transcripciones de otros contextos.
- Riesgo de alucinacion no cuantificado fuera del conjunto de test; la model card reporta 0 % de alucinaciones de cita solo en las 100 muestras evaluadas.
- Sin soporte documentado de otras lenguas ni de code-switching con ingles, frecuente en habla real nigeriana.
- No se documentan cuantizaciones oficiales ni pesos GGUF; la conversion a otros formatos queda a cargo del usuario.
- Modelo ASR puro: no realiza traduccion, resumen ni razonamiento sobre el texto transcrito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samuelolubukun/moonshine-tiny-igbo-openbible
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny
- Dataset de entrenamiento: https://huggingface.co/datasets/multilingual-tts/open-bible
- Repositorio de Moonshine (Useful Sensors): no disponible en la informacion proporcionada
- Paper de Moonshine: no disponible en la informacion proporcionada
