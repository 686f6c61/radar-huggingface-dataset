# sailu4/lmaana-2.1

## Resumen

Lmaana 2.1 es un modelo de reconocimiento automatico del habla (ASR) desarrollado por el usuario sailu4 y publicado en Hugging Face bajo acceso restringido. Se distribuye como un sistema basado en CTC sobre la libreria fairseq2 y esta especializado en dariya (arabe marroqui, codigo `ary`) y arabe estandar (`ar`), incluyendo soporte para cambios de codigo (code-switching) entre ambas variedades. Forma parte de la familia "omnilingual-asr" segun sus etiquetas, lo que sugiere un diseno orientado a cobertura multilingue amplia con especializacion en el dominio magrebi.

El modelo resuelve un problema concreto y poco cubierto por los sistemas ASR genericos: la transcripcion de dariya, una variedad oral con escasa representacion en corpus escritos, fuerte variacion dialectal y frecuente mezcla con frances y arabe estandar en el habla real. La etiqueta `code-switching` indica que el modelo esta preparado para utterances donde el hablante alterna idiomas dentro de la misma frase, un escenario habitual en Marruecos.

La informacion publica disponible es limitada: no se detallan el numero de parametros, la longitud de contexto de audio, la composicion del dataset de entrenamiento ni resultados de benchmarks. El repositorio ocupa 3,9 GB, lo que es coherente con un checkpoint de tamano medio, pero no permite inferir la arquitectura exacta ni el conteo de parametros con precision. El acceso esta restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (basada en CTC, framework fairseq2) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | dariya (`ary`), arabe (`ar`) |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | no disponible (repositorio de 3,9 GB en fairseq2) |

## Arquitectura y entrenamiento

El modelo se presenta como un sistema ASR con funcion de perdida CTC, implementado sobre fairseq2, la libreria de secuencias de Meta. La decodificacion CTC implica una salida a nivel de frame alineada de forma no supervisada con la transcripcion, lo que simplifica el pipeline de inferencia y permite decodificacion greedy o con modelo de lenguaje externo. No se especifica si el encoder es un transformer convolucional, un conformer o una variante hibrida, ni el numero de capas o dimensiones ocultas.

No hay informacion publicada sobre el volumen de datos de entrenamiento, la composicion del corpus, el uso de aumentacion de datos, ni sobre tecnicas de ajuste como fine-tuning supervisado, especulacion o modelos de lenguaje para rescoring. Tampoco se documenta si hubo entrenamiento multilingue conjunto con otras variedades arabes o si el modelo parte de un checkpoint preentrenado de mayor cobertura. La etiqueta `omnilingual-asr` sugiere una base multilingue, pero el detalle no esta disponible.

## Capacidades

- Reconocimiento automatico del habla en dariya (arabe marroqui) y arabe estandar.
- Manejo de code-switching entre dariya y arabe, y presumiblemente con prestamos del frances, segun la etiqueta del repositorio.
- Salida CTC, adecuada para transcripcion en tiempo real o por lotes con decodificacion greedy.
- Integracion con el ecosistema fairseq2 para entrenamiento, evaluacion e inferencia.
- No se documentan capacidades de traduccion, diarizacion, puntuacion automatica ni marcas de tiempo a nivel de palabra.
- No se documenta soporte de tool calling ni de agentes; es un modelo puramente ASR.

## Casos de uso

- Transcripcion de reuniones y entrevistas en Marruecos: el modelo puede convertir audio coloquial en texto escrito, cubriendo la mezcla habitual de dariya y arabe estandar en contextos profesionales.
- Subtitulado de contenido audiovisual marroqui: series, videos de YouTube y podcasts en dariya se pueden transcribir para generar subtitulos, un nicho mal cubierto por ASR genericos entrenados en arabe estandar.
- Atencion al cliente por voz: integrado en un pipeline de ASR mas NLU, permite transcribir llamadas de usuarios que hablan dariya y derivar la intencion a un sistema de gestion de tickets.
- Investigacion linguistica y sociolinguistica: genera transcripciones a escala de corpus orales para estudiar variacion dialectal, prestamos lexicos y patrones de code-switching.
- Accesibilidad: conversion de audio a texto para personas con discapacidad auditiva en comunidades marroquies, donde los sistemas estandar fallan con el habla coloquial.
- Documentacion de historial clinico o legal: transcripcion de declaraciones orales en dariya para su posterior revision por un humano, reduciendo el tiempo de mecanografiado.
- Entrenamiento de datos para otros modelos: las transcripciones generadas pueden servir para construir corpus etiquetados de dariya, un recurso escaso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio pesa 3,9 GB, lo que sugiere que la inferencia en precision completa podria caber en GPUs de 8-16 GB, pero es una estimacion basada solo en el tamano del checkpoint.
- GPU recomendadas: no disponibles. Por el tamano del repositorio, una RTX 3090 o RTX 4090 (24 GB) seria suficiente en la mayoria de escenarios, y posiblemente una RTX 3060 de 12 GB.
- Cabe en GPU de consumo: probablemente si, dado el tamano del checkpoint, aunque no hay confirmacion oficial.
- Opciones de despliegue: fairseq2 es el framework nativo; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos de lenguaje y no a ASR CTC.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idiomas | Arquitectura | Contexto | Licencia | Acceso |
|---|---|---|---|---|---|
| Lmaana 2.1 | dariya, arabe | CTC sobre fairseq2 | no disponible | other (gated) | restringido |
| Whisper large-v3 | multilingue (99 idiomas) | encoder-decoder transformer | 30 s de audio | MIT | abierto |
| MMS (Meta) | mas de 1000 idiomas | CTC (wav2vec 2.0) | no disponible | CC-BY-NC | abierto |
| SeamlessM4T | multilingue | encoder-decoder | no disponible | CC-BY-NC | abierto |

La comparativa es orientativa: no hay datos publicos de rendimiento de Lmaana 2.1 que permitan una comparacion cuantitativa con Whisper o MMS. La ventaja diferencial de Lmaana 2.1 es su especializacion en dariya y code-switching, frente a la cobertura amplia pero generica de los modelos multilingues.

## Limitaciones y advertencias

- Acceso restringido: es necesario aceptar condiciones en Hugging Face; la licencia "other" puede imponer restricciones de uso comercial no detalladas en la informacion disponible.
- Ausencia de documentacion tecnica: no se publican parametros, datos de entrenamiento ni evaluacion, lo que dificulta la reproducibilidad y la evaluacion de riesgos.
- Sesgos desconocidos: al no documentarse la composicion del corpus, no se puede evaluar el sesgo dialectal, de genero o de registro.
- Riesgo de alucinacion: inherente a los sistemas ASR, especialmente en audio ruidoso o con acentos no representados; un modelo CTC puede producir transcripciones plausibles pero incorrectas.
- Cobertura limitada a dariya y arabe: no se debe esperar un rendimiento adecuado en otras variedades arabes (egipcio, levantino, golfo) sin evaluacion previa.
- Sin soporte documentado de puntuacion, mayusculas ni marcas de tiempo, lo que limita su uso directo en subtitulado profesional.
- El framework fairseq2 tiene menor adopcion que otros ecosistemas, lo que puede complicar el despliegue en produccion frente a alternativas como Whisper.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sailu4/lmaana-2.1
- Repositorio fairseq2: https://github.com/facebookresearch/fairseq2
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
