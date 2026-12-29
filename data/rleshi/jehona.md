# rleshi/jehona

## Resumen

Jehona es un modelo de reconocimiento automático del habla (ASR) especializado en albanés (`sq`), desarrollado por el autor de Hugging Face `rleshi` en colaboración con el movimiento de protesta albanés Flamingo Revolution. Se trata de un ajuste fino (fine-tuning) de Cohere Transcribe 2.0, un modelo de transcripción que originalmente no cubría albanés, entrenado con 882 horas de grabaciones públicas con transcripciones y posteriormente refinado con 4,5 horas transcritas palabra por palabra por unos 50 voluntarios.

El modelo resuelve la falta de sistemas ASR de calidad para albanés, incluyendo variantes como el guego (Gheg) y el arbëresh, con soporte para marcas de tiempo a nivel de palabra. Con aproximadamente 2.147 millones de parámetros y un tamaño de repositorio de 4,3 GB, se distribuye en formato safetensors bajo licencia MIT con condición de atribución.

Su relevancia radica en que reduce la tasa de error de palabras (WER) a un 18,0 % en un conjunto de 322 clips de televisión, vídeo online y grabaciones callejeras, frente al 22,8 % del modelo base sin ajuste y al 54,7 % de Whisper large-v3 en el mismo conjunto, con un coste de 39 segundos por hora de audio en una RTX 5090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de secuencia a secuencia para ASR basado en Cohere Transcribe 2.0 (transformer encoder-decoder, segun la libreria `transformers`) |
| Parametros totales | 2.147.268.983 (~2,15 mil millones) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (la model card indica clips de hasta 30 segundos con Transformers; la libreria `jehona` acepta grabaciones de cualquier longitud) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Albanés (`sq`), guego (`aln`), arbëresh (`aae`) |
| Licencia | MIT con credito obligatorio (`mit-with-credit`; MIT + condicion de atribucion para productos y servicios) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Jehona parte de Cohere Transcribe 2.0 (licencia Apache 2.0), un modelo de transcripción de aproximadamente 2,15 mil millones de parámetros que no conocía el albanés. El entrenamiento se realizó en dos fases: primero, con 882 horas de grabaciones públicas con transcripciones, y después con 4,5 horas de clips transcritos palabra por palabra por unos 50 voluntarios. Los pesos publicados son el promedio de nueve ejecuciones de ajuste fino.

La composición de los datos de entrenamiento es la siguiente: 512 horas de grabaciones del Parlamento de Albania emparejadas con transcripciones oficiales, 296 horas de WorldSpeech (parlamentos de Albania y Kosovo), 35 horas de Common Voice (albanés estándar y guego espontáneo, usadas tres veces), 30 horas de vídeos de YouTube con subtítulos escritos por personas, 9 horas del corpus Omnilingual ASR (arbëresh y guego) y 4,5 horas de clips propios. Aunque los clips propios son la parte más pequeña, su incorporación redujo la tasa de error del 22,8 % al 18,0 % en 1.432 clips de evaluación. Para medir el rendimiento se reservaron otros 322 clips (59 minutos), con al menos dos personas trabajando en cada uno. No se menciona el uso de RLHF o DPO en la información disponible.

## Capacidades

- Transcripción automática de voz a texto en albanés, guego y arbëresh.
- Marcas de tiempo a nivel de palabra (`word-timestamps`).
- Transcripción de grabaciones de cualquier longitud mediante la libreria `jehona`, que detiene el modelo cuando empieza a repetirse.
- Procesamiento de clips de hasta 30 segundos directamente con Transformers (`AutoModelForSpeechSeq2Seq`).
- Manejo de audio desde narración limpia hasta grabaciones callejeras ruidosas.
- No soporta identificación de hablantes ni transcripción en tiempo real.
- No dispone de capacidades de visión, audio generativo ni tool calling.

## Casos de uso

- Transcripción de sesiones parlamentarias: el modelo se entrenó con 808 horas de grabaciones parlamentarias de Albania y Kosovo, por lo que es adecuado para convertir actas y debates oficiales en texto con marcas de tiempo.
- Subtitulado de vídeo en YouTube e internet: las marcas de tiempo por palabra permiten generar subtítulos sincronizados para contenido en albanés, aunque la model card advierte de una tasa de error del 25 % en vídeos de YouTube.
- Primeros pasos en el periodismo albanés: la libreria `jehona` procesa entrevistas largas sin límite de duración y detiene las repeticiones, útil para redactar borradores a partir de grabaciones de entrevistas.
- Corridas de investigación sobre el guego y el arbëresh: es uno de los pocos modelos ASR que cubre estas variantes, lo que permite estudios lingüísticos y transcripciones de corpus dialectales.
- Transcripción sin conexión en portátil: con aproximadamente 40 minutos por hora de audio en un procesador de portátil, sirve para transcribir grabaciones en equipos sin GPU.
- Atención social o de servicios públicos en Albania: se puede desplegar como API de transcripción para tomar notas de llamadas o visitas, siempre con revisión humana por los errores en nombres y palabras raras.
- Archivado de patrimonio oral albanés: la transcripción de grabaciones históricas o comunitarias, incluidas variedades arbëresh, puede hacerse con la libreria `jehona`, revisando manualmente los resultados antes de publicarlos.
- Generación de datasets en albanés: sus transcripciones y marcas de tiempo facilitan la creación de corpus etiquetados para entrenar otros modelos.

## Benchmarks y rendimiento

Tasa de error de palabras (WER) medida en 322 clips de televisión, vídeo online y grabaciones callejeras (menor es mejor):

| Modelo | Tasa de error |
|---|---:|
| Jehona | 18,0 % |
| Jehona antes del ajuste fino con clips propios | 22,8 % |
| Rapsod Small | 32,0 % |
| Omnilingual ASR 7B | 34,5 % |
| Whisper large-v3 | 54,7 % |

La model card aclara que los modelos públicos se muestran en su mejor forma, pero no habían visto clips de este tipo, por lo que la comparación justa es con la segunda fila (Jehona antes del ajuste). Además, la model card indica que la narración limpia alcanza un 5 % de errores, mientras que programas de televisión, películas y entrevistas de YouTube se quedan en el 25 %.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Con 2,15 mil millones de parámetros en safetensors, el repositorio ocupa 4,3 GB; en fp16 serían unos 4,3 GB de pesos, aunque no se detalla la cuantización.
- GPU recomendada: RTX 5090, según el dato de rendimiento de la model card (39 segundos por hora de audio).
- Cabe en GPU de consumo: sí, cualquier GPU con al menos 6-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4070, RTX 4090), aunque la model card no lo confirma de forma explícita.
- En CPU: aproximadamente 40 minutos por hora de audio en un procesador de portátil, según la model card.
- Opciones de despliegue: libreria `jehona` (requiere `ffmpeg`), Transformers (`AutoModelForSpeechSeq2Seq` + `AutoProcessor`), y Space de prueba en navegador. La model card no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 39 segundos por hora de audio en RTX 5090; unos 40 minutos por hora de audio en CPU de portátil.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (conjunto de 322 clips) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Jehona | ~2,15 mil millones | No disponible | 18,0 % | MIT con credito (`mit-with-credit`) | Hugging Face (`rleshi/jehona`), Space y paquete `jehona` |
| Cohere Transcribe 2.0 (base) | ~2,15 mil millones | No disponible | 22,8 % (antes del ajuste con clips propios) | Apache 2.0 | Hugging Face (`CohereLabs/cohere-transcribe-2.0`) |
| Rapsod Small | No disponible | No disponible | 32,0 % | No disponible | No disponible en la informacion |
| Omnilingual ASR 7B | ~7 mil millones (segun nombre) | No disponible | 34,5 % | No disponible | No disponible en la informacion |
| Whisper large-v3 | No disponible | 30 segundos por ventana (no confirmado en la informacion) | 54,7 % | No disponible | Disponible en Hugging Face (no enlazado en la informacion) |

Nota: los datos de Rapsod Small, Omnilingual ASR 7B y Whisper large-v3 provienen de la tabla comparativa de la model card; sus parámetros y licencias no se detallan allí.

## Limitaciones y advertencias

- La narración limpia alcanza un 5 % de errores, pero los programas de televisión, películas y entrevistas de YouTube se quedan en un 25 %, por lo que se requiere revisión humana en esos casos.
- No transcribe audio en directo y no distingue entre hablantes.
- Puede inventar palabras donde no habla nadie.
- Los dialectos se transcriben tal como se hablan, pero la mayor parte de los datos de entrenamiento es albanés estándar.
- Nombres propios y palabras poco frecuentes pueden salir mal escritos; conviene revisar el texto antes de citar a alguien.
- Riesgo de sesgo derivado de la composición de los datos: 808 horas de grabaciones parlamentarias de Albania y Kosovo frente a 9 horas de corpus dialectales (arbëresh y guego).
- Licencia: uso gratuito, incluido comercial, con la obligación de citar a Jehona de forma visible en productos o servicios que lo usen; los textos y subtítulos generados no requieren atribución.
- El modelo base Cohere Transcribe 2.0 está bajo Apache 2.0, pero los pesos ajustados de Jehona están bajo MIT con condición de atribución.
- La model card no documenta cuantizaciones disponibles, orientaciones de hardware para GPU de consumo ni soporte en frameworks de despliegue como vLLM u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rleshi/jehona
- Space de demostración: https://huggingface.co/spaces/rleshi/jehona
- Código y benchmark: https://github.com/rlleshi/jehona
- Benchmark y preparación de datos: https://github.com/rlleshi/jehona/tree/main/evaluation y https://github.com/rlleshi/jehona/tree/main/data_prep
- Licencia: https://huggingface.co/rleshi/jehona/blob/main/LICENSE
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Organización promotora: https://www.flamingodiaspora.eu/en
- Datasets citados: `disco-eth/WorldSpeech` y `facebook/omnilingual-asr-corpus`
