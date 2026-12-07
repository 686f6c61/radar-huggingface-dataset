# umairmukati/urdu-gigaam

## Resumen

Urdu GigaAM es un modelo de reconocimiento automático del habla (ASR) especializado en urdu, desarrollado por umairmukati. Se trata de un encoder Conformer con cabeza CTC que parte del checkpoint auto-supervisado GigaAM (multilingüe, licencia MIT) y se ha afinado sobre 757 horas de audio en urdu. Con 220,8 millones de parámetros, su propuesta de valor es clara: ofrece un rendimiento competitivo en urdu con un coste computacional muy inferior al de modelos genéricos como Whisper, siendo aproximadamente 20 veces más rápido que Whisper large-v3-turbo en CPU con solo 3 puntos más de error.

El modelo destaca por su eficiencia: procesa 68 segundos de audio por segundo en una CPU de escritorio con 8 hilos, y su cuantización de 8 bits ocupa únicamente 272 MB. Está empaquetado en formato GGUF para el motor transcribe.cpp y la aplicación de dictado Handy, lo que permite ejecución local sin conexión. Su WER medio es del 14,0 % en cuatro conjuntos de prueba públicos de urdu, superando al mejor modelo público alternativo (16,9 %) y a servicios comerciales como gpt-transcribe (23,0 %).

La relevancia actual radica en que cubre un idioma con escasa representación en el ecosistema ASR open source, con licencia MIT permisiva y un enfoque explícito en despliegue local y privacidad. Además, el autor publica una variante "rights-clear" entrenada sin datos derivados de emisiones de televisión, para entornos con requisitos estrictos de procedencia de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer encoder con cabeza CTC |
| Parametros totales | 220.802.319 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana dependiente del motor) |
| Tipos de cuantizacion | GGUF Q8_0 (8 bits); otras cuantizaciones no disponibles |
| Idiomas soportados | urdu (ur) |
| Licencia | MIT |
| Formato de pesos | GGUF (transcribe.cpp); safetensors referenciados en metadatos |
| Tamano del repo | 0,5 GB |
| Tamano del archivo Q8_0 | 272 MB |
| Datos de entrenamiento | 757 horas de audio en urdu |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Conformer (transformer con convoluciones) como encoder, acoplada a una cabeza CTC para la decodificación de secuencias de caracteres. Los pesos iniciales provienen del checkpoint auto-supervisado multilingüe GigaAM, lo que proporciona una representación acústica preentrenada sobre la que se realiza el ajuste supervisado en urdu. No se menciona el uso de RLHF ni DPO, algo esperable en un modelo ASR basado en CTC.

El entrenamiento se realizó sobre 757 horas de audio en urdu compuestas por cinco corpus: IndicVoices (CC BY 4.0), UrduSpeech (CC BY 4.0 según sus autores, aunque el audio proviene de televisión y YouTube), Kathbath (CC0 en el texto de la dataset card, CC BY 4.0 en la etiqueta de licencia), Common Voice (CC0) y FLEURS (CC BY 4.0). El autor publica además una variante "rights-clear" entrenada sin UrduSpeech, sobre 635 horas de audio grabado específicamente para su corpus y liberado bajo CC0 o CC BY. No se detalla el número de tokens ni la composición exacta por horas de cada corpus.

## Capacidades

- Transcripción de voz a texto en urdu, con salida en texto plano sin puntuación fiable.
- Reconocimiento de habla leída, espontánea y conversacional, con degradación en habla conversacional pakistaní.
- Manejo de habla con cambio de código (code-switching) urdu-inglés, aunque con WER elevado (24,5 % en el conjunto UrduSpeech code-switched).
- Procesamiento de grabaciones largas: WER de 15,4 % y velocidad de 54,3 veces tiempo real en conversaciones largas (CSaLT).
- Ejecución local en CPU sin conexión, integrada en la app de dictado Handy y en el motor transcribe.cpp.
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo ASR puro).
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Dictado local en escritorio: integrado en Handy, permite transcribir voz a texto en urdu sin enviar audio a la nube, adecuado para usuarios preocupados por la privacidad y para entornos sin conectividad.
- Subtitulado de contenido en urdu: con 68 veces tiempo real en CPU de 8 hilos, puede transcribir horas de audio en minutos en hardware modesto, útil para archivos de medios o podcasts.
- Transcripción de reuniones y entrevistas: su rendimiento en grabaciones largas (15,4 % WER en CSaLT) lo hace viable para documentar conversaciones en urdu, aunque requiere revisión humana por la falta de puntuación.
- Investigación lingüística y corpus: permite generar transcripciones a escala de grabaciones en urdu para estudios sociolingüísticos o construcción de datasets, con la ventaja de ejecutarse en local.
- Atención al cliente en urdu: puede servir como capa de transcripción previa a un sistema de análisis o enrutamiento, transcribiendo llamadas en tiempo real o diferido en servidores CPU sin GPU.
- Accesibilidad: conversión de voz a texto para personas con discapacidad auditiva en comunidades urdu-parlantes, desplegable en dispositivos de bajo consumo gracias a sus 272 MB en Q8_0.
- Procesamiento por lotes en pipelines de datos: su velocidad en CPU permite transcribir grandes volúmenes de audio sin depender de GPUs ni de servicios de pago.

## Benchmarks y rendimiento

WER en %, menor es mejor, sobre el benchmark congelado `urdu-v1` del repositorio del proyecto (mismos clips y misma normalización de texto para todos los modelos, con el idioma indicado).

| Modelo | Media de los cuatro primeros | FLEURS | Common Voice 23 | Kathbath | IndicVoices | SVQ (ruidoso) |
|---|---|---|---|---|---|---|
| Este modelo | 14,0 | 16,0 | 16,7 | 12,1 | 11,2 | 26,0 |
| Este modelo, variante rights-clear | 14,1 | 15,9 | 17,1 | 12,4 | 11,1 | 25,6 |
| OpenAI gpt-transcribe (dic. 2026) | 23,0 | 26,1 | 13,1 | 13,3 | 39,6 | 22,7 |
| Mejor modelo público alternativo (urdu-asr/whisper-large-v3-ur) | 16,9 | 13,2 | 15,6 | 16,0 | 22,7 | 25,2 |
| Whisper large-v3-turbo publicado | 25,0 | 22,6 | 27,5 | 21,3 | 28,6 | 36,9 |

Habla conversacional, de radiodifusión y con cambio de código en Pakistán (no enviada al servicio de pago):

| Modelo | CSaLT (conversacional) | UrduSpeech (radiodifusión) | UrduSpeech (code-switched) |
|---|---|---|---|
| Este modelo | 13,9 | 18,2 | 24,5 |
| Este modelo, variante rights-clear | 15,8 | 23,1 | 45,1 |
| Mejor modelo público alternativo (urdu-asr/whisper-large-v3-ur) | 15,7 | 19,3 | 45,3 |
| Whisper large-v3-turbo publicado | 19,6 | 24,5 | 52,9 |

Métricas adicionales:

| Métrica | Este modelo | Variante rights-clear |
|---|---|---|
| WER en grabaciones de 1-2 minutos (FLEURS unidos), % | 16,6 | 16,3 |
| WER en grabaciones conversacionales largas (CSaLT), % | 15,4 | 16,9 |
| Velocidad en clips cortos, veces tiempo real | 68,0 | 68,3 |
| Velocidad en grabaciones largas, veces tiempo real | 54,3 | 54,7 |

Nota del autor: los dos conjuntos UrduSpeech proceden del mismo tipo de programas que parte de los datos de entrenamiento, por lo que favorecen al modelo; CSaLT es la medida independiente. OpenAI transcribió parte del audio en escritura devanagari pese a indicársele el idioma (0-13 % de los clips según el conjunto), lo que cuenta como error; sobre los clips respondidos en escritura urdu su WER medio en los cuatro primeros conjuntos es del 12,7 %.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; el archivo Q8_0 ocupa 272 MB, por lo que en GPU requeriría menos de 1 GB de VRAM.
- GPU recomendadas: no se especifican; el modelo está optimizado para CPU. Cualquier GPU consumer (RTX 3060, RTX 4090) podría ejecutarlo sobradamente, pero no es el caso de uso previsto.
- Cabe en cualquier GPU consumer y en CPU de escritorio con 8 hilos (68 veces tiempo real en clips cortos).
- Opciones de despliegue: transcribe.cpp (motor oficial), aplicación Handy (macOS, Windows, Linux), y GGUF compatible con el ecosistema transcribe.cpp. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 68 veces tiempo real en clips cortos y 54,3 veces tiempo real en grabaciones largas, medidos en CPU de escritorio con 8 hilos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER medio (4 conjuntos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Urdu GigaAM (este modelo) | 220,8 M | no disponible | 14,0 % | MIT | Hugging Face, GGUF |
| urdu-asr/whisper-large-v3-ur | no disponible (derivado de Whisper large-v3) | no disponible | 16,9 % | no disponible en la información | Hugging Face |
| Whisper large-v3-turbo | 809 M (aproximado, no confirmado en la información) | no disponible | 25,0 % | MIT (Whisper) | OpenAI, Hugging Face |
| OpenAI gpt-transcribe | no disponible (servicio propietario) | no disponible | 23,0 % | propietaria | API de pago |

El modelo ofrece el mejor WER medio de la comparativa con un tamaño mucho menor que Whisper large-v3-turbo y sin depender de servicios externos. Su principal desventaja frente a Whisper es la falta de multilingüismo y de puntuación.

## Limitaciones y advertencias

- La mayor parte del audio de entrenamiento es leído o guiado, y la mayoría de los hablantes son de India; el habla conversacional pakistaní es más difícil (CSaLT es la medida honesta: 13,9 %).
- Los errores más frecuentes se producen en números, nombres propios y palabras poco comunes.
- Solo admite urdu y no genera puntuación fiable; la salida es texto plano.
- En la variante rights-clear, el WER empeora 2-5 puntos en habla conversacional y de radiodifusión pakistaní, y escribe las palabras en inglés en escritura urdu.
- Riesgo de alucinación inherente a los modelos CTC en pasajes ruidosos o con solapamiento de hablantes; no se documenta explícitamente.
- La licencia MIT es permisiva para uso comercial, pero parte de los datos de entrenamiento (UrduSpeech) procede de televisión y YouTube, lo que puede plantear dudas sobre derechos; el autor ofrece la variante rights-clear y un canal para reclamaciones.
- No se han publicado datos sobre sesgos demográficos más allá de la nota sobre el origen geográfico de los hablantes.
- El modelo no soporta instrucciones, tool calling ni razonamiento; es exclusivamente ASR.

## Enlaces

- Hugging Face: https://huggingface.co/umairmukati/urdu-gigaam
- Repositorio del proyecto (código, benchmark, notas de diseño): https://github.com/umairmukati/urdu-asr
- Demo en navegador: https://umairmukati.github.io/urdu-asr/
- Modelo urdu-whisper-turbo: https://huggingface.co/umairmukati/urdu-whisper-turbo
- Modelo urdu-fastconformer: https://huggingface.co/umairmukati/urdu-fastconformer
- Motor transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Aplicación Handy: https://handy.computer
- Incidencias sobre derechos de datos: https://github.com/umairmukati/urdu-asr/issues
