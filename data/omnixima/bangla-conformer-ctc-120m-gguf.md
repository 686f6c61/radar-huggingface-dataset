# omnixima/bangla-conformer-ctc-120m-gguf

## Resumen

`omnixima/bangla-conformer-ctc-120m-gguf` es una conversion a formato GGUF del modelo `kazalbrur/bangla-asr-conformer-120m-dialects`, un sistema de reconocimiento automatico del habla (ASR) en bengali de 120 millones de parametros basado en arquitectura Conformer con decodificacion CTC. Lo publica el usuario omnixima y esta pensado para ejecutarse con transcribe.cpp, un runtime de inferencia de audio en C++ del mismo autor.

El modelo resuelve la transcripcion de voz en bengali, incluyendo variantes dialectales regionales, en entornos locales y sin conexion. Su relevancia practica radica en que permite dictado offline en bengali en hardware modesto gracias a su tamano reducido y a la cuantizacion Q8_0, integrandose en la aplicacion de dictado Kothon, que lo ofrece como modelo experimental.

La model card advierte de que el modelo rinde bien en habla leida pero, en dictado cotidiano, funciona mejor con audio muy claro, y recomienda el modelo `omnixima/bangla-fastconformer-ctc-116m-gguf` como opcion rapida por defecto. El modelo no genera puntuacion; Kothon la anade mediante un modelo auxiliar de puntuacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (NeMo) con decodificacion CTC y pre-encoder con stride 4x |
| Parametros totales | 120M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, ventana de entrada no especificada) |
| Tipos de cuantizacion | Q8_0 (unico fichero publicado) |
| Idiomas soportados | bengali (bn), incluyendo dialectos regionales |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Conformer de NeMo, un diseno hibrido que combina bloques de atencion (transformer) con convoluciones, adecuado para modelar dependencias locales y globales en secuencias de audio. La decodificacion es CTC (Connectionist Temporal Classification), lo que permite transcribir audio sin necesidad de un modelo de lenguaje externo acoplado y simplifica la inferencia. El pre-encoder emplea un stride de 4x, caracteristica que requiere el soporte especifico del fork de omnixima en transcribe.cpp.

La conversion se realizo con la ruta Parakeet CTC de transcribe.cpp y posteriormente se cuantizo a Q8_0. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Todos los creditos del entrenamiento original corresponden a kazalbrur. La model card indica que el modelo base cubre dialectos regionales del bengali, pero no detalla la metodologia de entrenamiento.

## Capacidades

- Reconocimiento automatico del habla en bengali (transcripcion de audio a texto).
- Cobertura de variantes dialectales regionales del bengali, segun el modelo base.
- Inferencia local y offline mediante transcribe.cpp.
- Ejecucion en hardware modesto gracias a los 120M de parametros y la cuantizacion Q8_0.
- No incluye puntuacion en la salida; requiere un modelo auxiliar (en Kothon se usa `omnixima/bangla-punctuation-muril6`).
- No dispone de soporte de tool calling, agentes ni razonamiento multi-paso (es un modelo ASR).
- No es multimodal: solo procesa audio como entrada y texto como salida.

## Casos de uso

- Dictado offline en bengali: integrado en la aplicacion Kothon, permite transcribir voz a texto en el dispositivo sin enviar audio a la nube, algo relevante por privacidad y por disponibilidad en zonas con conectividad limitada.
- Transcripcion de notas de voz: conversion de grabaciones de voz en bengali a texto para archivo o busqueda, aprovechando que el modelo funciona con audio claro y habla leida.
- Subtitulado de contenido en bengali: generacion de transcripciones para videos o podcasts en bengali, con posterior postprocesado para anadir puntuacion mediante el modelo auxiliar.
- Accesibilidad para personas con discapacidad motriz: entrada de texto por voz en bengali en aplicaciones de escritorio o movil que requieran dictado local.
- Procesamiento de audio en entornos con recursos limitados: al ser un modelo de 120M en GGUF Q8_0, puede desplegarse en dispositivos sin GPU dedicada o con GPU de gama baja, a diferencia de modelos ASR de miles de millones de parametros.
- Pipelines de investigacion en ASR bengali: uso como linea base ligera para experimentos de reconocimiento de habla en bengali y dialectos, o para comparar con el modelo recomendado `bangla-fastconformer-ctc-116m-gguf`.
- Transcripcion de habla leida en entornos educativos: la model card indica buen rendimiento en habla leida, por lo que encaja en grabaciones de lectura, clases o locuciones preparadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 120M de parametros en Q8_0 el peso ronda los 120 MB, por lo que el consumo de memoria es muy bajo y cabe en CPU.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer moderna es mas que suficiente, y el modelo esta disenado para ejecutarse tambien en CPU mediante transcribe.cpp.
- Cabe en GPU consumer: si, con amplio margen, dado el tamano reducido del fichero Q8_0.
- Opciones de despliegue: transcribe.cpp (runtime objetivo) y, en principio, cualquier runtime compatible con GGUF para modelos de audio; la model card solo menciona transcribe.cpp y la aplicacion Kothon.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| omnixima/bangla-conformer-ctc-120m-gguf | 120M | no disponible | no disponible (bueno en habla leida segun la card) | Apache-2.0 | GGUF en Hugging Face |
| omnixima/bangla-fastconformer-ctc-116m-gguf | 116M | no disponible | no disponible (recomendado como modelo rapido por defecto en Kothon) | no disponible | GGUF en Hugging Face |
| kazalbrur/bangla-asr-conformer-120m-dialects | 120M | no disponible | no disponible | Apache-2.0 | modelo base original en Hugging Face |

## Limitaciones y advertencias

- La model card advierte de que en dictado cotidiano el modelo funciona mejor con audio muy claro; el rendimiento puede degradarse con ruido o habla espontanea.
- No genera puntuacion; cualquier uso en produccion que requiera texto puntuado necesita un modelo auxiliar (por ejemplo, `omnixima/bangla-punctuation-muril6`).
- Solo soporta bengali (bn); no es multilingue.
- Es un modelo experimental dentro de Kothon, no el modelo recomendado por defecto.
- Riesgo de alucinacion en ASR: no se han publicado datos especificos sobre tasas de error o alucinaciones en la informacion disponible.
- Sesgos conocidos: no disponible; al estar entrenado con datos dialectales del bengali, puede presentar sesgos hacia las variantes representadas en el dataset original.
- Licencia Apache-2.0: permite uso comercial con atribucion; los creditos del entrenamiento corresponden a kazalbrur.
- Requiere un fork especifico de transcribe.cpp con soporte para el pre-encoder con stride 4x; no funciona en versiones sin ese soporte.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omnixima/bangla-conformer-ctc-120m-gguf
- Modelo base: https://huggingface.co/kazalbrur/bangla-asr-conformer-120m-dialects
- Runtime transcribe.cpp: https://github.com/omnixima/transcribe.cpp
- Aplicacion Kothon: https://github.com/Omnixima/kothon
- Modelo rapido recomendado: https://huggingface.co/omnixima/bangla-fastconformer-ctc-116m-gguf
- Modelo de puntuacion: https://huggingface.co/omnixima/bangla-punctuation-muril6
