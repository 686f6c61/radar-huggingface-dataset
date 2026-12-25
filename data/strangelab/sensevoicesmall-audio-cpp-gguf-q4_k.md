# strangelab/SenseVoiceSmall-audio.cpp-GGUF-Q4_K

## Resumen

SenseVoiceSmall-audio.cpp-GGUF-Q4_K es una cuantizacion en formato GGUF (Q4_K) de SenseVoiceSmall, el modelo de reconocimiento automatico del habla (ASR) desarrollado por FunAudioLLM y publicado en el ecosistema FunASR/ModelScope. Lo distribuye el usuario strangelab y esta empaquetado especificamente para ejecutarse en CPU mediante el runtime audio.cpp y la variante llama-funasr de FunASR.

El modelo resuelve la transcripcion offline de voz en cinco idiomas (chino mandarin, cantonés, ingles, japones y coreano) con deteccion automatica de idioma, en un unico fichero de 138.090.208 bytes (unos 138 MB). Con 233.999.728 parametros en el modelo base, la version Q4_K reduce el peso descargable un 45,7 % frente al Q8_0 oficial (254.211.200 bytes) manteniendo una tasa media de error del 10,28 % en el test FLEURS frente al 9,70 % del Q8_0.

Su relevancia ahora es doble: por un lado demuestra que es viable hacer ASR multilingue enteramente en CPU con ~205 MB de memoria residente pico; por otro, sus mediciones publicadas muestran que esta cuantizacion Q4_K supera a la Q4_0 de AIRsLight (11,14 % de error medio) con un tamano practicamente identico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SenseVoice (ASR no autorregresivo de FunASR); arquitectura interna no detallada en la model card |
| Parametros totales | 233.999.728 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (esta publicacion); referencias en la model card a Q4_0, Q5_0 y Q8_0 |
| Idiomas soportados | zh (mandarin), yue (cantonés), en, ja, ko; deteccion automatica de idioma |
| Licencia | funasr-model-license-v1.1 (etiqueta "other") |
| Formato de pesos | GGUF |
| Tamano del fichero Q4_K | 138.090.208 bytes (~138 MB) |
| Libreria / runtime | gguf; audio.cpp 0.9.8 y FunASR runtime-llamacpp-v0.2.6 |
| Modelo base | FunAudioLLM/SenseVoiceSmall |
| Tarea | automatic-speech-recognition |
| Descargas / likes (Hub) | 1054 / 0 |

## Arquitectura y entrenamiento

La model card de esta cuantizacion no detalla la arquitectura interna del modelo base SenseVoiceSmall, ni el volumen o composicion de los datos de entrenamiento, ni si se aplico RLHF o DPO. Lo unico documentado es que se trata de un modelo ASR de FunASR/SenseVoice, empaquetado en GGUF y ejecutable con audio.cpp y con el runtime llama-funasr de FunASR, que en las pruebas realizadas sobre el modelo corre en CPU.

La innovacion destacable de esta publicacion no esta en el modelo base, sino en el proceso de cuantizacion y su evaluacion: se compara Q4_K frente a Q4_0 (AIRsLight), Q5_0 (AIRsLight) y Q8_0 (oficial) con el mismo conjunto de 200 clips de FLEURS (40 por idioma), deteccion automatica de idioma y sin VAD en el caso de FunASR. Los resultados indican que Q4_K reduce las ediciones respecto a Q4_0 en 71 clips y las aumenta en 35; ademas, sobre 200 clips, 157 transcripciones etiquetadas son identicas entre audio.cpp y FunASR.

## Capacidades

- Reconocimiento automatico del habla (speech-to-text) offline en zh, yue, en, ja y ko.
- Deteccion automatica del idioma de la grabacion.
- Transcripcion de grabaciones cortas: las pruebas se hicieron con 200 clips FLEURS de 40 por idioma.
- Ejecucion en CPU sin GPU, con ~205 MB de memoria residente pico en FunASR.
- Compatible con dos runtimes: audio.cpp (0.9.8) y FunASR runtime-llamacpp-v0.2.6.
- Salida de transcripciones etiquetadas (tagged transcripts) en el caso de FunASR.
- No se documentan en la informacion disponible capacidades de traduccion, diarizacion de hablantes, puntuacion, tool calling ni agentes.

## Casos de uso

- Subtitulado offline de grabaciones multilingues: procesar lotes de audio corto en servidores sin GPU usando un unico fichero GGUF de 138 MB y deteccion automatica de idioma, lo que evita configurar un idioma por fichero.
- Transcripcion en el borde (edge) y dispositivos con recursos limitados: el pico de memoria residente medido de 205,3 MB permite ejecutar el modelo en portatiles, mini-PC o contenedores pequenos donde no caben modelos ASR mayores.
- Procesamiento por lotes en CI/CD o pipelines de datos: el tiempo mediano de 0,617 s por proceso CLI nuevo en FunASR sobre Apple M4 permite transcribir cientos de clips en minutos con paralelizacion por proceso.
- Archivado y busqueda de audio historico: transcribir un archivo de grabaciones en los cinco idiomas soportados y volcarlas a un indice de texto para busqueda posterior, sin coste de API.
- Prototipado de asistentes de voz en CPU: integrar el modelo como primer eslabon de un pipeline ASR local antes de enviar el texto a un LLM, reduciendo dependencia de servicios externos.
- Evaluacion comparativa de cuantizaciones: usar los datos publicados (Q4_K vs Q4_0/Q5_0/Q8_0 sobre FLEURS) como referencia para decidir el equilibrio entre 138 MB y 254 MB de peso descargable en un despliegue concreto.
- Transcripcion de contenido en cantonés y mandarin para mercados de habla china, donde la cobertura de ASR open source de calidad es mas limitada que en ingles.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre FLEURS test, 40 clips por idioma, 5 idiomas, deteccion automatica de idioma. CER para idiomas con escritura no latina, WER para ingles.

**audio.cpp 0.9.8 en CPU:**

| Metrica | Q4_K (este modelo) | AIRsLight Q4_0 | AIRsLight Q5_0 | Oficial Q8_0 |
|---|---|---|---|---|
| Tamano de descarga (bytes) | 138.090.208 | 138.086.976 | 167.117.312 | 254.211.200 |
| Error medio 5 idiomas (%) | 10,28 | 11,14 | 9,81 | 9,70 |
| Mandarin CER (%) | 9,32 | 9,45 | 8,88 | 8,88 |
| Cantonés CER (%) | 13,00 | 13,60 | 13,08 | 13,15 |
| Ingles WER (%) | 11,15 | 12,79 | 10,60 | 10,38 |
| Japones CER (%) | 8,06 | 8,94 | 7,36 | 7,27 |
| Coreano CER (%) | 9,85 | 10,94 | 9,12 | 8,81 |

Unidades de referencia: 1577 caracteres en mandarin, 1346 en cantonés, 915 palabras en ingles, 2160 caracteres en japones, 1929 en coreano.

**FunASR runtime-llamacpp-v0.2.6 en CPU Apple M4 (un proceso por WAV, sin VAD):**

| Metrica | Q4_K | AIRsLight Q4_0 | AIRsLight Q5_0 | Oficial Q8_0 |
|---|---|---|---|---|
| Error medio 5 idiomas (%) | 10,26 | 11,18 | 9,86 | 9,67 |
| Memoria residente pico mediana (MB decimales) | 205,3 | 205,1 | 235,7 | 327,9 |
| Tiempo de reloj mediano por proceso CLI nuevo (s) | 0,617 | 0,610 | 0,774 | 0,642 |

Concordancia entre runtimes: 157 de 200 transcripciones etiquetadas identicas entre Q4_K en audio.cpp y FunASR; 71 clips con menos ediciones que Q4_0 y 35 con mas.

## Requisitos de hardware

- Inferencia en CPU: es el escenario principal documentado. La model card afirma explicitamente "transcribe speech offline with one 138 MB file" y las mediciones se hicieron con audio.cpp 0.9.8 en CPU y con FunASR en CPU Apple M4.
- Memoria: 205,3 MB de pico residente mediano con Q4_K en FunASR (medido en MB decimales). No se publica requisito de VRAM porque no se evaluo en GPU.
- GPU: no disponible. No hay datos de ejecucion en A100, H100, RTX 4090 u otras GPU en la informacion proporcionada.
- Opciones de despliegue: audio.cpp 0.9.8, FunASR runtime-llamacpp-v0.2.6 y, por el formato GGUF, cualquier runtime compatible con GGUF que soporte el tipo de modelo sense_asr/llama-funasr-sensevoice; no se detallan otras opciones.
- Latencia: 0,617 s de tiempo de reloj mediano por proceso CLI nuevo en FunASR para una grabacion corta, incluyendo arranque del proceso.
- Throughput: no disponible de forma agregada; con procesos independientes y 0,617 s por clip se pueden estimar ordenes de magnitud, pero no se publica una cifra de throughput medida.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Tamano descargable | Error medio 5 idiomas (medido) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SenseVoiceSmall Q4_K (este) | 233.999.728 (base) | zh, yue, en, ja, ko | 138.090.208 B | 10,28 % (audio.cpp) / 10,26 % (FunASR) | funasr-model-license-v1.1 | GGUF en Hugging Face |
| SenseVoiceSmall Q4_0 AIRsLight | 233.999.728 (base) | zh, yue, en, ja, ko | 138.086.976 B | 11,14 % / 11,18 % | funasr-model-license-v1.1 | referenciado en la model card |
| SenseVoiceSmall Q5_0 AIRsLight | 233.999.728 (base) | zh, yue, en, ja, ko | 167.117.312 B | 9,81 % / 9,86 % | funasr-model-license-v1.1 | referenciado en la model card |
| SenseVoiceSmall Q8_0 oficial | 233.999.728 (base) | zh, yue, en, ja, ko | 254.211.200 B | 9,70 % / 9,67 % | funasr-model-license-v1.1 | referenciado en la model card |

No se dispone en la informacion proporcionada de comparaciones con modelos ASR de otros autores (por ejemplo, familia Whisper).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; el modelo se evalua unicamente sobre FLEURS, que no representa necesariamente dominios como ruido industrial, acentos fuertes o audio telefónico.
- Riesgo de alucinacion: los modelos ASR pueden inventar texto en silencios o segmentos ininteligibles; las pruebas se hicieron sin VAD, por lo que no hay datos sobre comportamiento con silencios largos.
- Limitaciones de idioma: solo se cubren zh, yue, en, ja y ko; el castellano no esta soportado. La calidad en cantonés es la mas baja (CER del 13,00 % con Q4_K).
- Tamano de las pruebas: 200 clips cortos (40 por idioma) y resultados marcados como no verificados; las cifras deben tratarse como orientativas.
- Restricciones de licencia: la licencia funasr-model-license-v1.1 es "other", no OSI, y debe revisarse el texto completo antes de un uso comercial. No se indica en la ficha que el uso comercial este permitido sin condiciones.
- El fichero esta empaquetado para audio.cpp y FunASR; otros runtimes GGUF pueden no reconocer el tipo de modelo sense_asr sin soporte especifico.
- Reputacion del repositorio: 0 likes y autor no oficial (strangelab), no es la publicacion de FunAudioLLM; conviene validar el fichero frente al modelo base oficial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strangelab/SenseVoiceSmall-audio.cpp-GGUF-Q4_K
- Modelo base: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Texto de la licencia FunASR: https://raw.githubusercontent.com/modelscope/FunASR/58830eca4012644aac0c3218c3ccc7d98f003fda/MODEL_LICENSE
- Dataset de evaluacion: google/fleurs (FLEURS test, 40 clips por idioma)
- Repositorio FunASR: no disponible en la informacion proporcionada
- Repositorio audio.cpp: no disponible en la informacion proporcionada
- Paper de SenseVoice: no disponible en la informacion proporcionada
