# paloik/Qwen3-TTS-12Hz-0.6B-CustomVoice-int8-ov

## Resumen

Qwen3-TTS-12Hz-0.6B-CustomVoice-int8-ov es una conversion a formato OpenVINO IR del modelo de sintesis de voz Qwen3-TTS-12Hz-0.6B-CustomVoice, desarrollado originalmente por el equipo Qwen de Alibaba Cloud. El autor de esta conversion es el usuario paloik, que publica una version optimizada para inferencia sobre hardware Intel: CPUs, GPUs Intel Arc (integradas y discretas) y procesadores Intel Core Ultra. El modelo resuelve el problema de desplegar un sistema TTS de alta calidad con clonacion de voz y control de estilo en lenguaje natural sobre hardware de consumo Intel, sin necesidad de GPUs NVIDIA.

La innovacion principal de esta conversion es la cuantizacion mixta selectiva. En lugar de aplicar una cuantizacion uniforme INT4/INT8 que degrada la calidad del vocoder (introduciendo artefactos metalicos o roboticos), se conservan en FP16 las partes mas sensibles a la distorsion: el vocoder, el encoder de hablante y las proyecciones de embeddings. Solo el backbone del Talker LLM se comprime a INT4 asimetrico (con respaldo INT8) y el predictor de codigo acustico a INT8 asimetrico. El resultado ocupa aproximadamente 1,32 GB en disco y mantiene la fidelidad acustica.

El modelo base tiene 0,6 mil millones de parametros, soporta 10 idiomas (entre ellos el espanol) y ofrece 9 perfiles de voz integrados, ademas de control de emocion y estilo mediante instrucciones en lenguaje natural. La licencia es Apache 2.0, lo que permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basado en LLM (Talker backbone) + predictor de codigo acustico + vocoder/decoder; tokenizer de audio Qwen3-TTS-12Hz |
| Parametros totales | 0,6 mil millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 asimetrico (Talker backbone, group_size=128, ratio=0.9), INT8 asimetrico (predictor de codigo), FP16 sin cuantizar (vocoder, encoder de hablante, embeddings) |
| Idiomas soportados | en, zh, de, ja, ko, fr, es, it, pt, ru (10 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (.xml + .bin) |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina un backbone de tipo LLM (denominado Talker) que genera tokens acusticos a partir del texto de entrada, un predictor de codigo acustico que refina la secuencia de tokens, y un vocoder o decoder que reconstruye la forma de onda de audio. El tokenizer de audio integrado es Qwen3-TTS-Tokenizer-12Hz, que opera a una tasa de 12 Hz. El modelo es de tipo CustomVoice, lo que significa que incorpora perfiles de voz predefinidos y permite control de estilo y emocion mediante el parametro `instruct`.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La innovacion tecnica destacable de esta version es la cuantizacion mixta sensible a la calidad: el Talker backbone se comprime a INT4 asimetrico con un grupo de 128 y una ratio de 0.9, con respaldo INT8, mientras que el vocoder, el encoder de hablante y los embeddings se mantienen en FP16 para preservar la fase y las frecuencias altas del audio. Esta estrategia evita los artefactos tipicos de la cuantizacion uniforme en modelos TTS.

## Capacidades

- Sintesis de voz (text-to-speech) de alta calidad en 10 idiomas, incluido el espanol.
- Clonacion de voz y seleccion entre 9 perfiles integrados: Vivian, Serena, Uncle_Fu, Dylan, Eric, Ryan, Aiden, Ono_Anna y Sohee.
- Control de estilo y emocion mediante instrucciones en lenguaje natural a traves del parametro `instruct`.
- Tokenizacion de audio integrada mediante Qwen3-TTS-Tokenizer-12Hz.
- Inferencia optimizada para hardware Intel: CPUs, GPUs Intel Arc integradas y discretas, y procesadores Intel Core Ultra.
- Compatibilidad con OpenVINO GenAI y Optimum Intel para integracion en pipelines de Python.
- Soporte de cache de kernels compilados para arranques casi instantaneos tras la primera ejecucion.

## Casos de uso

- Audiolibros y narracion automatizada: el modelo puede generar narraciones con distintos perfiles de voz y control de emocion, adecuado para produccion de contenido largo en espanol y otros idiomas.
- Asistentes de voz en dispositivos locales: al ejecutarse sobre CPUs Intel y GPUs Arc integradas, permite desplegar un asistente TTS sin conexion a la nube, con baja latencia y sin envio de datos a terceros.
- Accesibilidad: conversion de texto a voz para lectores de pantalla y aplicaciones de accesibilidad en equipos con hardware Intel, incluyendo portatiles y mini-PCs.
- Generacion de voces para videojuegos y contenido interactivo: los 9 perfiles integrados y el control de estilo permiten crear dialogos variados sin necesidad de grabar actores para cada personaje.
- Localizacion de contenido multimedia: sintesis en 10 idiomas para doblaje y subtitulado automatizado de videos y presentaciones.
- Prototipado rapido de aplicaciones TTS: la integracion con OpenVINO GenAI y Optimum Intel permite a desarrolladores probar pipelines de sintesis de voz en hardware de consumo sin infraestructura dedicada.
- Sistemas de atencion al cliente con respuesta hablada: el modelo puede generar respuestas de voz naturales en tiempo real sobre servidores con CPU Intel, reduciendo costes frente a soluciones basadas en GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 2,5 GB, pero los submodelos OpenVINO suman aproximadamente 1,32 GB en disco. La huella en memoria durante la inferencia depende del dispositivo y de la cache de kernels, pero al estar el vocoder y los embeddings en FP16 y el backbone en INT4, es moderada.
- GPU recomendadas: GPUs Intel Arc discretas e integradas, Intel Core Ultra (con NPU/iGPU), y CPUs Intel. No se mencionan GPUs NVIDIA ni AMD en la informacion disponible.
- Cabe en GPU de consumo: si, en GPUs Intel Arc de consumo y en iGPUs Intel; tambien en CPU.
- Opciones de despliegue: OpenVINO GenAI (`ov_genai.Text2SpeechPipeline`) y Optimum Intel (`OVModelForTextToSpeechSeq2Seq`). Se recomienda configurar `CACHE_DIR` para cachear kernels compilados.
- Latencia y throughput: no disponibles en la informacion proporcionada. Se indica que el cache de kernels permite un arranque casi instantaneo tras la primera ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-0.6B-CustomVoice-int8-ov (este) | 0,6B | 10 | Apache 2.0 | OpenVINO IR | Intel CPU/Arc/Core Ultra |
| Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice (base) | 0,6B | 10 | Apache 2.0 | safetensors (original) | GPU generica |
| Otros modelos TTS open source de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de comparativas de rendimiento con otros modelos TTS en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- La cuantizacion, aunque selectiva, puede introducir ligeras diferencias respecto al modelo original en FP16; no se han publicado metricas objetivas de calidad (MOS, WER) en la informacion disponible.
- Riesgo de alucinacion acustica: como todo modelo generativo de voz, puede producir artefactos o pronunciaciones incorrectas en textos complejos, nombres propios o idiomas con pocos datos.
- El uso de clonacion de voz requiere consentimiento explicito de la persona cuya voz se clone; el autor advierte de cumplir la legislacion sobre medios sinteticos.
- La licencia Apache 2.0 permite uso comercial, pero se deben mantener los avisos de copyright y atribucion del modelo original de Qwen.
- El modelo esta optimizado exclusivamente para hardware Intel mediante OpenVINO; no se garantiza su funcionamiento en GPUs NVIDIA o AMD con este formato.
- No se dispone de informacion sobre sesgos especificos del modelo base ni sobre el rendimiento en espanol mas alla de figurar como idioma soportado.
- La longitud de contexto y los limites de texto de entrada no estan documentados en la informacion proporcionada.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/paloik/Qwen3-TTS-12Hz-0.6B-CustomVoice-int8-ov
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice
- Repositorio oficial de Qwen3-TTS: https://github.com/QwenLM/Qwen3-TTS
