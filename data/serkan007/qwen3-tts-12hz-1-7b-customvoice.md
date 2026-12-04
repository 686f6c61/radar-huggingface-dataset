# Serkan007/Qwen3-TTS-12Hz-1.7B-CustomVoice

## Resumen

Qwen3-TTS-12Hz-1.7B-CustomVoice es un modelo de sintesis de voz (text-to-speech) de la familia Qwen3-TTS, desarrollado por el equipo Qwen de Alibaba. Esta variante concreta, subida al Hub por el usuario Serkan007, ofrece control de estilo sobre timbres objetivo mediante instrucciones en lenguaje natural y soporta nueve timbres predefinidos que cubren combinaciones de genero, edad, idioma y dialecto. El modelo resuelve el problema de generar voz natural y controlable sin necesidad de entrenar un clon especifico, permitiendo ajustar tono, ritmo y emocion a partir de la semantica del texto y de instrucciones del usuario.

Tecnicamente se apoya en una arquitectura de lenguaje discreto multi-codebook (LM end-to-end) junto con el tokenizador propio Qwen3-TTS-Tokenizer-12Hz, que comprime la senal acustica a 12 Hz preservando informacion paralinguistica y del entorno. Frente a esquemas clasicos LM+DiT, evita cuellos de botella de informacion y errores en cascada. Incorpora una arquitectura Dual-Track de generacion en streaming que permite emitir el primer paquete de audio tras un solo caracter de entrada, con latencia extremo a extremo de hasta 97 ms.

El modelo pesa 1.916.676.352 parametros (aproximadamente 1.7B) y se distribuye bajo licencia Apache 2.0, lo que lo hace atractivo para integracion comercial en asistentes de voz, doblaje y sistemas interactivos en tiempo real. Cubre diez idiomas principales, incluido el espanol, y esta pensado tanto para generacion por lotes como para sintesis en streaming de baja latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM discreto multi-codebook end-to-end (Qwen3-TTS) con tokenizador Qwen3-TTS-Tokenizer-12Hz y generacion Dual-Track en streaming |
| Parametros totales | 1.916.676.352 (aprox. 1.7B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Chino, ingles, japones, coreano, aleman, frances, ruso, portugues, espanol e italiano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 4.5 GB |
| Pipeline | text-to-speech |
| Tasa de tokenizacion acustica | 12 Hz |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de lenguaje discreto multi-codebook que modela la voz de extremo a extremo, prescindiendo del esquema tradicional de LM mas decodificador DiT. La senal de audio se representa mediante el tokenizador Qwen3-TTS-Tokenizer-12Hz, que realiza compresion acustica eficiente y modelado semantico de alta dimension a una tasa de 12 Hz, conservando informacion paralinguistica (emocion, prosodia) y caracteristicas del entorno acustico. La reconstruccion de la voz se hace con una arquitectura ligera no-DiT, lo que reduce coste computacional.

La generacion se apoya en una arquitectura hibrida Dual-Track que permite, con un unico modelo, producir audio tanto en modo streaming como no streaming. En modo streaming puede emitir el primer paquete de audio tras procesar un solo caracter, con latencia extremo a extremo declarada de 97 ms. El modelo integra comprension semantica del texto para adaptar tono, ritmo y emocion de forma automatica. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Sintesis de voz (text-to-speech) en diez idiomas: chino, ingles, japones, coreano, aleman, frances, ruso, portugues, espanol e italiano.
- Control de estilo mediante instrucciones en lenguaje natural sobre timbre, emocion y prosodia.
- Nueve timbres predefinidos que cubren combinaciones de genero, edad, idioma y dialecto.
- Generacion en streaming de baja latencia (primer paquete tras un caracter, 97 ms extremo a extremo) y generacion no streaming con el mismo modelo.
- Adaptacion automatica de tono, velocidad de habla y expresion emocional segun la semantica del texto.
- Robustez mejorada frente a texto de entrada ruidoso.
- Preservacion de informacion paralinguistica y del entorno acustico en la reconstruccion.
- Capacidad de clonacion rapida de voz en 3 segundos: no en esta variante CustomVoice, sino en las variantes Base de la familia (segun la model card).
- No se menciona soporte de tool calling ni de razonamiento multi-paso; el modelo es especifico de TTS.

## Casos de uso

- Asistentes de voz en tiempo real: gracias a la generacion en streaming con latencia de 97 ms, el modelo puede alimentar agentes conversacionales que necesitan responder con audio casi inmediato tras la entrada del usuario.
- Audiolibros y narracion automatizada: el control de prosodia y emocion por instrucciones permite ajustar el tono narrativo segun el genero del texto, manteniendo coherencia de timbre en tiradas largas.
- Doblaje y localizacion de contenido: al cubrir diez idiomas, incluido el espanol, se puede generar voz para versiones localizadas de videos o cursos sin grabaciones adicionales.
- Atencion al cliente automatizada: los nueve timbres predefinidos permiten asignar voces consistentes a distintos flujos o marcas, y la robustez ante texto ruidoso ayuda en entradas provenientes de OCR o transcripciones imperfectas.
- Sistemas de accesibilidad: conversion de texto a voz de calidad para lectores de pantalla o interfaces para personas con discapacidad visual, con control de velocidad y emocion.
- Publicidad y contenido dinamico: generacion de locuciones personalizadas por campana o segmento de audiencia, con control de estilo mediante instrucciones y sin reentrenamiento.
- Integracion en pipelines de produccion de video o podcasts: generacion por lotes en modo no streaming para narraciones pregrabadas, y streaming para previsualizacion interactiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 1.916.676.352 parametros y pesos en safetensors de aproximadamente 4.5 GB en el repositorio, la inferencia en precision completa requeriria del orden de 4-8 GB de VRAM; en cuantizaciones de 8 o 4 bits podria reducirse por debajo de 4 GB, aunque no se confirman cuantizaciones publicadas.
- GPU recomendadas: no disponible en la informacion. Por tamano, cabria esperar funcionamiento en GPUs de consumo tipo RTX 3060/4060/4090, pero no se confirma.
- Cabe en GPU de consumo: probable por el tamano del modelo, aunque no confirmado por el autor.
- Opciones de despliegue: el paquete `qwen-tts` y vLLM se mencionan en la model card como entornos que descargan los pesos automaticamente. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia extremo a extremo declarada de 97 ms en modo streaming; no se aportan cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Streaming | Control por instrucciones | Licencia |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-CustomVoice (esta ficha) | 1.7B | 10 | Si | Si | Apache 2.0 |
| Qwen3-TTS-12Hz-1.7B-VoiceDesign | 1.7B | 10 | Si | Si (diseno de voz por descripcion) | Apache 2.0 |
| Qwen3-TTS-12Hz-1.7B-Base | 1.7B | 10 | Si | No (clonacion en 3 s y fine-tuning) | Apache 2.0 |
| Qwen3-TTS-12Hz-0.6B-CustomVoice | 0.6B | 10 | Si | No indicado | Apache 2.0 |

La comparativa se limita a variantes de la propia familia Qwen3-TTS descritas en la model card; no se dispone de datos de benchmarks ni de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks que permitan validar la calidad objetiva frente a alternativas.
- Riesgo de alucinacion o artefactos acusticos no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados; al ser un modelo multilingue con timbres predefinidos, podria reflejar sesgos de los datos de entrenamiento en cuanto a genero, edad o dialecto.
- Limitaciones de contexto: la longitud de contexto no esta disponible, lo que dificulta planificar entradas de texto muy largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del tokenizador y de los pesos originales de Qwen.
- El repositorio es una copia subida por un tercero (Serkan007) con 30 descargas; para produccion se recomienda usar los pesos oficiales de Qwen.
- La clonacion de voz en 3 segundos corresponde a las variantes Base, no a esta CustomVoice; no debe asumirse en esta variante.
- No se confirma soporte en llama.cpp, Ollama o TGI; el despliegue recomendado es `qwen-tts` o vLLM.

## Enlaces

- Hugging Face (esta copia): https://huggingface.co/Serkan007/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Paper referenciado en los tags: arxiv:2601.15621
- Repositorio oficial de pesos (referenciado en la model card): https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Tokenizador oficial: https://huggingface.co/Qwen/Qwen3-TTS-Tokenizer-12Hz
- Variante VoiceDesign: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign
- Variante Base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Variante 0.6B CustomVoice: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice
- Variante 0.6B Base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- ModelScope (espejo para China): https://modelscope.cn/models/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
