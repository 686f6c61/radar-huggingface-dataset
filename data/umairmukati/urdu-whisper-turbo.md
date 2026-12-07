# umairmukati/urdu-whisper-turbo

## Resumen

Urdu Whisper Turbo es un modelo de reconocimiento automático del habla (ASR) especializado en urdu, desarrollado por umairmukati. Se trata de un ajuste fino completo de `openai/whisper-large-v3-turbo` (MIT) sobre 762 horas de audio en urdu, con el objetivo de resolver el bajo rendimiento de Whisper en este idioma y los problemas de cambio de script (salida en devanagari en lugar de urdu) que presentan tanto el modelo base como servicios comerciales como gpt-transcribe.

El modelo alcanza un 12,4 % de WER medio en cuatro conjuntos de prueba públicos de urdu (FLEURS, Common Voice 23, Kathbath e IndicVoices), frente al 25,0 % de Whisper large-v3-turbo sin ajustar y al 16,9 % del mejor modelo público previo. Mantiene además un WER del 6,4 % en inglés (FLEURS en_us), conserva palabras inglesas en alfabeto latino y gestiona grabaciones de cualquier duración.

Con 809 millones de parámetros y un archivo de 886 MB en cuantización de 8 bits, está pensado para dictado local en la aplicación Handy y para inferencia en CPU (3,4 veces tiempo real en clips cortos con 8 hilos). Se distribuye en formato GGUF y pesos para whisper.cpp bajo licencia CC BY-SA 4.0, lo que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | 808.904.208 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento; el modelo procesa grabaciones de cualquier duración mediante segmentación) |
| Tipos de cuantizacion | GGUF Q8_0 (886 MB); pesos ggml para whisper.cpp; safetensors en el repo |
| Idiomas soportados | Urdu (principal), ingles (conservado, WER 6,4 % en FLEURS en_us) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF, ggml-*.bin, safetensors |

## Arquitectura y entrenamiento

El modelo parte de los pesos de `openai/whisper-large-v3-turbo` (MIT), un transformer encoder-decoder con 809 M de parámetros y atención estándar, y se ajusta de forma completa (fine-tuning completo, no adaptadores) sobre 762 horas de audio en urdu. Los corpus de entrenamiento son IndicVoices (urdu), UrduSpeech, Kathbath (urdu), Common Voice (urdu) y FLEURS (urdu), todos con licencias CC0 o CC BY 4.0. A una parte del audio de entrenamiento se le mezcló ruido de fondo de MUSAN (CC BY 4.0) y DEMAND (CC BY-SA 3.0) para mejorar la robustez.

No se menciona en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa. La innovación principal es el ajuste fino completo sobre datos específicos de urdu con normalización de texto consistente entre conjuntos, lo que corrige el cambio de script a devanagari y mejora la puntuación y la preservación de términos ingleses en alfabeto latino. Existe una variante "rights-clear" entrenada sin UrduSpeech sobre 669 horas de audio con licencia CC0/CC BY más 7 horas de FLEURS inglés, pensada para entornos con restricciones sobre datos derivados de emisiones de televisión.

## Capacidades

- Transcripción de voz a texto en urdu con puntuación automática.
- Preservación de palabras inglesas en alfabeto latino dentro de habla code-switched.
- Procesamiento de grabaciones de cualquier duración (clips cortos y grabaciones largas de uno a dos minutos o conversaciones extensas).
- Robustez ante ruido de fondo (evaluado en el conjunto SVQ ruidoso con 23,2 % de WER).
- Transcripción de habla leída, conversacional, de radiodifusión y code-switched.
- Capacidad de transcripción en inglés conservada tras el ajuste (6,4 % de WER en FLEURS en_us).
- No se menciona soporte de tool calling, function calling, agentes, visión ni audio más allá de ASR.

## Casos de uso

- Dictado personal en local: integrado en la aplicación Handy, el archivo Q8_0 de 886 MB permite dictar en urdu sin enviar audio a la nube, con 3,4 veces tiempo real en CPU de escritorio con 8 hilos.
- Subtitulado de contenido en urdu: el modelo transcribe grabaciones de cualquier duración y añade puntuación, adecuado para generar subtítulos de vídeos, pódcast o programas.
- Transcripción de reuniones y conversaciones: con 7,5 veces tiempo real en grabaciones largas y 12,0 % de WER en CSaLT conversacional, sirve para actas y resúmenes posteriores.
- Atención al cliente en urdu: transcripción de llamadas grabadas para análisis de calidad y cumplimiento, con manejo de términos ingleses frecuentes en el habla comercial pakistaní.
- Investigación lingüística y sociolingüística: análisis de habla code-switched urdu-inglés con preservación de script latino para las palabras inglesas.
- Archivado y búsqueda de emisiones: transcripción de televisión y radio en urdu (13,9 % de WER en UrduSpeech de radiodifusión) para indexación y búsqueda de contenido.
- Evaluación comparativa de ASR: el benchmark congelado `urdu-v1` y el código de puntuación del repositorio permiten reproducir comparaciones entre modelos.
- Uso comercial en productos: la licencia CC BY-SA 4.0 permite uso, modificación y venta, incluida la integración en productos comerciales.

## Benchmarks y rendimiento

WER en %, menor es mejor, sobre el benchmark congelado `urdu-v1` con el idioma indicado:

| Modelo | Media de los cuatro primeros | FLEURS | Common Voice 23 | Kathbath | IndicVoices | SVQ (ruidoso) |
|---|---|---|---|---|---|---|
| Este modelo | 12,4 | 14,1 | 13,8 | 11,3 | 10,3 | 23,2 |
| Este modelo, variante rights-clear | 12,6 | 13,9 | 14,6 | 11,3 | 10,5 | 23,3 |
| OpenAI gpt-transcribe (servicio de pago, diciembre 2026) | 23,0 | 26,1 | 13,1 | 13,3 | 39,6 | 22,7 |
| Mejor otro modelo público de urdu (`urdu-asr/whisper-large-v3-ur`) | 16,9 | 13,2 | 15,6 | 16,0 | 22,7 | 25,2 |
| Whisper large-v3-turbo sin ajustar | 25,0 | 22,6 | 27,5 | 21,3 | 28,6 | 36,9 |

Habla conversacional, de radiodifusión y code-switched de Pakistán:

| Modelo | CSaLT (conversacional) | UrduSpeech (radiodifusión) | UrduSpeech (code-switched) |
|---|---|---|---|
| Este modelo | 11,7 | 13,9 | 15,1 |
| Este modelo, variante rights-clear | 12,9 | 16,4 | 40,0 |
| Mejor otro modelo público de urdu | 15,7 | 19,3 | 45,3 |
| Whisper large-v3-turbo sin ajustar | 19,6 | 24,5 | 52,9 |

Otras métricas:

| Métrica | Este modelo | Variante rights-clear |
|---|---|---|
| Grabaciones de uno a dos minutos (FLEURS unidos), WER % | 14,6 | 13,8 |
| Grabaciones conversacionales largas (CSaLT), WER % | 12,0 | 13,0 |
| Velocidad en clips cortos, veces tiempo real | 3,4 | 3,8 |
| Velocidad en grabaciones largas, veces tiempo real | 7,5 | 8,4 |
| Inglés (FLEURS en_us), WER % | 6,4 | 6,3 |

## Requisitos de hardware

- VRAM estimada: el archivo Q8_0 ocupa 886 MB; en CPU no requiere VRAM. En GPU, la inferencia cabe holgadamente en 2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) puede ejecutar el modelo; también A100 o H100 para despliegues de alto throughput.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM, y en CPU sin GPU.
- Opciones de despliegue: transcribe.cpp (motor de Handy), whisper.cpp (archivos ggml-*.bin), y presumiblemente cualquier runtime compatible con GGUF para Whisper.
- Latencia y throughput: 3,4 veces tiempo real en clips cortos y 7,5 veces tiempo real en grabaciones largas, medidos en CPU de escritorio con 8 hilos y el archivo de 8 bits en el motor de Handy.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER medio urdu (4 conjuntos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Urdu Whisper Turbo (este modelo) | 809 M | segmentos de 30 s, audio de cualquier duración | 12,4 | CC BY-SA 4.0 | Hugging Face, GGUF/ggml |
| urdu-asr/whisper-large-v3-ur | no disponible | no disponible | 16,9 | no disponible | Hugging Face |
| Whisper large-v3-turbo (OpenAI) | 809 M | segmentos de 30 s | 25,0 | MIT | Hugging Face, múltiples runtimes |
| OpenAI gpt-transcribe (servicio) | no disponible | no disponible | 23,0 (con errores de script contabilizados) | propietaria | API de pago |

## Limitaciones y advertencias

- La mayor parte del audio de entrenamiento es habla leída o con guion y la mayoría de los hablantes son de India; el habla conversacional pakistaní es más difícil (CSaLT es la medida honesta: 11,7 % de WER).
- Los errores más frecuentes son en números, nombres propios y palabras poco comunes.
- Los conjuntos UrduSpeech proceden del mismo tipo de programas que parte de los datos de entrenamiento, por lo que favorecen al modelo; no deben tomarse como medida independiente.
- La variante rights-clear es peor en habla conversacional y de radiodifusión pakistaní (2 a 5 puntos) y escribe palabras inglesas en script urdu.
- Licencia CC BY-SA 4.0: si se publica una versión modificada del modelo, debe compartirse bajo la misma licencia y acreditar el proyecto; el texto generado por el modelo pertenece al usuario.
- Parte del audio de entrenamiento procede de emisiones de televisión y YouTube (UrduSpeech), lo que puede plantear dudas sobre derechos; el autor ofrece un canal para reclamaciones.
- No se dispone de información sobre sesgos demográficos específicos más allá de la sobrerrepresentación de hablantes de India.
- Riesgo de alucinación inherente a los modelos Whisper en segmentos con silencio o ruido extremo; no se documenta en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/umairmukati/urdu-whisper-turbo
- Repositorio del proyecto (código, benchmark, puntuación): https://github.com/umairmukati/urdu-asr
- Aplicación Handy: https://handy.computer
- Motor transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Otros modelos del autor: https://huggingface.co/umairmukati/urdu-gigaam y https://huggingface.co/umairmukati/urdu-fastconformer
- Reclamaciones sobre datos de entrenamiento: https://github.com/umairmukati/urdu-asr/issues
