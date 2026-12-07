# umairmukati/urdu-fastconformer

## Resumen

Urdu FastConformer es un modelo de reconocimiento automático del habla (ASR) especializado en urdu, desarrollado por umairmukati a partir de los pesos de NVIDIA `parakeet-tdt_ctc-110m`. Se trata de una adaptación de la arquitectura FastConformer con cabeza transducer (TDT/CTC) a la que se ha sustituido el vocabulario original por uno nuevo en urdu y que se ha reentrenado con 757 horas de audio en ese idioma. Con 114 millones de parámetros y un fichero de 135 MB en cuantización de 8 bits, es el miembro más pequeño y rápido de una familia de tres modelos (junto a `urdu-whisper-turbo` y `urdu-gigaam`) publicada por el mismo autor.

El modelo resuelve un problema concreto: la transcripción de voz en urdu en local, sin enviar audio a servicios en la nube. Según la model card, alcanza un WER medio del 16,0 % en cuatro conjuntos de prueba públicos de urdu, frente al 16,9 % del mejor modelo público previo (`urdu-asr/whisper-large-v3-ur`) y el 23,0 % del servicio de pago `gpt-transcribe` de OpenAI (medido en diciembre de 2026), y procesa unas 183 veces el tiempo real en una CPU de escritorio con 8 hilos.

Es relevante ahora porque demuestra que un modelo de 114M parámetros, cuantizado a 8 bits y ejecutable en CPU, puede competir e incluso superar en su idioma a modelos mucho mayores o a servicios comerciales, siempre que se adapte el vocabulario y se entrene con datos específicos. Se distribuye en formato GGUF para el motor `transcribe.cpp` y la aplicación de dictado Handy, bajo licencia CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con cabeza transducer (TDT/CTC), derivada de `nvidia/parakeet-tdt_ctc-110m` |
| Parametros totales | 114.113.670 (114M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; admite grabaciones de uno a dos minutos y conversaciones largas según la model card) |
| Tipos de cuantizacion | Q8_0 (8 bits); el resto de cuantizaciones no disponible |
| Idiomas soportados | urdu (ur) |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF (fichero `urdu-fastconformer-Q8_0.gguf`, 135 MB) |

## Arquitectura y entrenamiento

El modelo parte de los pesos de NVIDIA `parakeet-tdt_ctc-110m` (licencia CC BY 4.0), un FastConformer de 110M parámetros con cabeza transducer que combina decodificación TDT y CTC. Sobre esa base se ha construido un vocabulario nuevo en urdu y se ha reentrenado el modelo primero para urdu y después con grabaciones unidas. El resultado son 114M parámetros y un fichero GGUF de 135 MB en cuantización Q8_0.

El entrenamiento utiliza 757 horas de audio en urdu procedentes de cinco corpus: IndicVoices (urdu, CC BY 4.0, AI4Bharat), UrduSpeech (CC BY 4.0 según sus autores, audio de televisión y YouTube), Kathbath (urdu, CC0 en el texto de la dataset card y CC BY 4.0 en la etiqueta de licencia, AI4Bharat), Common Voice (urdu, CC0, Mozilla) y FLEURS (urdu, CC BY 4.0, Google). Existe además una variante "rights-clear" entrenada sin UrduSpeech, con 635 horas de audio grabado específicamente para su corpus y liberado bajo CC0 o CC BY. La model card no detalla el número de tokens ni si hubo RLHF o DPO; al ser un modelo ASR, el entrenamiento se orienta a la transcripción y no a la alineación con preferencias.

## Capacidades

- Transcripción de voz a texto en urdu, tanto de habla leída o con guion como de habla conversacional.
- Procesamiento de grabaciones cortas (clips de uno a dos minutos) y de conversaciones largas.
- Manejo de habla con code-switching (palabras en inglés dentro de frases en urdu), aunque la variante principal escribe esas palabras en alfabeto latino y la variante rights-clear las escribe en escritura urdu.
- Ejecución local en CPU: unas 183 veces el tiempo real en una CPU de escritorio con 8 hilos (182,9 en clips cortos y 176,9 en grabaciones largas, medido con el fichero de 8 bits en el motor de Handy).
- Integración con la aplicación de dictado Handy y con el motor `transcribe.cpp` mediante GGUF.
- No soporta tool calling, function calling ni razonamiento multi-step; es un modelo puramente ASR.
- No genera puntuación fiable (limitación declarada por el autor).

## Casos de uso

- Dictado personal en local: el modelo se instala en la carpeta de modelos de Handy y permite dictar en urdu sin que el audio salga del ordenador; su tamaño de 135 MB y su velocidad en CPU lo hacen adecuado para equipos sin GPU.
- Transcripción de entrevistas y conversaciones largas: la model card reporta un WER del 17,9 % en CSaLT (conversacional) y velocidad de 176,9 veces el tiempo real en grabaciones largas, lo que permite procesar horas de audio en minutos.
- Subtitulado de contenido audiovisual en urdu: con un WER del 21,7 % en UrduSpeech (broadcast), es utilizable para generar subtítulos preliminares que después se revisan manualmente.
- Investigación en ASR de bajos recursos: al estar liberado con código, benchmark congelado (`urdu-v1`) y código de puntuación en el repositorio del proyecto, sirve como línea base reproducible para comparar modelos en urdu.
- Despliegue en entornos sin conectividad o con requisitos de privacidad: al ejecutarse en CPU con `transcribe.cpp`, puede integrarse en dispositivos o servidores sin GPU y sin enviar datos a terceros.
- Prototipado de asistentes de voz en urdu: la velocidad en CPU y el formato GGUF permiten iterar rápidamente en aplicaciones de dictado, notas de voz o atención al cliente en ese idioma, aceptando la ausencia de puntuación fiable.
- Transcripción de audio con mezcla de inglés y urdu: la variante principal maneja code-switching (WER del 24,6 % en UrduSpeech code-switched), útil para programas de televisión o pódcast bilingües.

## Benchmarks y rendimiento

Resultados de WER (%) en el benchmark congelado `urdu-v1` del repositorio del proyecto, con la misma normalización de texto para todos los modelos y el idioma indicado. Menor es mejor.

| Modelo | Media de los cuatro primeros | FLEURS | Common Voice 23 | Kathbath | IndicVoices | SVQ (ruidoso) |
|---|---|---|---|---|---|---|
| Este modelo (`umairmukati/urdu-fastconformer`) | 16,0 | 19,2 | 18,2 | 13,6 | 12,9 | 27,9 |
| Este modelo, variante rights-clear | 16,1 | 19,3 | 18,8 | 13,3 | 12,9 | 27,9 |
| OpenAI `gpt-transcribe` (servicio de pago, diciembre 2026) | 23,0 | 26,1 | 13,1 | 13,3 | 39,6 | 22,7 |
| Mejor otro modelo público en urdu (`urdu-asr/whisper-large-v3-ur`) | 16,9 | 13,2 | 15,6 | 16,0 | 22,7 | 25,2 |
| Whisper large-v3-turbo tal como se publicó | 25,0 | 22,6 | 27,5 | 21,3 | 28,6 | 36,9 |

Habla conversacional, de radiodifusión y con code-switching de Pakistán (no enviada al servicio de pago):

| Modelo | CSaLT (conversacional) | UrduSpeech (radiodifusión) | UrduSpeech (code-switched) |
|---|---|---|---|
| Este modelo | 17,2 | 21,7 | 24,6 |
| Este modelo, variante rights-clear | 17,9 | 25,2 | 46,0 |
| Mejor otro modelo público en urdu (`urdu-asr/whisper-large-v3-ur`) | 15,7 | 19,3 | 45,3 |
| Whisper large-v3-turbo tal como se publicó | 19,6 | 24,5 | 52,9 |

Rendimiento en grabaciones largas y velocidad (fichero de 8 bits en el motor de Handy):

| Métrica | Este modelo | Variante rights-clear |
|---|---|---|
| Grabaciones de uno a dos minutos (clips FLEURS unidos), WER % | 19,3 | 19,5 |
| Grabaciones conversacionales largas (CSaLT), WER % | 17,9 | 18,4 |
| Velocidad en clips cortos, veces el tiempo real | 182,9 | 185,0 |
| Velocidad en grabaciones largas, veces el tiempo real | 176,9 | 175,9 |

Nota de la model card: el servicio de OpenAI escribió parte del habla en urdu en escritura devanagari (hindi) en entre el 0 y el 13 % de los clips, según el conjunto; esas respuestas cuentan como errores. En los clips que respondió en escritura urdu, su WER medio en los cuatro primeros conjuntos es del 12,7 %. Los dos conjuntos UrduSpeech proceden de programas similares a parte de los datos de entrenamiento, por lo que favorecen a este modelo; CSaLT es la medida independiente.

## Requisitos de hardware

- VRAM estimada: no aplica en CPU; el fichero GGUF Q8_0 ocupa 135 MB, por lo que la huella de memoria es muy reducida (del orden de cientos de MB incluyendo el runtime).
- GPU recomendadas: no disponibles; el modelo está pensado para ejecución en CPU.
- Cabe en cualquier GPU de consumo e incluso en sistemas sin GPU; la model card reporta velocidad en CPU de escritorio con 8 hilos.
- Opciones de despliegue: `transcribe.cpp` (motor del que depende Handy) y la aplicación de dictado Handy; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 182,9 veces el tiempo real en clips cortos y 176,9 veces en grabaciones largas, medido con 8 hilos de CPU y el fichero de 8 bits.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER medio (4 conjuntos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `umairmukati/urdu-fastconformer` | 114M | no disponible (ASR) | 16,0 | CC BY 4.0 | Hugging Face, GGUF |
| `urdu-asr/whisper-large-v3-ur` | no disponible (basado en Whisper large-v3) | no disponible (ASR) | 16,9 | no disponible | Hugging Face |
| Whisper large-v3-turbo (original) | no disponible | no disponible (ASR) | 25,0 | no disponible | Hugging Face |
| OpenAI `gpt-transcribe` | no disponible (servicio) | no disponible | 23,0 | servicio propietario | API de pago |

Frente a `urdu-asr/whisper-large-v3-ur`, el modelo es mucho más pequeño (114M frente a la familia Whisper large) y más rápido en CPU, con mejor media global pero peor resultado en FLEURS (19,2 frente a 13,2) y en CSaLT (17,2 frente a 15,7). Frente a Whisper large-v3-turbo, mejora en todos los conjuntos salvo en SVQ ruidoso. Frente al servicio de pago de OpenAI, gana en la media global y en IndicVoices, pero pierde en Common Voice 23 y SVQ.

## Limitaciones y advertencias

- La mayor parte del habla de entrenamiento es leída o con guion y la mayoría de los hablantes son de la India; el habla conversacional de Pakistán es más difícil (CSaLT es la medida honesta, con WER del 17,2 %).
- Los errores más frecuentes son números, nombres propios y palabras poco comunes.
- Solo urdu y sin puntuación fiable.
- La variante rights-clear empeora entre 2 y 5 puntos en habla conversacional y de radiodifusión de Pakistán y escribe las palabras en inglés en escritura urdu (WER del 46,0 % en code-switched frente al 24,6 % de la variante principal).
- Los conjuntos UrduSpeech proceden de programas similares a parte de los datos de entrenamiento, por lo que sus resultados están inflados.
- Riesgo de alucinación: no evaluado explícitamente en la información disponible; en ASR se manifiesta como texto inventado en segmentos ruidosos o silenciosos.
- Sesgos conocidos: no documentados en la model card.
- Licencia CC BY 4.0: permite uso comercial con atribución a NVIDIA y al proyecto; los pesos de partida son de NVIDIA bajo la misma licencia.
- El autor advierte de que si alguien posee derechos sobre los datos de entrenamiento y se opone a su uso, puede abrir un issue en el repositorio del proyecto.
- El modelo se publicó con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/umairmukati/urdu-fastconformer
- Repositorio del proyecto (código, benchmark congelado `urdu-v1`, puntuaciones y notas de diseño): https://github.com/umairmukati/urdu-asr
- Issues del proyecto: https://github.com/umairmukati/urdu-asr/issues
- Aplicación Handy: https://handy.computer
- Motor transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Demo en navegador: https://umairmukati.github.io/urdu-asr/
- Otro modelo de la familia, urdu-whisper-turbo: https://huggingface.co/umairmukati/urdu-whisper-turbo
- Otro modelo de la familia, urdu-gigaam: https://huggingface.co/umairmukati/urdu-gigaam
- Pesos de partida, NVIDIA parakeet-tdt_ctc-110m: https://huggingface.co/nvidia/parakeet-tdt_ctc-110m
