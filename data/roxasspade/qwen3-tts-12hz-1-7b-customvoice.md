# RoxasSpade/Qwen3-TTS-12Hz-1.7B-CustomVoice

## Resumen

Qwen3-TTS-12Hz-1.7B-CustomVoice es un modelo de texto a voz (TTS) de la familia Qwen3-TTS, desarrollado por Alibaba Qwen y redistribuido en este repositorio por el usuario RoxasSpade. La variante CustomVoice ofrece control de estilo sobre 9 timbres predefinidos que cubren combinaciones de genero, edad, idioma y dialecto, y acepta instrucciones en lenguaje natural para ajustar tono, emocion y prosodia. El modelo tiene 1.916.676.352 parametros y un repositorio de 4,5 GB en formato safetensors.

La relevancia tecnica del modelo reside en su arquitectura end-to-end de LM discreto con multi-codebook, que evita el esquema clasico LM+DiT y sus cuellos de botella de informacion. Segun la model card, soporta generacion en streaming con una latencia de extremo a extremo de hasta 97 ms, lo que lo hace apto para interacciones en tiempo real. Cubre 10 idiomas principales, entre ellos el espanol, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM discreto multi-codebook con tokenizer Qwen3-TTS-Tokenizer-12Hz (arquitectura no-DiT) |
| Parametros totales | 1.916.676.352 (1,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Chino, ingles, japones, coreano, aleman, frances, ruso, portugues, espanol e italiano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de lenguaje discreto con multi-codebook que modela la senal de voz de extremo a extremo. La representacion acustica se realiza mediante el tokenizer propio Qwen3-TTS-Tokenizer-12Hz, que comprime la senal a 12 Hz y preserva informacion paralinguistica y caracteristicas del entorno acustico. La reconstruccion de audio se lleva a cabo mediante una arquitectura ligera no-DiT, lo que segun la model card reduce la latencia y evita los errores en cascada del esquema LM+DiT.

La generacion en streaming se apoya en una arquitectura hibrida de doble pista (Dual-Track) que permite al mismo modelo operar en modo streaming y no streaming, emitiendo el primer paquete de audio tras la entrada de un solo caracter. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Sintesis de voz de alta fidelidad en 10 idiomas, incluido el espanol.
- Control de estilo mediante instrucciones en lenguaje natural sobre timbre, emocion y prosodia.
- 9 timbres predefinidos que cubren combinaciones de genero, edad, idioma y dialecto.
- Generacion en streaming con latencia de extremo a extremo de hasta 97 ms.
- Comprension contextual del texto para ajustar tono, ritmo y expresion emocional de forma adaptativa.
- Robustez mejorada frente a texto de entrada ruidoso.
- Soporte de dialectos y perfiles de voz regionales.
- No se menciona soporte de tool calling ni de agentes multi-paso, al tratarse de un modelo TTS.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede generar respuestas habladas con control de emocion y tono en espanol, y su latencia de hasta 97 ms en streaming permite conversaciones en tiempo real con voz natural.
- Audiolibros y narracion: con 9 timbres predefinidos y control de prosodia por instrucciones, es adecuado para narrar textos largos asignando voces distintas a personajes o secciones.
- Asistentes de voz integrados en aplicaciones: la generacion en streaming y la arquitectura end-to-end permiten emitir audio desde el primer caracter, reduciendo la espera percibida en interfaces conversacionales.
- Localizacion de contenido multimedia: al cubrir 10 idiomas, puede doblar guiones o materiales formativos a espanol y otros idiomas manteniendo un timbre coherente.
- Sistemas de accesibilidad: conversion de texto a voz para lectores de pantalla o notificaciones habladas con control de ritmo y claridad adaptado a usuarios con dificultades visuales.
- Generacion de avisos y locuciones dinamicas: integracion en pipelines que sintetizan mensajes variables (alertas, confirmaciones, avisos de trafico) con instrucciones de estilo para ajustar el tono segun el contexto.
- Prototipado de experiencias interactivas: al soportar streaming y control por instrucciones, sirve para desarrollar demos de videojuegos, IVR o agentes conversacionales sin infraestructura de sintesis adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1,7B parametros en safetensors, la inferencia en precision completa rondaria los 7-8 GB, aunque no se confirma en la documentacion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por tamano del modelo es plausible en GPUs de consumo con VRAM suficiente, pero no hay confirmacion en la informacion proporcionada.
- Opciones de despliegue: el paquete qwen-tts y vLLM descargan los pesos automaticamente segun el nombre del modelo; tambien se documenta descarga manual via ModelScope y Hugging Face CLI.
- Latencia y throughput: latencia de extremo a extremo de hasta 97 ms en modo streaming segun la model card; throughput no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Dentro de la propia familia Qwen3-TTS existen variantes relacionadas:

| Modelo | Parametros | Idiomas | Streaming | Control por instrucciones | Licencia |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-CustomVoice | 1,7B | 10 | Si | Si | Apache 2.0 |
| Qwen3-TTS-12Hz-1.7B-VoiceDesign | 1,7B | 10 | Si | Si | Apache 2.0 |
| Qwen3-TTS-12Hz-1.7B-Base | 1,7B | 10 | Si | No | Apache 2.0 |
| Qwen3-TTS-12Hz-0.6B-CustomVoice | 0,6B | 10 | Si | No | Apache 2.0 |
| Qwen3-TTS-12Hz-0.6B-Base | 0,6B | 10 | Si | No | Apache 2.0 |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; los timbres predefinidos pueden no representar toda la diversidad linguistica o de acentos.
- Riesgo de alucinacion: no documentado para este modelo TTS; en sintesis de voz el riesgo se manifiesta como prosodia o pronunciacion incorrecta mas que como contenido inventado.
- Limitaciones de contexto o idioma: la longitud de contexto no esta especificada; el soporte se limita a los 10 idiomas listados, sin garantia para otros.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las condiciones del repositorio redistribuido por RoxasSpade.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, lo que sugiere que es una redistribucion no oficial; se recomienda verificar la integridad de los pesos frente al repositorio oficial de Qwen. La model card esta truncada en el texto disponible, por lo que pueden faltar instrucciones de uso.

## Enlaces

- Hugging Face: https://huggingface.co/RoxasSpade/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Paper referenciado en tags: arxiv:2601.15621
- Imagen de introduccion: https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-TTS-Repo/qwen3_tts_introduction.png
- Imagen de arquitectura: https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-TTS-Repo/overview.png
