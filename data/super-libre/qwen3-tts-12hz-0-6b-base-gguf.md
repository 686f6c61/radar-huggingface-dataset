# super-libre/Qwen3-TTS-12Hz-0.6B-Base-GGUF

## Resumen

Qwen3-TTS-12Hz-0.6B-Base es un modelo de texto a voz (text-to-speech) de la familia Qwen3-TTS desarrollado por el equipo Qwen de Alibaba Cloud. La variante Base esta disenada especificamente para clonacion de voz: dado un audio de referencia corto (de hasta 30 segundos), reproduce la voz del hablante para generar nuevo audio a partir de texto. El modelo trabaja con una tasa de 12 Hz, lo que indica la frecuencia de tokens de audio que produce su tokenizador de voz.

Esta ficha corresponde a la conversion GGUF realizada por el usuario super-libre para su uso con llama.cpp, no al modelo original en safetensors. El repositorio contiene dos ficheros: el modelo principal ("talker") cuantizado a Q4_K_M (361 MB) y un fichero `mmproj` en BF16 (761 MB) que incluye el codificador de hablante (ECAPA-TDNN), el codificador del tokenizador de voz (Mimi), el predictor de codigos y el decodificador de codec (code2wav). Con 602 millones de parametros, es un modelo ligero que puede ejecutarse en CPU, aunque con latencias mayores que en GPU.

Su relevancia radica en que permite clonacion de voz local y sin dependencias de servicios en la nube, con licencia Apache 2.0 y compatibilidad con el ecosistema llama.cpp. La conversion mantiene una fidelidad muy alta respecto al original: el autor reporta una tasa de error de palabras (WER) del 2,02 % frente al 2,25 % del modelo original en safetensors, y una similitud de hablante identica (0,986 de media).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de texto a voz basado en transformer (talker) con tokenizador de voz Mimi, codificador de hablante ECAPA-TDNN, predictor de codigos y decodificador de codec (code2wav) |
| Parametros totales | 602.341.376 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (talker); mmproj en BF16 con F16/F32 donde llama.cpp lo requiere |
| Idiomas soportados | No disponibles en los metadatos; el ejemplo de la model card usa `--tts-lang english` |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo combina varios componentes. El "talker" es el modelo de texto que genera los tokens de audio; en esta conversion GGUF tiene 169 tensores Q4_K, 113 F32 y 29 Q6_K. El fichero `mmproj` agrupa el resto de la cadena: un codificador de hablante ECAPA-TDNN que extrae el embedding del hablante a partir de la grabacion de referencia, un codificador del tokenizador de voz Mimi que convierte el audio de referencia en codigos, un predictor de codigos y un decodificador de codec code2wav que reconstruye la forma de onda. El `mmproj` se mantiene a precision completa (289 tensores F32, 139 BF16, 77 F16) porque el cuantizador del tokenizador de voz selecciona codigos por vecino mas cercano en el codebook, y pequenos errores cambiarian los codigos.

La cuantizacion del talker se hizo con `llama-quantize` estandar a Q4_K_M sin matriz de importancia (imatrix), ya que el autor indica que en los modelos CustomVoice de esta familia una imatrix calculada con texto generico empeoro el habla (mayor WER y algunas frases corruptas). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo original. La conversion se realizo con llama.cpp en el commit `9f7ebbc`, sin modificaciones al conversor.

## Capacidades

- Generacion de texto a voz (text-to-speech) a partir de texto escrito.
- Clonacion de voz a partir de una grabacion de referencia de hasta 30 segundos.
- Dos modos de clonacion: con transcripcion de la referencia (modo "ICL", el mas fiel a la voz) y sin transcripcion (usando solo el embedding del hablante).
- Soporte de seleccion de idioma mediante el parametro `--tts-lang` (el ejemplo de la model card usa `english`).
- Integracion con llama.cpp mediante la herramienta `llama-tts`.
- Capacidad de ejecucion en CPU (verificado por el autor) y en GPU (probado en RTX 3090 con un runtime separado).
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada mas alla de la referencia de voz.

## Casos de uso

- Clonacion de voz para audiolibros y narracion: el modelo puede generar narracion con la voz de un locutor concreto a partir de una muestra de 30 segundos, manteniendo la identidad vocal (similitud de hablante de 0,986 en las pruebas del autor).
- Atencion al cliente con voz personalizada: permite generar respuestas habladas con la voz de un agente o marca concreto sin servicios en la nube, usando el modo ICL con transcripcion para maxima fidelidad.
- Generacion de audio para accesibilidad: conversion de articulos, documentacion o correos a audio con una voz clonada del usuario, ejecutable en local en CPU.
- Doblaje y localizacion de contenido: generacion de pistas de voz en ingles (y potencialmente otros idiomas) a partir de guiones, con control de la voz mediante referencia.
- Prototipado de asistentes de voz: integracion en pipelines de llama.cpp para generar respuestas habladas en aplicaciones de escritorio o servidor sin depender de APIs externas.
- Investigacion en sintesis de voz: base ligera (602 M de parametros) para experimentar con clonacion de voz, cuantizacion y evaluacion de WER con faster-whisper.
- Generacion de avisos y notificaciones habladas: sintesis rapida de mensajes cortos con una voz consistente en sistemas embebidos o servidores sin GPU.

## Benchmarks y rendimiento

El autor de la conversion reporta las siguientes comprobaciones frente al modelo original en safetensors:

| Prueba | Resultado GGUF | Resultado original | Notas |
|---|---|---|---|
| Codigos del tokenizador de voz (2 clips de LibriSpeech) | 2095/2096 y 1631/1632 codigos identicos | Referencia | Todos los codigos del primer codebook identicos |
| Embedding de hablante | Similitud coseno 1,000000 | Referencia | Pesos BF16 del checkpoint original |
| Salida del decodificador de codec | 34,4 dB respecto al original | Referencia | Redondear todos los pesos a BF16 daria 23,0 dB |
| WER (30 frases en ingles, 2 semillas, faster-whisper large-v3-turbo) | 2,02 % sobre 2180 palabras | 2,25 % | Similitud de hablante 0,986 de media en ambos |
| Transcripcion con `llama-tts` en CPU (modo ICL) | Transcripcion palabra por palabra | No aplica | Prueba cualitativa |

Las unicas frases con WER superior al 20 % en ambos modelos fueron normalizaciones de numeros y ortografia ("9.30", "seashells"). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo de texto a voz.

## Requisitos de hardware

- VRAM estimada para inferencia: el talker Q4_K_M ocupa 361 MB y el `mmproj` BF16 ocupa 761 MB, aproximadamente 1,1 GB en total, mas el overhead del runtime.
- GPU recomendadas: el autor verifico el funcionamiento en una RTX 3090 con un runtime separado; por tamano, cabe en cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.).
- Ejecucion en CPU: verificada por el autor con `llama-tts` (la salida se transcribio palabra por palabra).
- Opciones de despliegue: llama.cpp (`llama-tts`), con los dos ficheros GGUF (talker y `mmproj`); no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Clonacion de voz | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-0.6B-Base (GGUF, esta ficha) | 602 M | No disponible | Si (con o sin transcripcion) | Apache 2.0 | GGUF |
| Qwen3-TTS-12Hz-0.6B-CustomVoice (GGUF, super-libre) | No disponible | No disponible | No documentada | Apache 2.0 | GGUF |
| Qwen3-TTS-12Hz-1.7B-Base (GGUF, ggml-org) | No disponible | No disponible | Si, solo desde embedding de hablante (mmproj antiguo) | No disponible | GGUF |
| Qwen/Qwen3-TTS-12Hz-0.6B-Base (original) | No disponible | No disponible | Si | Apache 2.0 | Safetensors |

La diferencia clave frente a la version de ggml-org (1.7B) es que el `mmproj` de esta conversion incluye el codificador del tokenizador de voz, lo que permite clonar a partir de la grabacion de referencia y no solo del embedding del hablante. Frente a la variante CustomVoice, esta version Base esta orientada a clonacion y no a voces predefinidas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo de voz, puede heredar sesgos de los datos de entrenamiento del modelo original.
- Riesgo de alucinacion: en sintesis de voz se manifiesta como errores de pronunciacion o palabras mal generadas; el autor reporta WER del 2,02 % en ingles con faster-whisper, con fallos en normalizaciones de numeros y ortografia.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el ejemplo de uso emplea ingles (`--tts-lang english`) y no se confirma el soporte de otros idiomas. La grabacion de referencia debe ser de 30 segundos o menos.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, con atribucion (Copyright 2026 Alibaba Cloud en el fichero LICENSE copiado de QwenLM/Qwen3-TTS).
- Caveats para produccion: la conversion no esta afiliada al equipo Qwen; el `mmproj` debe mantenerse a precision completa (no cuantizar) porque el tokenizador de voz selecciona codigos por vecino mas cercano; no se recomienda usar imatrix con texto generico; el rendimiento en CPU puede ser lento para produccion en tiempo real; las formas de tensor se escriben con las 4 dimensiones (con 1s finales) y el lector debe descartarlas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/super-libre/Qwen3-TTS-12Hz-0.6B-Base-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Repositorio QwenLM/Qwen3-TTS: https://github.com/QwenLM/Qwen3-TTS
- Licencia Apache 2.0: https://github.com/QwenLM/Qwen3-TTS/blob/main/LICENSE
- Commit de llama.cpp usado: https://github.com/ggml-org/llama.cpp/commit/9f7ebbcb92adac5dda02cd4ed6d92e3d796f4567
- Conversion relacionada (CustomVoice): https://huggingface.co/super-libre/Qwen3-TTS-12Hz-0.6B-CustomVoice-GGUF
- Conversion relacionada (1.7B Base): https://huggingface.co/ggml-org/Qwen3-TTS-12Hz-1.7B-Base-GGUF
