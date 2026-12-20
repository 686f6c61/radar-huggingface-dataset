# strangelab/SenseVoiceSmall-audio.cpp-GGUF-Q4_K

## Resumen

SenseVoiceSmall-audio.cpp-GGUF-Q4_K es una cuantizacion en formato GGUF (Q4_K) del modelo de reconocimiento automatico del habla FunAudioLLM/SenseVoiceSmall, publicada por el usuario strangelab para su uso con los runtimes audio.cpp y FunASR. El modelo base, desarrollado por FunAudioLLM, esta orientado a transcripcion multilingue de audio en cinco idiomas: mandarin (zh), cantonés (yue), ingles (en), japones (ja) y coreano (ko), con deteccion automatica de idioma.

La relevancia de esta publicacion radica en que comprime los pesos a 138 MB (frente a los 254 MB del Q8_0 oficial), permitiendo transcripcion offline en CPU sin GPU, con una penalizacion media de error de solo 0.58 puntos porcentuales frente al Q8_0 oficial en el conjunto de prueba FLEURS (10.28 % frente a 9.7 %). El modelo cuenta con 233.999.728 parametros y esta pensado para despliegues ligeros en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SenseVoice (ASR, no disponible el detalle interno en la informacion proporcionada) |
| Parametros totales | 233.999.728 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (esta publicacion); el autor compara tambien Q4_0, Q5_0 y Q8_0 |
| Idiomas soportados | zh (mandarin), yue (cantonés), en (ingles), ja (japones), ko (coreano) |
| Licencia | funasr-model-license-v1.1 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base SenseVoiceSmall ni sobre su proceso de entrenamiento (numero de tokens, composicion del dataset, tecnicas de alineacion o RLHF) en la informacion proporcionada. El modelo es un sistema de reconocimiento automatico del habla (pipeline `automatic-speech-recognition`) con deteccion automatica de idioma, segun los datos de evaluacion declarados por el autor.

La innovacion destacable de esta publicacion concreta es la cuantizacion Q4_K en formato GGUF para los runtimes audio.cpp y FunASR (variante `llama-funasr-sensevoice`), que reduce el tamano de descarga a 138.090.208 bytes (unos 138 MB) frente a los 254.211.200 bytes del Q8_0 oficial, manteniendo un rendimiento cercano en las cinco lenguas evaluadas.

## Capacidades

- Transcripcion automatica del habla (ASR) en cinco idiomas: mandarin, cantonés, ingles, japones y coreano.
- Deteccion automatica de idioma durante la transcripcion (segun la evaluacion declarada, con `automatic language detection`).
- Ejecucion offline en CPU sin necesidad de GPU.
- Compatibilidad con los runtimes audio.cpp (version 0.9.8 en la evaluacion) y FunASR (runtime-llamacpp-v0.2.6 en la evaluacion).
- No se mencionan en la informacion disponible capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio generativo.

## Casos de uso

- Transcripcion offline en dispositivos sin GPU: el modelo ocupa 138 MB en disco y 205,3 MB de memoria residente maxima (mediana) en la evaluacion con FunASR, por lo que puede ejecutarse en portatiles, mini-PC o entornos embebidos con CPU.
- Procesamiento por lotes de grabaciones cortas: en la evaluacion con FunASR sobre Apple M4 CPU, el tiempo mediano por proceso CLI nuevo fue de 0,617 segundos para Q4_K, lo que permite transcribir cientos de clips en minutos.
- Subtitulado y transcripcion de contenido en mandarin o cantonés: el modelo cubre zh y yue con tasas de error de caracteres del 9,32 % y el 13,0 % respectivamente en FLEURS, adecuado para generar subtitulos en esos idiomas.
- Transcripcion multilingue con deteccion automatica de idioma: al detectar el idioma automaticamente, es util en entornos donde llegan audios de hablantes de distintos idiomas sin etiquetar.
- Integracion en pipelines de audio.cpp o FunASR: al ser un GGUF compatible con `llama-funasr-sensevoice`, se puede cargar directamente en esos runtimes para aplicaciones de linea de comandos o servicios ligeros.
- Prototipado y evaluacion de ASR en recursos limitados: su tamano reducido permite comparar rapidamente cuantizaciones (Q4_K, Q4_0, Q5_0, Q8_0) en el mismo equipo sin requerir infraestructura GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor en FLEURS test (40 clips por idioma, cinco idiomas, 200 clips en total), con audio.cpp 0.9.8 en CPU y deteccion automatica de idioma:

| Metrica | Q4_K (esta publicacion) | Q4_0 (AIRsLight) | Q5_0 (AIRsLight) | Q8_0 (oficial) |
|---|---|---|---|---|
| Tamano de descarga (bytes) | 138.090.208 | 138.086.976 | 167.117.312 | 254.211.200 |
| Media de error en cinco idiomas (%) | 10.28 | 11.14 | 9.81 | 9.7 |
| CER mandarin (%) | 9.32 | 9.45 | 8.88 | 8.88 |
| CER cantonés (%) | 13.0 | 13.6 | 13.08 | 13.15 |
| WER ingles (%) | 11.15 | 12.79 | 10.6 | 10.38 |
| CER japones (%) | 8.06 | 8.94 | 7.36 | 7.27 |
| CER coreano (%) | 9.85 | 10.94 | 9.12 | 8.81 |

Resultados declarados por el autor con FunASR runtime-llamacpp-v0.2.6 en Apple M4 CPU (mismos 200 clips, un proceso por WAV, sin VAD):

| Metrica | Q4_K | Q4_0 | Q5_0 | Q8_0 |
|---|---|---|---|---|
| Media de error en cinco idiomas (%) | 10.26 | 11.18 | 9.86 | 9.67 |
| Memoria residente maxima mediana (MB) | 205.3 | 205.1 | 235.7 | 327.9 |
| Tiempo de reloj mediano por proceso CLI (s) | 0.617 | 0.61 | 0.774 | 0.642 |

Datos adicionales declarados por el autor: en FunASR, Q4_K produjo transcripciones etiquetadas identicas a audio.cpp en 157 de 200 clips; en 71 clips necesito menos ediciones que Q4_0 y en 35 clips necesito mas ediciones que Q4_0. Unidades de referencia: 1577 caracteres en mandarin, 1346 en cantonés, 915 palabras en ingles, 2160 caracteres en japones y 1929 caracteres en coreano.

## Requisitos de hardware

- VRAM estimada: no aplica para ejecucion en CPU; el modelo esta disenado para inferencia en CPU. En la evaluacion con FunASR, la memoria residente maxima mediana fue de 205,3 MB para Q4_K.
- GPU recomendadas: no disponible; la publicacion esta orientada a CPU (tag `cpu`).
- Cabe en GPU consumer: no disponible; el objetivo declarado es CPU.
- Opciones de despliegue: audio.cpp (version 0.9.8 en la evaluacion) y FunASR (runtime-llamacpp-v0.2.6 en la evaluacion); no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: en FunASR sobre Apple M4 CPU, tiempo mediano de reloj de 0,617 segundos por proceso CLI nuevo (Q4_K). No se proporcionan cifras de throughput para audio.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Formato/tamano | Media de error (5 idiomas, %) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseVoiceSmall Q4_K (esta publicacion) | 233.999.728 | GGUF, 138 MB | 10.28 (audio.cpp) / 10.26 (FunASR) | funasr-model-license-v1.1 | Hugging Face |
| SenseVoiceSmall Q4_0 (AIRsLight) | 233.999.728 | GGUF, 138 MB | 11.14 (audio.cpp) / 11.18 (FunASR) | funasr-model-license-v1.1 | Hugging Face |
| SenseVoiceSmall Q5_0 (AIRsLight) | 233.999.728 | GGUF, 167 MB | 9.81 (audio.cpp) / 9.86 (FunASR) | funasr-model-license-v1.1 | Hugging Face |
| SenseVoiceSmall Q8_0 (oficial) | 233.999.728 | GGUF, 254 MB | 9.7 (audio.cpp) / 9.67 (FunASR) | funasr-model-license-v1.1 | Hugging Face |

## Limitaciones y advertencias

- La licencia funasr-model-license-v1.1 es una licencia "other" distinta de las licencias permisivas habituales; conviene revisar sus terminos antes de cualquier uso comercial.
- La evaluacion se limita a 200 clips cortos (40 por idioma) de FLEURS; no hay datos sobre audios largos, ruido ambiental, solapamiento de hablantes ni dominio real.
- En la evaluacion con FunASR se indica explicitamente "No VAD" (sin deteccion de actividad vocal), por lo que el comportamiento con audio que contiene silencios o segmentos no hablados no esta medido.
- El cantonés (yue) presenta la tasa de error mas alta de los cinco idiomas (13,0 % CER en Q4_K), por encima del 9,32 % del mandarin y del 8,06 % del japones.
- El modelo cubre solo cinco idiomas; no se menciona soporte para castellano ni para otras lenguas.
- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`) en el model-index.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion en transcripcion ni sobre el comportamiento del modelo base SenseVoiceSmall en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/SenseVoiceSmall-audio.cpp-GGUF-Q4_K
- Modelo base: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Licencia: https://raw.githubusercontent.com/modelscope/FunASR/58830eca4012644aac0c3218c3ccc7d98f003fda/MODEL_LICENSE
