# rleshi/jehona-nano

## Resumen

Jehona Nano es un modelo de reconocimiento automático del habla (ASR) especializado en albanés, desarrollado por Rejnald Lleshi en el marco del movimiento ciudadano Flamingo Revolution. Se trata de un fine-tuning de Cohere Transcribe 2.0 Nano, un modelo base de Cohere Labs, adaptado para transcribir albanés estándar y sus variantes dialectales (códigos `sq`, `aln`, `aae`) con marcas de tiempo a nivel de palabra. El modelo resuelve la falta de sistemas ASR abiertos y precisos para albanés, un idioma con escasa representación en los corpus de entrenamiento habituales.

Con 455.985.527 parámetros y un tamaño de repo de 0,9 GB, Jehona Nano prioriza la eficiencia: según su model card, es menos de una cuarta parte del tamaño de Jehona (la variante grande del mismo proyecto) y unas ocho veces más rápido en un portátil sin GPU. El modelo se entrenó sobre 882 horas de grabaciones públicas con transcripción y 4,9 horas de clips propios transcritos por unos 50 voluntarios. Es relevante ahora porque ofrece una alternativa abierta, ligera y desplegable localmente para un idioma europeo con recursos limitados, con licencia permisiva para uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para speech-to-text (según `AutoModelForSpeechSeq2Seq`; detalles internos no disponibles) |
| Parametros totales | 455.985.527 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card indica que con Transformers se recomiendan clips de hasta 30 segundos; el paquete `jehona` gestiona audios de cualquier duración) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones específicas no documentadas) |
| Idiomas soportados | Albanés (`sq`), albanés dialectal/variantes (`aln`, `aae`) |
| Licencia | `mit-with-credit` (MIT License con condición de atribución a Jehona con enlace a su GitHub) |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

Jehona Nano parte de Cohere Transcribe 2.0 Nano (licencia Apache 2.0) y se entrena en dos fases: primero sobre 882 horas de grabaciones públicas con transcripción (datasets `disco-eth/WorldSpeech` y `facebook/omnilingual-asr-corpus`), y después sobre 4,9 horas de clips propios transcritos palabra por palabra por voluntarios del movimiento Flamingo Revolution. La segunda pasada sobre las grabaciones públicas y el fine-tuning se ejecutaron tres veces cada uno, promediando los pesos resultantes (weight averaging). No se documenta el uso de RLHF o DPO.

La model card menciona la gestión de repeticiones en la generación (el paquete `jehona` desde la versión 1.1 evita que el modelo entre en bucles de repetición), y el modelo emite marcas de tiempo a nivel de palabra como capacidad destacada. Los detalles concretos de la arquitectura interna del modelo base (número de capas, dimensión de atención, mecanismo de atención) no están disponibles en la información proporcionada.

## Capacidades

- Transcripción de voz a texto en albanés estándar y variantes dialectales (`sq`, `aln`, `aae`).
- Marcas de tiempo a nivel de palabra (word timestamps).
- Manejo de grabaciones de distintas condiciones: narración limpia, grabaciones de calle y contenido de televisión o vídeo en línea.
- Procesamiento de audio de cualquier duración mediante el paquete `jehona` (con `ffmpeg`); con Transformers directo, clips de hasta 30 segundos.
- Inferencia en CPU (portátil sin GPU) y en GPU.
- No soporta transcripción en tiempo real ni diarización de hablantes (según la model card).
- No se documenta soporte de tool calling, agentes ni capacidades multimodales más allá del audio.

## Casos de uso

- Subtitulado de vídeos y entrevistas en albanés: el modelo genera transcripciones con marcas de tiempo a nivel de palabra, lo que permite construir ficheros de subtítulos sincronizados para contenido distribuido en plataformas de vídeo.
- Archivado y transcripción de medios de comunicación: la model card lo evalúa sobre clips de televisión y vídeo en línea; permite digitalizar y hacer buscable un archivo de emisiones en albanés con un modelo de 0,9 GB.
- Transcripción local en portátil sin GPU: con 5 segundos por minuto de audio en procesador Intel Core Ultra 7 155H, es viable para periodistas o investigadores que transcriben entrevistas en campo sin acceso a la nube.
- Procesamiento masivo de audio en GPU: 23 segundos por hora de audio en una RTX 5090 y 1,7 GB de memoria, adecuado para lotes grandes de grabaciones en pipelines de datos.
- Accesibilidad y documentación de contenido en albanés: transcripción de contenido audiovisual para personas con discapacidad auditiva o para generar índices de búsqueda de podcast y grabaciones.
- Investigación lingüística sobre variedades del albanés: al aceptar los códigos `sq`, `aln` y `aae`, puede emplearse para recopilar transcripciones de dialectos y estudiar variación léxica, con las cautelas sobre predominio del albanés estándar en el entrenamiento.
- Integración en herramientas de subtítulos con atribución: al ser MIT con condición de crédito, productos que muestren la línea de atribución indicada pueden incluirlo en flujos de edición de vídeo o servicios de transcripción.

## Benchmarks y rendimiento

La model card proporciona una comparativa interna entre Jehona Nano y Jehona, con la tasa de error calculada sobre 322 clips de televisión, vídeo en línea y grabaciones de calle:

| Metrica | Jehona Nano | Jehona |
|---|---:|---:|
| Tasa de error (palabras erróneas, faltantes y extra) | 20,1 % | 16,9 % |
| Un minuto de audio, procesador portátil | 5 s | 42 s |
| Una hora de audio, RTX 5090 | 23 s | 39 s |
| Memoria en tarjeta gráfica | 1,7 GB | 5,1 GB |
| Descarga | 0,9 GB | 4,3 GB |

Desglose de la tasa de error de Jehona Nano por tipo de contenido (según la model card): narración clara ~5 %, grabaciones de calle ~17 %, programas, películas y entrevistas de YouTube ~28 %. Las velocidades se midieron con ocho clips a la vez sobre un Intel Core Ultra 7 155H y una RTX 5090, sin contar la carga del modelo. Advertencia del autor: los clips se usaron también para elegir modelos y ajustes, por lo que cabe esperar algo más de error en otras grabaciones.

No se han publicado otros resultados de benchmarks (por ejemplo WER en conjuntos estándar como Common Voice) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,7 GB en memoria de tarjeta gráfica según la model card (medido con el paquete `jehona` en RTX 5090); valores para otras cuantizaciones no disponibles.
- GPU recomendadas: RTX 5090 como referencia medida por el autor; cualquier GPU consumer con más de 2 GB de VRAM debería ser suficiente por el tamaño del modelo, aunque no hay mediciones documentadas para otros modelos de GPU.
- Cabe en GPU consumer: sí, dado el tamaño de 0,9 GB en disco y 1,7 GB de memoria reportados.
- Opciones de despliegue: Transformers (`AutoModelForSpeechSeq2Seq`, `AutoProcessor`, requiere `transformers[torch,audio]>=5.27`), paquete `jehona` (con `ffmpeg`), y API compatible con endpoints (tag `endpoints_compatible` en el Hub). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 5 s por minuto de audio en CPU (Intel Core Ultra 7 155H) y 23 s por hora de audio en RTX 5090, con ocho clips en paralelo y sin contar la carga del modelo.
- Uso en CPU: sí, el autor destaca su uso en portátil sin tarjeta gráfica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (WER reportado) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Jehona Nano (`rleshi/jehona-nano`) | 455.985.527 | No disponible (clips de hasta 30 s con Transformers) | 20,1 % sobre conjunto propio de 322 clips | MIT con atribución | Hugging Face |
| Jehona (`rleshi/jehona`) | No disponible (repo de 4,3 GB) | No disponible | 16,9 % sobre el mismo conjunto | No disponible en la información | Hugging Face |
| Cohere Transcribe 2.0 Nano (`CohereLabs/cohere-transcribe-2.0-nano`) | No disponible | No disponible | No disponible para albanés | Apache 2.0 | Hugging Face |

Nota: los dos modelos comparados de la familia Jehona se evaluaron sobre el mismo conjunto de 322 clips; Cohere Transcribe 2.0 Nano es el modelo base y no se aportan métricas suyas en la información disponible.

## Limitaciones y advertencias

- Tasa de error elevada en contenido difícil: ~20,1 % global, con hasta ~28 % en programas, películas y entrevistas de YouTube.
- Pronunciación de nombres y palabras raras puede fallar; la model card recomienda revisar el texto antes de citar a alguien.
- Alucinación en silencios: puede inventar una palabra donde nadie habla.
- Sin transcripción en tiempo real y sin diarización de hablantes (no distingue quién habla).
- Los dialectos se transcriben tal como se hablan, pero la mayor parte de los datos de entrenamiento es albanés estándar, por lo que la cobertura dialectal puede ser desigual.
- Con Transformers directo (sin el paquete `jehona`), el modelo puede entrar en repeticiones; el paquete lo controla desde la versión 1.1.
- Advertencia de sesgo de evaluación: los 322 clips se usaron también para seleccionar modelos y ajustes, por lo que las cifras de error son optimistas.
- Obligación de licencia: cualquier producto o servicio que use Jehona Nano, o un modelo derivado, debe nombrar a Jehona visiblemente para sus usuarios con enlace a https://github.com/rlleshi/jehona. Los textos y subtítulos generados no requieren atribución.
- Si se publica un modelo derivado en el Hub, la model card indica incluir `base_model: rleshi/jehona-nano`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rleshi/jehona-nano
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Modelo Jehona (variante grande): https://huggingface.co/rleshi/jehona
- Demo en navegador (Space): https://huggingface.co/spaces/rleshi/jehona
- Código y paquete `jehona`: https://github.com/rlleshi/jehona
- Evaluación y benchmarks: https://github.com/rlleshi/jehona/tree/main/evaluation
- Licencia: https://huggingface.co/rleshi/jehona-nano/blob/main/LICENSE
- Flamingo Revolution: https://www.flamingodiaspora.eu/en
- ffmpeg: https://ffmpeg.org
- Datasets empleados: `disco-eth/WorldSpeech`, `facebook/omnilingual-asr-corpus`
