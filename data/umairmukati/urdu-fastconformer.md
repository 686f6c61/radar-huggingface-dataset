# umairmukati/urdu-fastconformer

## Resumen

Urdu FastConformer es un modelo de reconocimiento automatico del habla (ASR) especializado en urdu, desarrollado por el usuario umairmukati a partir de los pesos de NVIDIA Parakeet TDT-CTC de 110M parametros. Se trata de un FastConformer con cabeza transducer al que se le ha sustituido el vocabulario original por uno nuevo en urdu y se ha reentrenado sobre 641 horas de habla en urdu (757 horas tras reponderar los corpus), combinando fuentes como IndicVoices, UrduSpeech, Kathbath, Common Voice y FLEURS. El resultado es un modelo compacto de 114.113.670 parametros que cabe en 135 MB en cuantizacion de 8 bits.

Su relevancia radica en dos factores: por un lado, ofrece un WER medio del 16,0 % en cuatro conjuntos de prueba publicos de urdu, mejor que el servicio de pago gpt-transcribe (23,0 %) y que el mejor modelo publico alternativo, whisper-large-v3-ur (16,9 %); por otro, su eficiencia es notable, procesando audio a unas 180 veces el tiempo real en una CPU de escritorio (AMD Ryzen 9 9950X3D con 8 hilos), lo que lo hace viable en local sin GPU.

El modelo se distribuye en formato GGUF para transcribe.cpp y la aplicacion de dictado Handy, y tambien como modelo NeMo para reentrenamiento. Esta pensado para dictado y transcripcion en local, con la privacidad que implica que el audio no salga del equipo. Existe ademas una variante "rights-clear" entrenada sin UrduSpeech, para quienes tengan problemas con datos derivados de television.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con cabeza transducer (TDT-CTC), derivada de nvidia/parakeet-tdt_ctc-110m |
| Parametros totales | 114.113.670 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (Q8_0 en GGUF); pesos NeMo sin cuantizar en la carpeta nemo/ |
| Idiomas soportados | urdu (ur) unicamente |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF (urdu-fastconformer-Q8_0.gguf) y NeMo (.nemo) |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA Parakeet TDT-CTC de 110M parametros, un FastConformer con cabeza transducer TDT-CTC. Sobre esa base se sustituyo el vocabulario por uno nuevo en urdu y se reentreno primero para urdu y despues sobre grabaciones unidas. El entrenamiento cubre 641 horas de habla en urdu distintas, que pasan a 757 horas tras reponderar los corpus. Las fuentes son IndicVoices (CC BY 4.0), UrduSpeech (audio de television y YouTube), Kathbath (CC0/CC BY 4.0), Common Voice (CC0) y FLEURS (CC BY 4.0). Los pesos iniciales son de NVIDIA bajo CC BY 4.0.

No se detalla en la informacion disponible si hubo RLHF, DPO ni tecnicas de decodificacion especulativa. La innovacion principal es la eficiencia: el modelo procesa 183 segundos de audio por segundo en CPU de escritorio con 8 hilos (182,9 veces tiempo real en clips cortos y 176,9 en grabaciones largas), y se distribuye en un unico fichero GGUF de 135 MB. La conversion a GGUF se realiza con el script `scripts/fast/export_nemo.py` del repositorio del proyecto, y el modelo NeMo se carga con `nemo.collections.asr.models.ASRModel.restore_from(path)` en NeMo 2.8.

## Capacidades

- Transcripcion de voz a texto en urdu, tanto habla leida como conversacional.
- Reconocimiento de habla con ruido moderado (conjunto SVQ), con WER del 27,9 %.
- Manejo de habla con cambio de codigo (code-switching urdu-ingles), con WER del 24,6 % en UrduSpeech code-switched.
- Ejecucion local en CPU sin GPU, a traves de transcribe.cpp y la app Handy.
- Integracion en la app de dictado Handy como modelo personalizado.
- Reentrenamiento posterior gracias a los pesos NeMo incluidos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- Capacidades multilingues: no, solo urdu.
- No dispone de modo thinking, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Dictado personal en local: el usuario instala el fichero GGUF en Handy y dicta en urdu sin que el audio salga de su equipo; la velocidad de 180 veces tiempo real permite transcripcion practicamente instantanea en CPU.
- Transcripcion de reuniones y entrevistas en urdu: con grabaciones de unos 100 segundos el WER es del 17,9 % en conversaciones (CSaLT), adecuado para actas y resumenes posteriores.
- Subtitulado de contenido audiovisual en urdu: el modelo procesa grabaciones largas a 176,9 veces tiempo real, lo que permite generar subtitulos de programas completos en minutos.
- Investigacion en ASR de bajos recursos: los pesos NeMo permiten reentrenar y afinar sobre nuevos corpus de urdu, y el repositorio del proyecto incluye scripts de exportacion a GGUF.
- Atencion al cliente en urdu: transcripcion de llamadas grabadas para analisis de calidad y busqueda, con la ventaja de que puede desplegarse on-premise por su tamano reducido.
- Aplicaciones de accesibilidad: dictado por voz para usuarios de urdu en equipos modestos, ya que el modelo cabe en 135 MB y funciona sin GPU.
- Procesamiento por lotes de archivos de audio en servidores sin GPU: al no requerir acelerador, se puede escalar horizontalmente en CPU con coste bajo.

## Benchmarks y rendimiento

WER en %, menor es mejor, sobre el benchmark congelado `urdu-v1` del repositorio del proyecto:

| Modelo | Media de los cuatro primeros | FLEURS | Common Voice 23 | Kathbath | IndicVoices | SVQ (con ruido) |
|---|---|---|---|---|---|---|
| Este modelo (urdu-fastconformer) | 16,0 | 19,2 | 18,2 | 13,6 | 12,9 | 27,9 |
| Este modelo, variante rights-clear | 16,1 | 19,3 | 18,8 | 13,3 | 12,9 | 27,9 |
| OpenAI gpt-transcribe (servicio de pago, diciembre 2026) | 23,0 | 26,1 | 13,1 | 13,3 | 39,6 | 22,7 |
| Mejor otro modelo publico de urdu (urdu-asr/whisper-large-v3-ur) | 16,9 | 13,2 | 15,6 | 16,0 | 22,7 | 25,2 |
| Whisper large-v3-turbo tal como se publico | 25,0 | 22,6 | 27,5 | 21,3 | 28,6 | 36,9 |

Habla conversacional, de difusion y con cambio de codigo de Pakistan (no enviada al servicio de pago):

| Modelo | CSaLT (conversacional) | UrduSpeech (difusion) | UrduSpeech (code-switched) |
|---|---|---|---|
| Este modelo | 17,2 | 21,7 | 24,6 |
| Este modelo, variante rights-clear | 17,9 | 25,2 | 46,0 |
| urdu-asr/whisper-large-v3-ur | 15,7 | 19,3 | 45,3 |
| Whisper large-v3-turbo | 19,6 | 24,5 | 52,9 |

El autor advierte que los dos conjuntos de UrduSpeech comparten tipo de programas con parte de los datos de entrenamiento, por lo que favorecen al modelo; CSaLT es la medida independiente. En grabaciones de unos 100 segundos, el WER es del 19,3 % (FLEURS) y del 17,9 % (CSaLT), con velocidades de 182,9 y 176,9 veces tiempo real respectivamente.

## Requisitos de hardware

- VRAM estimada: no aplica en CPU; en GPU, el modelo de 114M parametros en 8 bits ocupa unos 135 MB de pesos, por lo que la VRAM necesaria es minima (menos de 1 GB con margen para activaciones).
- GPU recomendadas: cualquier GPU moderna sirve, pero el modelo esta optimizado para CPU; no se publican requisitos de GPU especificos.
- Cabe en cualquier GPU de consumo e incluso en CPU de escritorio; el benchmark se hizo con un AMD Ryzen 9 9950X3D con 8 hilos.
- Opciones de despliegue: transcribe.cpp (motor de Handy), aplicacion Handy como modelo personalizado, y NeMo 2.8 para reentrenamiento y exportacion a GGUF.
- Latencia y throughput: 182,9 veces tiempo real en clips cortos y 176,9 en grabaciones largas, medidos sobre el fichero de 8 bits en el motor de Handy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER medio (cuatro conjuntos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| urdu-fastconformer (este modelo) | 114M | no disponible | 16,0 % | CC BY 4.0 | Hugging Face, GGUF y NeMo |
| urdu-asr/whisper-large-v3-ur | no disponible (derivado de Whisper large-v3) | no disponible | 16,9 % | no disponible | Hugging Face |
| Whisper large-v3-turbo | no disponible | no disponible | 25,0 % | no disponible | Hugging Face |
| OpenAI gpt-transcribe | servicio propietario | no disponible | 23,0 % | propietaria | servicio de pago |

Frente a whisper-large-v3-ur, este modelo gana en la media general y en IndicVoices (12,9 % frente a 22,7 %), pero pierde en FLEURS (19,2 % frente a 13,2 %) y en CSaLT (17,2 % frente a 15,7 %). El autor advierte que whisper-large-v3-ur no declara sus datos de entrenamiento, por lo que podria haber visto parte de los conjuntos de prueba.

## Limitaciones y advertencias

- La mayor parte del habla de entrenamiento es leida o guiada y la mayoria de los hablantes son de India; el habla conversacional de Pakistan es mas dificil (CSaLT es la medida honesta).
- Los errores mas frecuentes se dan en numeros, nombres y palabras poco comunes.
- Solo soporta urdu y no produce puntuacion fiable.
- La variante rights-clear es peor en habla conversacional de Pakistan (hasta 2 puntos) y en difusion (2,5 a 5 puntos), y escribe palabras en ingles en escritura urdu.
- Los conjuntos UrduSpeech comparten tipo de programas con el entrenamiento, por lo que sus resultados estan inflados.
- El servicio gpt-transcribe escribio parte del habla en escritura hindi (devanagari) pese a indicarse el idioma; en los clips en que respondio en escritura urdu su WER medio baja al 12,7 %.
- Licencia CC BY 4.0: permite uso comercial con atribucion a NVIDIA y al proyecto; hay que citar ambos al redistribuir.
- El autor advierte de posibles derechos sobre parte del audio de entrenamiento derivado de television y YouTube (corpus UrduSpeech); la variante rights-clear evita ese riesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/umairmukati/urdu-fastconformer
- Repositorio del proyecto: https://github.com/umairmukati/urdu-asr
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Aplicacion Handy: https://handy.computer
- Modelo base NVIDIA: https://huggingface.co/nvidia/parakeet-tdt_ctc-110m
- Modelo alternativo whisper-large-v3-ur: https://huggingface.co/urdu-asr/whisper-large-v3-ur
