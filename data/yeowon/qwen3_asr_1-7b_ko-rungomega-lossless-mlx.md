# yeowon/qwen3_asr_1.7b_ko-RungOmega-Lossless-MLX

## Resumen

Este repositorio contiene un ajuste fino (finetune) del modelo Qwen/Qwen3-ASR-1.7B, especializado en reconocimiento automatico del habla (ASR) para coreano. Lo publica el usuario yeowon bajo el identificador `qwen3_asr_1.7b_ko-RungOmega-Lossless-MLX`, y se distribuye con licencia Apache 2.0 y acceso restringido (gated) en Hugging Face. El modelo base Qwen3-ASR-1.7B es un sistema ASR de la familia Qwen3 desarrollado por Alibaba Qwen, aunque la informacion disponible no detalla su arquitectura interna mas alla de la etiqueta `qwen3_asr`.

El interes de esta ficha es limitado pero concreto: se trata de un derivado de un modelo ASR de ~1.7B parametros nominales, con un checkpoint safetensors de 788.592.256 parametros reales, orientado exclusivamente al idioma coreano. El sufijo "Lossless-MLX" sugiere una conversion o empaquetado para MLX (el framework de Apple para Apple Silicon), aunque no se aporta documentacion que lo confirme. Es relevante para quienes buscan transcripcion de audio en coreano sobre hardware Apple o entornos ligeros, pero no hay datos publicados de evaluacion.

Debe advertirse desde el inicio que la informacion proporcionada es escasa: no hay model card detallada, no hay benchmarks, no hay descripcion de datos de entrenamiento y el acceso esta restringido. Todo lo que sigue se limita a lo verificable en los metadatos del repositorio, marcando explicitamente lo que no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `qwen3_asr`; no se detalla transformer, encoder-decoder, etc.) |
| Parametros totales | 788.592.256 (segun safetensors); el nombre del modelo indica 1.7B |
| Parametros activos | no aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; el sufijo MLX sugiere posible conversion, sin confirmar) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Qwen3-ASR-1.7B ni sobre las modificaciones introducidas en este finetune. La etiqueta `qwen3_asr` y la tarea `automatic-speech-recognition` confirman que se trata de un sistema de reconocimiento de voz, pero no se especifica si emplea un encoder de audio acoplado a un decoder de lenguaje, un esquema tipo Whisper, o alguna variante propia de Qwen. Tampoco se documenta el mecanismo de atencion ni innovaciones tecnicas concretas.

Respecto al entrenamiento, no hay datos sobre el numero de tokens de audio, la composicion del dataset, el uso de RLHF/DPO ni la procedencia de las grabaciones en coreano. El nombre del repositorio incluye "RungOmega-Lossless-MLX", terminos que no se explican en la informacion disponible; podrian referirse a una receta de conversion o a un pipeline de exportacion, pero no deben interpretarse como garantia de ninguna propiedad tecnica. No se puede confirmar ni el proceso de ajuste ni la fidelidad de la conversion a MLX.

## Capacidades

- Reconocimiento automatico del habla en coreano (transcripcion de audio a texto).
- Procesamiento de audio como entrada, segun la tarea declarada `automatic-speech-recognition`.
- Especializacion monoidioma: el unico idioma declarado es `ko`.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documenta modo de razonamiento, vision, audio generativo ni capacidades multimodales mas alla de la entrada de audio.
- No se documenta traduccion, diarizacion de hablantes ni marcas de tiempo.

## Casos de uso

- Transcripcion de reuniones en coreano: el modelo puede convertir grabaciones de audio en texto para actas y resumenes, siempre que se valide su calidad con muestras propias, dado que no hay benchmarks publicados.
- Subtitulado de contenido audiovisual coreano: util para generar subtitulos preliminares que luego se revisan manualmente, reduciendo el trabajo de transcripcion manual.
- Atencion al cliente en coreano: transcripcion de llamadas o mensajes de voz para su analisis posterior o para alimentar sistemas de gestion de tickets.
- Investigacion linguistica y de corpus: generacion de transcripciones de entrevistas o grabaciones de campo en coreano para analisis cualitativo.
- Accesibilidad: conversion de audio a texto para personas con discapacidad auditiva en entornos donde el contenido se produce en coreano.
- Prototipado en Apple Silicon: si la variante MLX es funcional, permite ejecutar la transcripcion localmente en equipos Mac sin depender de servicios en la nube, util para pruebas de concepto y entornos con requisitos de privacidad.
- Pipelines de datos: transcripcion masiva de archivos de audio en coreano para construir datasets de texto o para indexacion y busqueda sobre contenido hablado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision. Con 788.592.256 parametros en safetensors, una inferencia en fp16 requeriria aproximadamente 1,6 GB solo para pesos, mas memoria para el encoder de audio y activaciones; en cuantizacion de 8 bits, alrededor de 0,8 GB para pesos.
- GPU recomendadas: no disponibles. Al ser un modelo pequeno, cabria esperar ejecucion en GPU consumer, pero no hay datos oficiales que lo confirmen.
- Cabe en GPU consumer: probablemente si por tamano de pesos, pero no verificado ni documentado.
- Opciones de despliegue: el sufijo MLX sugiere soporte para Apple MLX; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yeowon/qwen3_asr_1.7b_ko-RungOmega-Lossless-MLX | 788.592.256 (safetensors) | no disponible | coreano | Apache 2.0 | gated en Hugging Face |
| Qwen/Qwen3-ASR-1.7B (modelo base) | ~1.7B (nominal) | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| Whisper large-v3 (referencia generica) | ~1.55B | 30 s de audio | multilingue | MIT | abierto |

La comparacion con Whisper large-v3 se incluye solo como referencia de categoria; no se dispone de datos de rendimiento de este modelo que permitan una comparacion cuantitativa. No se han identificado otros finetunes coreanos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo.
- Ausencia total de model card detallada, benchmarks y documentacion de entrenamiento; no es posible evaluar su calidad de forma objetiva.
- Especializado exclusivamente en coreano; no se declara soporte para otros idiomas.
- Riesgo de alucinacion y de errores de transcripcion no cuantificado; sin evaluacion, no debe usarse en produccion sin validacion previa.
- El sufijo "Lossless-MLX" no esta documentado; no debe asumirse que la conversion sea fiel ni que el modelo funcione correctamente en MLX sin pruebas.
- Posibles sesgos derivados de los datos de entrenamiento del modelo base y del finetune, no documentados.
- Aunque la licencia es Apache 2.0, el acceso gated y la dependencia del modelo base implican revisar las condiciones del repositorio original antes de un uso comercial.
- Sin informacion sobre latencia, throughput ni requisitos de memoria verificados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yeowon/qwen3_asr_1.7b_ko-RungOmega-Lossless-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
