# Neurobrix/parakeet-tdt-1.1b-nbx

## Resumen

`Neurobrix/parakeet-tdt-1.1b-nbx` es un modelo de reconocimiento automatico del habla (ASR) publicado por Neurobrix, derivado de `nvidia/parakeet-tdt-1.1b` mediante un proceso de conversion o ajuste propio de la libreria `neurobrix` (tag `nbx`) orientado a inferencia local con Triton. Resuelve la transcripcion de audio a texto con la arquitectura Parakeet TDT (Token-and-Duration Transducer) de NVIDIA, que predice simultaneamente el token emitido y su duracion, lo que permite decodificar varias unidades por paso y reducir la latencia frente a transductores clasicos.

El repositorio ocupa 4.3 GB, coherente con un modelo de aproximadamente 1.1 mil millones de parametros en precision de 32 bits con los pesos del modelo base. El acceso esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo. La licencia declarada es CC-BY-4.0 y la libreria de referencia es `neurobrix`, con soporte explicitamente orientado a Triton para ejecucion en GPU local.

Es relevante ahora porque propone una via alternativa de despliegue para los modelos Parakeet de NVIDIA, llevandolos a un stack propio (Neurobrix + Triton) pensado para inferencia local en lugar de depender del ecosistema NeMo. No obstante, la informacion publicada en la ficha de Hugging Face es muy escasa: no se documentan idiomas, datos de entrenamiento, benchmarks ni requisitos de hardware mas alla del tamano del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (Token-and-Duration Transducer), heredada de `nvidia/parakeet-tdt-1.1b` |
| Parametros totales | Aproximadamente 1.1 B (segun la nomenclatura del modelo base) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo ASR; la ventana la determina la duracion del audio, no documentada en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles en la ficha del repositorio |
| Licencia | CC-BY-4.0 |
| Formato de pesos | No disponible en la informacion; repositorio de 4.3 GB con libreria `neurobrix` |

Datos adicionales del repositorio:

| Campo | Valor |
|---|---|
| ID del modelo | Neurobrix/parakeet-tdt-1.1b-nbx |
| Autor | Neurobrix |
| Tarea (`pipeline`) | automatic-speech-recognition |
| Modelo base | nvidia/parakeet-tdt-1.1b |
| Libreria | neurobrix |
| Tamano del repositorio | 4.3 GB |
| Descargas | 717 |
| Likes | 0 |
| Fecha de creacion | 2026-11-13 |
| Ultima actualizacion | 2026-12-24 |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Etiquetas | neurobrix, nbx, triton, local-inference, stt, automatic-speech-recognition, region:us |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Parakeet TDT de NVIDIA: un transductor con predictor de duracion que, en cada paso de decodificacion, emite tanto un token como el numero de fotogramas de audio que consume dicho token. Esta combinacion reduce el numero de pasos necesarios para transcribir un audio largo, lo que se traduce en mayor velocidad de decodificacion en comparacion con un transductor convencional que avanza un fotograma por paso. Al tratarse de una conversion de `nvidia/parakeet-tdt-1.1b`, se asume que la red neuronal es la misma del modelo base y que el trabajo de Neurobrix se concentra en el empaquetado de pesos y en el kernel de ejecucion, no en un reentrenamiento documentado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del corpus, el uso de tecnicas de optimizacion (RLHF, DPO u otras) ni sobre innovaciones adicionales introducidas por Neurobrix. La unica pista sobre el stack de ejecucion es la etiqueta `triton` y el campo `local-inference`, que sugieren un backend de kernels Triton para GPU, pero no se documenta en la ficha del repositorio el detalle tecnico de dicha implementacion.

## Capacidades

- Reconocimiento automatico del habla (ASR) de audio a texto, tarea principal declarada en el `pipeline`.
- Decodificacion TDT (token y duracion), que permite emitir varios tokens por paso de inferencia.
- Inferencia local mediante la libreria `neurobrix`, segun las etiquetas del repositorio.
- Ejecucion acelerada con Triton en GPU, segun las etiquetas del repositorio.
- Soporte de tool calling: no disponible en la informacion.
- Capacidades de agente y razonamiento multi-paso: no disponibles (modelo especifico de ASR).
- Capacidades multilingues: no disponibles; la ficha no lista idiomas.
- Modo de razonamiento, vision o audio mas alla de la entrada de voz: no disponible.

## Casos de uso

- Transcripcion de reuniones y llamadas: el modelo convierte el audio en texto para generar actas o resumenes posteriores mediante otro modelo de lenguaje. Encaja en pipelines locales donde no se desea enviar audio a la nube.
- Subtitulado de video: integrado en un pipeline que extrae la pista de audio y la pasa al modelo para producir subtitulos cronometrados, aprovechando la decodificacion TDT para procesar audios largos con menos pasos.
- Notas clinicas o legales dictadas: transcripcion en entornos con requisitos de confidencialidad, ejecutando la inferencia en hardware propio con el stack Neurobrix sin salida de datos a servicios externos.
- Atencion al cliente: conversion de grabaciones de llamadas a texto para analisis de calidad, busqueda en el historial o alimentacion de un sistema de analitica.
- Accesibilidad: generacion de transcripciones en tiempo casi real para personas con discapacidad auditiva en eventos o clases grabadas.
- Procesamiento por lotes de archivos de audio: transcripcion masiva de podcasts, entrevistas o archivos de archivo historico mediante la libreria `neurobrix` en servidores con GPU.
- Prototipado de aplicaciones de voz: base para sistemas de dictado o comandos de voz que necesiten ejecutarse en local antes de integrar un modulo de comprension del lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la ficha. Como referencia orientativa basada en el tamano del repositorio (4.3 GB), los pesos en precision de 32 bits rondarian los 4.4 GB, de modo que se necesitaria al menos esa cantidad de memoria mas el margen para activaciones y buffers de decodificacion; no obstante, el dato exacto no esta publicado.
- GPU recomendadas: no disponibles; el repositorio menciona Triton, lo que implica soporte de GPU, pero no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada en la informacion; por tamano de pesos seria plausible en GPUs con 8 GB o mas, pero es una estimacion no verificada.
- Opciones de despliegue: libreria `neurobrix` (unica via documentada por el propio repositorio); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Neurobrix/parakeet-tdt-1.1b-nbx | Aproximadamente 1.1 B | No disponible | CC-BY-4.0 | Restringido (gated) | Conversion con libreria `neurobrix`, backend Triton, inferencia local |
| nvidia/parakeet-tdt-1.1b | Aproximadamente 1.1 B | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Modelo base declarado del que deriva el primero |
| Otras alternativas ASR de tamano comparable | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados en la informacion proporcionada |

La comparativa se limita al modelo base declarado por el propio repositorio; no hay datos de benchmarks ni de terceros modelos ASR en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Acceso restringido: el modelo esta en modo gated, por lo que es obligatorio aceptar las condiciones en Hugging Face antes de descargarlo; un uso automatizado en CI requiere gestionar el token y la aceptacion previa.
- Idiomas no documentados: la ficha no indica que lenguas soporta el modelo, lo que impide garantizar su cobertura multilingue.
- Sin benchmarks publicados: no hay evidencia en la ficha de calidad de transcripcion (WER), latencia o throughput; cualquier evaluacion debe hacerse por cuenta propia.
- Dependencia de la libreria `neurobrix`: el formato de pesos parece ligado a esta libreria, por lo que la portabilidad a otros stacks (NeMo, vLLM, etc.) no esta garantizada.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero conviene verificar si el modelo base de NVIDIA impone condiciones adicionales por la relacion de derivacion.
- Riesgo de alucinacion: no se documenta el comportamiento del modelo ante audio ruidoso, silencios o musica, areas donde los modelos ASR suelen producir texto inventado.
- Sin informacion sobre sesgos: no se especifica la composicion de los datos de entrenamiento ni los sesgos conocidos respecto a acentos, genero o variantes dialectales.
- Estado del repositorio: 0 likes y 717 descargas en la fecha de actualizacion (24 de diciembre de 2026), lo que indica una adopcion reducida y poca validacion comunitaria.

## Enlaces

- [Hugging Face: Neurobrix/parakeet-tdt-1.1b-nbx](https://huggingface.co/Neurobrix/parakeet-tdt-1.1b-nbx)
- [Hugging Face: nvidia/parakeet-tdt-1.1b (modelo base)](https://huggingface.co/nvidia/parakeet-tdt-1.1b)
