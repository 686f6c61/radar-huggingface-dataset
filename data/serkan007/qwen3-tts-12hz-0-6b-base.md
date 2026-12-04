# Serkan007/Qwen3-TTS-12Hz-0.6B-Base

## Resumen

Qwen3-TTS-12Hz-0.6B-Base es un modelo de sintesis de voz (text-to-speech) multimodal desarrollado por el equipo Qwen de Alibaba, publicado en el ecosistema de Hugging Face y replicado en el repositorio del usuario Serkan007. Forma parte de la familia Qwen3-TTS, que incluye variantes de mayor tamano, y esta especializado en clonacion de voz rapida a partir de una muestra de audio de referencia de tan solo 3 segundos, ademas de control mediante instrucciones en lenguaje natural.

El checkpoint concreto pesa 914.643.008 parametros (aproximadamente 0,6B) y emplea una arquitectura de modelo de lenguaje discreto con multiples codebooks, apoyada en el tokenizador propio Qwen3-TTS-Tokenizer-12Hz, que comprime el audio a una frecuencia de 12 Hz. Esta disenado para generacion en streaming con una latencia de extremo a extremo de hasta 97 ms, lo que lo hace apto para interacciones en tiempo real.

Es relevante ahora porque cubre 10 idiomas (chino, ingles, japones, coreano, aleman, frances, ruso, portugues, espanol e italiano), se distribuye bajo licencia Apache 2.0 (permisiva para uso comercial) y esta entrenado sobre mas de 5 millones de horas de audio. Su tamano compacto permite desplegarlo en hardware de consumo, algo poco habitual en sistemas de clonacion de voz de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje discreto multi-codebook con tokenizador acustico Qwen3-TTS-Tokenizer-12Hz |
| Parametros totales | 914.643.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se infiere soporte bfloat16) |
| Idiomas soportados | zh, en, ja, ko, de, fr, ru, pt, es, it (10 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Qwen3-TTS emplea una arquitectura universal de extremo a extremo basada en un modelo de lenguaje discreto con multiples codebooks. El audio se representa mediante el tokenizador propio Qwen3-TTS-Tokenizer-12Hz, que realiza compresion acustica eficiente y modelado semantico de alta dimension a una tasa de 12 Hz. El modelo genera directamente tokens discretos de audio condicionados por el texto y, en el caso de la clonacion, por el audio de referencia y su transcripcion.

El entrenamiento se realizo sobre mas de 5 millones de horas de datos de habla que cubren los 10 idiomas soportados, incluyendo perfiles de voz dialectales. La model card no detalla la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO; esa informacion figura como no disponible. La innovacion tecnica destacable es la generacion en streaming de baja latencia (hasta 97 ms de extremo a extremo) y el control de atributos acusticos mediante instrucciones en lenguaje natural.

## Capacidades

- Sintesis de voz multilingue en 10 idiomas con perfiles dialectales.
- Clonacion de voz rapida a partir de una muestra de audio de referencia de 3 segundos.
- Control de atributos acusticos multidimensionales mediante descripciones en lenguaje natural.
- Generacion en streaming con latencia de extremo a extremo de hasta 97 ms.
- Manejo de texto complejo con simbolos, formulas y emojis en la entrada.
- Salida de audio en formato WAV a traves de la libreria `qwen-tts`.
- Soporte de `flash_attention_2` para inferencia optimizada.
- No disponible: soporte de tool calling, agentes o razonamiento multi-paso (no aplica a un modelo TTS).

## Casos de uso

- Clonacion de voz para doblaje y localizacion: el modelo replica la voz de un hablante a partir de 3 segundos de audio y sintetiza el texto traducido en cualquiera de los 10 idiomas, lo que permite doblar contenido audiovisual manteniendo la identidad vocal.
- Asistentes de voz en tiempo real: gracias a la latencia de 97 ms en streaming, puede integrarse en sistemas conversacionales donde la respuesta hablada debe comenzar casi inmediatamente tras la generacion del texto.
- Audiolibros y narracion automatizada: con control de atributos acusticos por lenguaje natural, se pueden generar voces consistentes para capitulos largos y ajustar tono o estilo segun el genero del texto.
- Atencion al cliente telefonica: sintesis de respuestas dinamicas con una voz de marca clonada, desplegable en hardware de consumo por su tamano de 0,6B.
- Accesibilidad: conversion de texto a voz personalizada para usuarios que necesitan una voz familiar o propia, con soporte en espanol e italiano entre otros.
- Generacion de contenido para videojuegos: produccion de dialogos de personajes con voces diferenciadas y control de estilo, integrable en pipelines de build.
- Prototipado de interfaces de voz: pruebas rapidas de UX conversacional en multiples idiomas sin depender de servicios en la nube, al ser Apache 2.0 y ejecutable localmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de latencia (97 ms de extremo a extremo) y de cobertura de datos (5 millones de horas de audio, 10 idiomas), sin tablas comparativas de MOS, WER ni similitud de hablante.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB en bfloat16 para los 914 millones de parametros, mas el coste del tokenizador y del buffer de audio; el repo ocupa 2,5 GB en disco.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; A100, H100 o RTX 4090 ofrecen margen amplio y permiten `flash_attention_2`.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Opciones de despliegue: libreria oficial `qwen-tts` con PyTorch; soporte de `flash-attn` para aceleracion. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia: hasta 97 ms de extremo a extremo en modo streaming segun la model card. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Clonacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-0.6B-Base | 0,6B | 10 | Si (3 s) | Apache 2.0 | Hugging Face |
| Qwen3-TTS (variantes mayores) | no disponible | 10 | Si | Apache 2.0 | Hugging Face |
| Otros sistemas TTS open source | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye datos de rendimiento de modelos alternativos, por lo que no es posible establecer una comparativa cuantitativa con sistemas como XTTS, Bark o Fish Speech. Se indica como no disponible.

## Limitaciones y advertencias

- Riesgo de uso indebido de la clonacion de voz: la capacidad de replicar una voz con 3 segundos de audio exige consentimiento explicito del hablante y cumplimiento de la normativa de proteccion de datos y de identidad.
- Sesgos potenciales derivados del dataset de 5 millones de horas: la model card no documenta la distribucion por genero, edad o acento, por lo que puede haber infrarrepresentacion de determinados perfiles.
- Alucinacion acustica: en entradas con simbolos, formulas o emojis puede producirse una pronunciacion incorrecta o artefactos; la model card incluye ejemplos con este tipo de texto pero no reporta tasas de error.
- Limitaciones de contexto: la longitud maxima de texto por generacion no esta documentada.
- Cobertura idiomatica desigual: aunque se declaran 10 idiomas, no se detalla la calidad relativa por idioma ni el soporte de dialectos mas alla de los perfiles mencionados.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar que el audio de referencia utilizado para la clonacion cuenta con los derechos necesarios.
- Repositorio no oficial: el checkpoint esta alojado en la cuenta de un tercero (Serkan007), no en la organizacion Qwen; conviene validar la integridad de los pesos antes de usarlo en produccion.
- Advertencia etica: la sintesis de voz clonada puede emplearse en fraude o desinformacion; se recomienda marcar el audio generado y aplicar deteccion de deepfakes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Serkan007/Qwen3-TTS-12Hz-0.6B-Base
- Checkpoint oficial de referencia: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Informe tecnico (arXiv): https://huggingface.co/papers/2601.15621
- Repositorio GitHub: https://github.com/QwenLM/Qwen3-TTS
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Qwen/Qwen3-TTS
