# rleshi/jehona

## Resumen

Jehona es un modelo de reconocimiento automático del habla (ASR) especializado en albanés, desarrollado por el movimiento de protesta albanés Flamingo Revolution y publicado por el usuario `rleshi` en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo Cohere Transcribe 2.0, que originalmente no cubría el albanés, y que ahora transcribe audio en albanés estándar y en variedades dialectales como el gheg y el arbëresh, con marcas de tiempo a nivel de palabra.

El modelo aborda un problema concreto: la ausencia de sistemas ASR fiables para albanés en modelos multilingües grandes. Su relevancia radica en que combina 882 horas de grabaciones públicas con transcripciones (parlamentos de Albania y Kosovo, Common Voice, YouTube y el corpus Omnilingual ASR) con 4,5 horas transcritas palabra por palabra por unos 50 voluntarios, reduciendo la tasa de error de palabras (WER) del 22,8% al 18,0% en un conjunto de evaluación propio de 322 clips.

Con aproximadamente 2.147 millones de parámetros, licencia MIT y pesos en safetensors, Jehona está pensada para uso práctico en transcripción de audio en albanés mediante la librería `transformers` o el paquete `jehona`, que gestiona grabaciones de cualquier duración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base CohereLabs/cohere-transcribe-2.0, encoder-decoder de reconocimiento del habla) |
| Parametros totales | 2.147.268.983 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Albanés estándar (sq), gheg (aln), arbëresh (aae) |
| Licencia | MIT (modelo base bajo Apache License 2.0) |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

Jehona es un ajuste fino de Cohere Transcribe 2.0, un modelo de reconocimiento automático del habla basado en la arquitectura encoder-decoder de `transformers` (clase `AutoModelForSpeechSeq2Seq`). El modelo base no conocía el albanés. El proceso de entrenamiento se realizó en dos pases sobre 882 horas de grabaciones públicas con transcripciones, seguido de un ajuste fino sobre 4,5 horas transcritas palabra por palabra por aproximadamente 50 voluntarios. Los pesos publicados son el promedio de nueve ejecuciones de ajuste fino.

La composición del conjunto de entrenamiento es la siguiente: 512 horas del Parlamento de Albania (grabaciones emparejadas con transcripciones oficiales), 296 horas de WorldSpeech (parlamentos de Albania y Kosovo), 35 horas de Common Voice (incluyendo gheg estándar y espontáneo, usadas tres veces), 30 horas de vídeos de YouTube con subtítulos escritos por personas y 9 horas del corpus Omnilingual ASR (arbëresh y gheg). Los 1.432 clips propios transcritos por voluntarios (4,5 horas) fueron determinantes: redujeron el WER del 22,8% al 18,0% en el conjunto de evaluación de 322 clips (59 minutos) reservado para medir el rendimiento. Al menos dos personas transcribieron cada clip.

No se menciona el uso de RLHF ni DPO en la información disponible.

## Capacidades

- Transcripción de voz a texto en albanés estándar y dialectos gheg y arbëresh, desde narración limpia hasta grabaciones de calle con ruido.
- Generación de marcas de tiempo a nivel de palabra.
- Procesamiento de grabaciones de cualquier duración mediante el paquete `jehona`, que detecta cuándo el modelo empieza a repetirse y detiene la generación.
- Manejo de clips de hasta 30 segundos directamente con `transformers`.
- Integración con la clase `AutoModelForSpeechSeq2Seq` y `AutoProcessor` de Transformers.
- Compatibilidad con endpoints HTTP (etiqueta `endpoints_compatible`).
- No dispone de transcripción en tiempo real ni de diferenciación entre hablantes.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Transcripción de sesiones parlamentarias: el modelo se ha entrenado específicamente con 512 horas del Parlamento de Albania y 296 horas de WorldSpeech (parlamentos de Albania y Kosovo), por lo que es directamente aplicable a la transcripción de actas y debates oficiales, emparejando audio con transcripciones de referencia.
- Subtitulado de vídeos de YouTube en albanés: con 30 horas de vídeos con subtítulos humanos en el entrenamiento y marcas de tiempo a nivel de palabra, es adecuado para generar subtítulos sincronizados en contenido de creadores albaneses.
- Archivado de entrevistas y programas de televisión: el paquete `jehona` procesa grabaciones de cualquier duración (una hora de audio tarda 39 segundos en una RTX 5090), lo que permite transcribir entrevistas largas para búsqueda y archivo documental.
- Procesamiento de grabaciones de calle y campo: el ajuste con clips propios transcritos por voluntarios incluye grabaciones callejeras, lo que lo hace útil para periodismo ciudadano, investigación lingüística de campo o documentación de dialectos como el gheg y el arbëresh.
- Aplicaciones de accesibilidad para hablantes de albanés: transcripción de voz a texto para personas con discapacidad auditiva o para generar transcripciones de contenido en albanés en plataformas que no ofrecen ASR nativo.
- Análisis de corpus dialectales: con soporte explícito de `sq`, `aln` y `aae` y datos de Common Voice que incluyen gheg estándar y espontáneo, el modelo puede usarse en estudios sociolingüísticos y de preservación dialectal.
- Investigación en ASR de bajos recursos: el modelo sirve como referencia y punto de partida para ajustar Cohere Transcribe 2.0 a otras lenguas con recursos limitados, dado que su licencia MIT y su documentación de recolección de datos (repositorio GitHub del proyecto) son abiertos.

## Benchmarks y rendimiento

Tasa de error de palabras (WER, menor es mejor) sobre 322 clips de televisión, vídeo online y grabaciones de calle:

| Modelo | WER |
|---|---:|
| Jehona | 18,0% |
| Jehona antes del ajuste fino con clips propios | 22,8% |
| Rapsod Small | 32,0% |
| Omnilingual ASR 7B | 34,5% |
| Whisper large-v3 | 54,7% |

La model card advierte que los modelos públicos se muestran en su mejor versión, pero no habían visto clips de este tipo, por lo que la comparación más justa es con la segunda fila (Jehona antes del ajuste fino: 22,8%). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas no ASR en la información disponible.

## Requisitos de hardware

- El modelo tiene 2.147 millones de parámetros y pesos en safetensors de 4,3 GB en el repositorio; la VRAM estimada para inferencia en precisión nativa (BF16/FP16) sería de aproximadamente 4-5 GB, aunque no se especifica la cuantización disponible.
- Cabe en GPU de consumo como la RTX 5090: la model card indica que una hora de audio se procesa en 39 segundos en una RTX 5090.
- En un procesador de portátil, una hora de audio tarda aproximadamente 40 minutos.
- La librería `transformers` (versión 5.27 o superior con soporte de audio) permite ejecutar clips de hasta 30 segundos con `device_map="auto"`.
- El paquete `jehona` requiere `ffmpeg` instalado.
- Opciones de despliegue documentadas: `transformers` y el paquete `jehona`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- No se proporcionan datos de latencia o throughput más allá de las cifras anteriores.

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma objetivo | WER en evaluación de Jehona | Licencia |
|---|---:|---|---:|---|
| Jehona | 2.147 M | Albanés (sq, aln, aae) | 18,0% | MIT |
| Rapsod Small | No disponible | No disponible (ASR) | 32,0% | No disponible |
| Omnilingual ASR 7B | 7.000 M (indicado en el nombre) | Multilingüe | 34,5% | No disponible |
| Whisper large-v3 | No disponible en la información | Multilingüe | 54,7% | No disponible |
| Cohere Transcribe 2.0 (base) | 2.147 M (origen de Jehona) | Multilingüe sin albanés inicialmente | 22,8% (antes del ajuste) | Apache 2.0 |

## Limitaciones y advertencias

- La narración clara obtiene aproximadamente un 5% de errores, pero programas, películas y entrevistas de YouTube siguen obteniendo un 25% de errores.
- Requiere grabaciones ya terminadas: no transcribe en directo ni distingue hablantes.
- En zonas sin voz puede inventar palabras (alucinación).
- Los dialectos se transcriben tal como se hablan, pero la mayor parte de los datos de entrenamiento es albanés estándar.
- Los nombres propios y las palabras poco frecuentes pueden escribirse de forma incorrecta; la model card recomienda revisar el texto antes de citar a alguien.
- El modelo base (Cohere Transcribe 2.0) está bajo Apache License 2.0; Jehona se publica bajo MIT, lo que debe tenerse en cuenta si se combinan o redistribuyen pesos con condiciones de atribución.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y se publicó el 25 de diciembre de 2026; no ha habido validación comunitaria amplia.
- El conjunto de evaluación propio (322 clips, 59 minutos) es pequeño, por lo que las cifras de WER deben interpretarse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/rleshi/jehona
- Demo en navegador: https://huggingface.co/spaces/rleshi/jehona
- Código en GitHub: https://github.com/rlleshi/jehona
- Evaluación (benchmark): https://github.com/rlleshi/jehona/tree/main/evaluation
- Recopilación de datos propios: https://github.com/rlleshi/jehona/tree/main/data_prep#how-we-collected-our-own-clips
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Movimiento Flamingo Revolution: https://www.flamingodiaspora.eu/en
- ffmpeg: https://ffmpeg.org
