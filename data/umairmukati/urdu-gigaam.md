# umairmukati/urdu-gigaam

## Resumen

Urdu Gigaam es un modelo de reconocimiento automático del habla (ASR) especializado en urdu, desarrollado por el usuario umairmukati a partir del checkpoint auto-supervisado ai-sage/GigaAM-Multilingual. Emplea una arquitectura Conformer con cabeza CTC y está entrenado sobre 641 horas de audio en urdu (757 horas tras reponderar los corpus), lo que lo convierte en una alternativa ligera y rápida frente a Whisper para esta lengua. Con 220,8 millones de parámetros y un fichero GGUF de 272 MB en cuantización de 8 bits, está pensado para ejecutarse en CPU de escritorio con una velocidad de 68 segundos de audio por segundo de proceso.

El modelo resuelve el problema del reconocimiento de voz en urdu con un equilibrio favorable entre precisión y coste computacional: obtiene un WER medio del 14,0 % en cuatro conjuntos de prueba públicos, frente al 25,0 % de Whisper large-v3-turbo y el 16,9 % del mejor modelo público alternativo para urdu. Su integración principal es la aplicación de dictado Handy, que ejecuta el modelo localmente sin enviar audio a servidores externos, y el motor transcribe.cpp.

La relevancia actual radica en su eficiencia: es aproximadamente 20 veces más rápido que Whisper en CPU con una penalización de error moderada, y ofrece una variante "rights-clear" entrenada sin datos derivados de emisiones de televisión para quienes tengan restricciones sobre la procedencia del corpus. La licencia MIT y el formato GGUF facilitan su despliegue en entornos de escritorio y su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer encoder con cabeza CTC |
| Parametros totales | 220.802.319 (220,8 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR; procesa audio por segmentos) |
| Tipos de cuantizacion | Q8_0 (8 bits); checkpoint PyTorch en precision original |
| Idiomas soportados | Urdu (ur) |
| Licencia | MIT |
| Formato de pesos | GGUF (urdu-gigaam-Q8_0.gguf); checkpoint PyTorch en checkpoint/ |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Conformer, que combina capas de atención con convoluciones para capturar dependencias locales y globales en la secuencia de audio, con una cabeza de clasificación CTC (Connectionist Temporal Classification) para la transcripción. Parte de los pesos del checkpoint auto-supervisado ai-sage/GigaAM-Multilingual (revisión ssl, licencia MIT) y se afina para urdu. El entrenamiento se realizó sobre 641 horas de audio distinto en urdu, que ascienden a 757 horas tras reponderar los corpus, compuestos por IndicVoices (urdu), UrduSpeech, Kathbath (urdu), Common Voice (urdu) y FLEURS (urdu). No se menciona el uso de RLHF ni DPO; se trata de un ajuste supervisado con CTC.

La innovación principal es la eficiencia computacional: el modelo procesa 68 segundos de audio por segundo en una CPU AMD Ryzen 9 9950X3D con 8 hilos, lo que lo hace unas 20 veces más rápido que Whisper en el mismo hardware. Además, se ofrece una variante "rights-clear" entrenada sin UrduSpeech (544 horas de audio con licencias CC0 o CC BY), pensada para entornos donde los datos derivados de emisiones de televisión o YouTube planteen problemas legales. El modelo produce texto plano sin puntuación.

## Capacidades

- Transcripción de voz a texto en urdu, con salida en texto plano sin puntuación.
- Reconocimiento de habla leída, conversacional y de radiodifusión, con degradación en habla conversacional paquistaní y en condiciones de ruido.
- Manejo de habla con cambio de código (code-switching) entre urdu e inglés, aunque la variante principal escribe las palabras inglesas en alfabeto latino y la variante rights-clear las escribe en escritura urdu.
- Ejecución local en CPU sin necesidad de GPU, gracias a su tamaño reducido y cuantización de 8 bits.
- Integración con la aplicación Handy para dictado en tiempo real y con el motor transcribe.cpp.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; es un modelo puramente ASR.
- No dispone de modo "thinking", visión ni audio más allá de la transcripción.

## Casos de uso

- Dictado por voz en urdu en aplicaciones de escritorio: el modelo se integra en Handy y permite transcribir dictado localmente sin conexión, con una velocidad de 68× tiempo real en CPU, adecuado para usuarios que necesitan privacidad y bajo consumo de recursos.
- Transcripción de reuniones y conversaciones en urdu: con su capacidad para procesar audio largo (54,3× tiempo real en grabaciones de unos 100 segundos) y su WER del 13,9 % en conversaciones (CSaLT), es útil para generar actas o subtítulos en entornos corporativos.
- Subtitulado de contenido audiovisual en urdu: puede transcribir programas de televisión y vídeos de YouTube (WER del 18,2 % en UrduSpeech broadcast), aunque se recomienda la variante rights-clear si la procedencia de los datos de entrenamiento es una preocupación.
- Atención al cliente automatizada en urdu: el modelo puede transcribir llamadas o mensajes de voz para su posterior procesamiento por un sistema de NLP, gracias a su bajo coste computacional y su licencia MIT que permite uso comercial.
- Investigación lingüística y creación de corpus en urdu: su checkpoint PyTorch permite continuar el entrenamiento o ajuste fino con nuevos datos, y su licencia permisiva facilita la experimentación académica.
- Sistemas de accesibilidad para hablantes de urdu: integración en herramientas de voz a texto para personas con discapacidad motriz, ejecutándose en hardware de consumo sin GPU dedicada.
- Procesamiento de audio en entornos con recursos limitados: al caber en 272 MB y ejecutarse en CPU, es adecuado para dispositivos edge o servidores sin aceleradores, con una latencia baja en clips cortos.

## Benchmarks y rendimiento

Los resultados se presentan como porcentaje de Word Error Rate (WER), menor es mejor, sobre el benchmark congelado `urdu-v1` del repositorio del proyecto. La media de los primeros cuatro conjuntos (FLEURS, Common Voice 23, Kathbath, IndicVoices) se muestra en la primera columna.

| Modelo | Media primeros cuatro | FLEURS | Common Voice 23 | Kathbath | IndicVoices | SVQ (ruidoso) |
|---|---|---|---|---|---|---|
| **Este modelo** (umairmukati/urdu-gigaam) | **14,0** | 16,0 | 16,7 | 12,1 | 11,2 | 26,0 |
| Este modelo, variante rights-clear | **14,1** | 15,9 | 17,1 | 12,4 | 11,1 | 25,6 |
| OpenAI gpt-transcribe (servicio de pago, diciembre 2026) | **23,0** | 26,1 | 13,1 | 13,3 | 39,6 | 22,7 |
| Mejor otro modelo público en urdu (urdu-asr/whisper-large-v3-ur) | **16,9** | 13,2 | 15,6 | 16,0 | 22,7 | 25,2 |
| Whisper large-v3-turbo tal como se publicó | **25,0** | 22,6 | 27,5 | 21,3 | 28,6 | 36,9 |

Resultados en habla conversacional, de radiodifusión y con cambio de código (no enviados al servicio de pago):

| Modelo | CSaLT (conversacional) | UrduSpeech (radiodifusión) | UrduSpeech (code-switched) |
|---|---|---|---|
| **Este modelo** | 13,9 | 18,2 | 24,5 |
| Este modelo, variante rights-clear | 15,8 | 23,1 | 45,1 |
| Mejor otro modelo público en urdu (urdu-asr/whisper-large-v3-ur) | 15,7 | 19,3 | 45,3 |
| Whisper large-v3-turbo tal como se publicó | 19,6 | 24,5 | 52,9 |

Comparativa de velocidad y WER en grabaciones largas (fichero de 8 bits en el motor de Handy):

| Métrica | Este modelo | Variante rights-clear |
|---|---|---|
| WER en grabaciones de ~100 s (FLEURS) | 16,6 % | 16,3 % |
| WER en conversaciones de ~100 s (CSaLT) | 15,4 % | 16,9 % |
| Velocidad en clips cortos (veces tiempo real) | 68,0× | 68,3× |
| Velocidad en grabaciones largas (veces tiempo real) | 54,3× | 54,7× |

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el fichero GGUF de 8 bits ocupa 272 MB y puede ejecutarse íntegramente en CPU.
- GPU recomendadas: no son necesarias; el modelo está optimizado para CPU. En caso de usar GPU, cualquier tarjeta con al menos 1 GB de memoria libre es suficiente, aunque no se proporcionan datos de rendimiento en GPU.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) e incluso en sistemas sin GPU dedicada.
- Opciones de despliegue: transcribe.cpp (motor oficial), aplicación Handy (dictado), y el checkpoint PyTorch puede cargarse con el paquete gigaam (commit 7447938) para entrenamiento o conversión a GGUF mediante scripts/fast/export_gigaam.py del repositorio del proyecto.
- Latencia y throughput: 68 segundos de audio por segundo de proceso en CPU AMD Ryzen 9 9950X3D con 8 hilos (clips cortos); 54,3 segundos de audio por segundo en grabaciones largas. En términos de tiempo real, procesa 1 segundo de audio en aproximadamente 0,0147 segundos (clips cortos) o 0,0184 segundos (grabaciones largas).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER medio (primeros cuatro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **umairmukati/urdu-gigaam** | 220,8 M | No disponible (ASR por segmentos) | 14,0 % | MIT | Hugging Face, GGUF y PyTorch |
| urdu-asr/whisper-large-v3-ur | ~1,55 B (Whisper large-v3) | 30 s de audio | 16,9 % | No disponible en la información | Hugging Face |
| Whisper large-v3-turbo | ~809 M | 30 s de audio | 25,0 % | MIT (Whisper) | OpenAI, Hugging Face |
| OpenAI gpt-transcribe (servicio) | No disponible | No disponible | 23,0 % (con errores de script) | Propietaria | API de pago |

La comparativa se basa en los datos de la model card. El modelo de urdu-asr no especifica sus datos de entrenamiento, por lo que podría haber visto parte de los conjuntos de prueba. La variante rights-clear de este modelo también se incluye en la tabla de benchmarks con resultados ligeramente distintos.

## Limitaciones y advertencias

- La mayor parte del audio de entrenamiento es leído o guiado, y la mayoría de los hablantes son de India; el habla conversacional paquistaní es más difícil, con un WER del 13,9 % en CSaLT (la medida independiente más honesta).
- Los errores más frecuentes se producen en números, nombres propios y palabras poco comunes.
- El modelo es solo para urdu y no genera puntuación fiable; la salida es texto plano.
- La variante principal escribe las palabras inglesas en alfabeto latino, mientras que la variante rights-clear las escribe en escritura urdu, lo que puede afectar a la consistencia en habla con cambio de código.
- La variante rights-clear es hasta 2 puntos peor en habla conversacional paquistaní y entre 2,5 y 5 puntos peor en habla de radiodifusión.
- Los conjuntos UrduSpeech (radiodifusión y code-switched) provienen del mismo tipo de programas que parte de los datos de entrenamiento, por lo que los resultados en ellos pueden estar inflados.
- El modelo base GigaAM-Multilingual tiene licencia MIT, y el modelo derivado también es MIT, lo que permite uso comercial; sin embargo, algunos corpus de entrenamiento (UrduSpeech) provienen de grabaciones de televisión y YouTube, lo que puede plantear dudas sobre derechos en determinadas jurisdicciones; para esos casos existe la variante rights-clear.
- Riesgo de alucinación: como todo modelo ASR, puede generar transcripciones plausibles pero incorrectas en audio ruidoso o con acentos no representados en el entrenamiento.
- No se han documentado sesgos específicos más allá de la sobrerrepresentación de hablantes de India y la menor adaptación al habla paquistaní.

## Enlaces

- Hugging Face: https://huggingface.co/umairmukati/urdu-gigaam
- Repositorio del proyecto: https://github.com/umairmukati/urdu-asr
- Aplicación Handy: https://handy.computer
- Motor transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Dataset UrduSpeech: https://huggingface.co/datasets/ASLP-lab/UrduSpeech
- Dataset Kathbath: https://huggingface.co/datasets/ai4bharat/Kathbath
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
