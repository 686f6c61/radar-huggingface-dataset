# Saystroke/moonshine-base-ko-gguf

## Resumen

Moonshine Base Korean es un modelo de reconocimiento automático del habla (ASR) especializado en coreano, derivado de la familia Moonshine de Moonshine AI y distribuido en formato GGUF para su uso en motores de inferencia local como transcribe.cpp. El modelo base es UsefulSensors/moonshine-base-ko, de unos 62 millones de parámetros, y esta ficha corresponde a la conversión a GGUF Q8_0 publicada por Saystroke (77,5 MB en disco) para la aplicación Saystroke.

El modelo resuelve la transcripción de voz en coreano tras grabar audio en local, sin depender de servicios en la nube. Su relevancia radica en que permite inferencia en CPU y GPU de consumo con un peso inferior a 100 MB, lo que facilita integrar transcripción coreana en aplicaciones de escritorio y dispositivos con recursos limitados.

La publicación es una redistribución sin cambios de la conversión de Handy del modelo original, por lo que la calidad de reconocimiento documentada proviene de mediciones aguas arriba (CER del 8,12 % en FLEURS ko), no reproducidas de forma independiente por Saystroke.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de speech-to-text de Moonshine AI; no se detalla la arquitectura en la informacion proporcionada) |
| Parametros totales | 61.513.920 (62M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica variante publicada en este repo) |
| Idiomas soportados | coreano (ko) |
| Licencia | moonshine-community-license (uso no comercial por defecto) |
| Formato de pesos | GGUF (transcribe.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna, los datos de entrenamiento ni el proceso de ajuste del modelo en la informacion proporcionada. Los metadatos indican que es un modelo de automatic-speech-recognition de Moonshine AI, derivado de UsefulSensors/moonshine-base-ko, con 61.513.920 parametros y orientado exclusivamente al coreano.

Esta ficha corresponde a una cuantizacion Q8_0 en GGUF generada por Handy y redistribuida sin modificaciones por Saystroke para su ejecucion en transcribe.cpp. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, RLHF o DPO) en la informacion disponible.

## Capacidades

- Reconocimiento automatico del habla en coreano (transcripcion de audio a texto).
- Transcripcion tras la grabacion en local mediante la aplicacion Saystroke o motores compatibles con GGUF.
- Ejecucion offline: la inferencia se realiza en el equipo del usuario.
- Idioma unico: coreano (codigo ko).
- No se documentan capacidades de traduccion, diarizacion, marcas de tiempo, tool calling, agentes ni modo de razonamiento en la informacion proporcionada.

## Casos de uso

- Transcripcion de notas de voz en aplicaciones de escritorio: el modelo convierte grabaciones cortas en coreano a texto en local con un peso de 77,5 MB, adecuado para equipos sin GPU dedicada.
- Subtitulado de grabaciones internas en coreano: integrado en un pipeline local que procesa ficheros de audio y genera transcripciones sin enviar datos a terceros.
- Dictado en herramientas de productividad: asistente de escritura por voz en coreano con inferencia en CPU y baja huella de memoria.
- Accesibilidad para usuarios con dificultades motoras: entrada de texto por voz en coreano dentro de aplicaciones de escritorio.
- Procesamiento de entrevistas o reuniones grabadas en coreano: transcripcion por lotes en local para preservar la confidencialidad de los datos.
- Aplicaciones educativas de practica oral: conversion de respuestas habladas en coreano a texto para correccion o almacenamiento.
- Prototipado de asistentes de voz: base ligera para validar flujos de ASR coreano antes de pasar a modelos mayores.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen de mediciones aguas arriba citadas en la model card (no reproducidas por Saystroke):

| Evaluacion | Metrica | Valor |
|---|---|---:|
| FLEURS · ko | Character error rate (CER) | 8,12 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero Q8_0 ocupa 77,5 MB en disco; hay que sumar memoria para el motor transcribe.cpp y los buffers de audio.
- GPU recomendadas: no se especifican; por tamano, el modelo es viable en CPU y en cualquier GPU de consumo.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con unos cientos de MB libres (no se aportan medidas oficiales).
- Opciones de despliegue: transcribe.cpp (motor indicado en la model card), aplicacion Saystroke; no se documentan soportes para vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moonshine Base Korean (este, GGUF Q8_0) | 62M | no disponible | CER 8,12 % en FLEURS ko (aguas arriba) | moonshine-community-license | Hugging Face, 77,5 MB |
| UsefulSensors/moonshine-base-ko | 62M | no disponible | no disponible en esta ficha | moonshine-community-license | Hugging Face (modelo base) |
| handy-computer/moonshine-base-ko-gguf | 62M | no disponible | CER 8,12 % en FLEURS ko | moonshine-community-license | Hugging Face (conversion origen) |

Otras alternativas de ASR en coreano no se han documentado en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia: moonshine-community-license; distribuido para uso no comercial por defecto. Antes de un uso comercial hay que revisar los requisitos de registro y elegibilidad de la licencia de Moonshine AI.
- La licencia del modelo es independiente de la licencia MIT de la aplicacion Saystroke.
- Idioma unico (coreano): no se garantiza un comportamiento correcto con audio en otros idiomas.
- Riesgo de errores de transcripcion inherente a un modelo de 62M; el CER de referencia es del 8,12 % en FLEURS ko, medido aguas arriba y no verificado por el redistribuidor.
- No se documentan sesgos concretos, pero el rendimiento puede degradarse con acentos, ruido o dominio fuera del conjunto de evaluacion.
- Sin datos sobre longitud maxima de audio ni de contexto; conviene validar con audios representativos antes de produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion.
- La cuantizacion Q8_0 es la unica variante publicada en este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Saystroke/moonshine-base-ko-gguf
- Descarga del GGUF: https://huggingface.co/Saystroke/moonshine-base-ko-gguf/resolve/main/moonshine-base-ko-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/moonshine-base-ko-gguf/blob/main/LICENSE
- Creditos: https://huggingface.co/Saystroke/moonshine-base-ko-gguf/blob/main/NOTICE
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-base-ko
- Conversion origen (Handy): https://huggingface.co/handy-computer/moonshine-base-ko-gguf/blob/f18fb612b8ec33fc50a7afdb69a1fed9cb3ef46d/README.md
- Perfil del autor: https://huggingface.co/Saystroke
- Catalogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
