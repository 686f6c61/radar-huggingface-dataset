# zenlm/zen-asr-0.6b

## Resumen

Zen ASR 0.6B es un modelo de reconocimiento automatico del habla (ASR) de pesos abiertos y tamano compacto, desarrollado conjuntamente por Hanzo AI, Inc. y Zoo Labs Foundation dentro de la suite de especialistas Zen LM. Su objetivo es la transcripcion multilingue de baja latencia y el despliegue en agentes de voz en el borde (edge), un nicho donde los modelos de ASR habituales resultan demasiado pesados.

El repositorio se publica como `zenlm/zen-asr-0.6b` (slug preservado por compatibilidad de enlaces) y declara 938.008.576 parametros segun los metadatos del Hub, con un tamano de repositorio de 1,9 GB en formato safetensors. La arquitectura se etiqueta como `qwen3_asr` en el Hub y el pipeline es `automatic-speech-recognition`, con soporte declarado de ingles y chino.

Su relevancia actual radica en la combinacion de licencia Apache-2.0, un peso inferior a 1.000 millones de parametros y una orientacion explicita a latencia baja, lo que facilita la integracion en pipelines de transcripcion en tiempo real y en asistentes de voz desplegados en GPU de consumo o en dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_asr` (family declarada en el Hub); detalles internos no disponibles |
| Parametros totales | 938.008.576 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card identifica el modelo como un especialista de ASR de 0,6B encuadrado en la familia `qwen3_asr`, con integracion nativa en la libreria `transformers` y pipeline `automatic-speech-recognition`. No se publican en la informacion disponible detalles sobre el numero de capas, la dimension del encoder de audio, el tipo de atencion ni la longitud de contexto, por lo que no es posible describir la arquitectura interna mas alla de la etiqueta de familia.

Tampoco se documentan el volumen de datos de entrenamiento, la composicion del corpus, el uso de tecnicas de alineacion o preferencia (RLHF, DPO) ni innovaciones tecnicas especificas. La unica orientacion tecnica explicita es la inclusion de las etiquetas `edge` y `low-latency`, que situan el modelo como una variante optimizada para inferencia rapida en entornos con restricciones de computo.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en ingles y chino.
- Orientacion a baja latencia, segun los tags `low-latency` y `edge` del repositorio.
- Integracion con la libreria `transformers` mediante el pipeline `automatic-speech-recognition`.
- Compatibilidad con endpoints, segun el tag `endpoints_compatible`.
- El repositorio pertenece a una coleccion de ASR y alineacion (Zen ASR collection) que incluye tambien `zenlm/zen-asr` y `zenlm/zen-aligner`, orientados a transcripcion y alineacion.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes o razonamiento multi-paso: no disponible.
- Modo de vision o audio adicional distinto de la transcripcion: no disponible.

## Casos de uso

- Transcripcion en tiempo real para subtitulado: el modelo puede alimentar un pipeline de streaming que convierte audio de video en subtitulos con latencia reducida, aprovechando su tamano inferior a 1.000 millones de parametros y la orientacion explicita a `low-latency`.
- Agentes de voz en el borde: su encuadre como modelo `edge` lo hace adecuado para asistentes de voz embebidos en dispositivos o entornos con GPU limitada, donde un ASR de varios miles de millones de parametros no cabria en memoria.
- Atencion al cliente con voz: transcripcion de llamadas o interacciones de soporte en ingles y chino para alimentar un sistema posterior de analisis o enrutado; el modelo cubre la fase de ASR del pipeline.
- Generacion de actas y notas de reuniones: conversion de grabaciones a texto en dos idiomas para su posterior resumen o indexacion en un sistema de busqueda.
- Pipelines de datos para entrenamiento: transcripcion masiva de audio a texto como paso previo a la construccion de datasets o a la anotacion de corpus.
- Integracion via endpoints: el tag `endpoints_compatible` permite desplegar el modelo detras de una API HTTP gestionada, simplificando su uso desde aplicaciones web sin infraestructura propia.
- Alineacion y transcripcion combinadas: junto con el resto de la coleccion Zen ASR (incluido Zen Aligner), puede emplearse en flujos que requieren tanto la transcripcion como el alineado temporal del texto con el audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 938 millones de parametros en safetensors, los pesos en precision de 16 bits ocupan aproximadamente 1,9 GB, coherente con el tamano del repositorio de 1,9 GB. No se documentan cifras de cuantizacion ni requisitos oficiales.
- GPU recomendadas: no disponible; la orientacion `edge` sugiere que el modelo esta pensado para hardware modesto, pero el autor no publica una lista de GPU recomendadas.
- GPU de consumo: por tamano de pesos, cabe previsiblemente en GPU de consumo con 4-8 GB de VRAM o mas, aunque no se confirma en la documentacion disponible.
- Opciones de despliegue: `transformers` (libreria declarada), y el tag `endpoints_compatible` indica compatibilidad con endpoints gestionados. No se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; solo se declara la orientacion `low-latency` sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Zen ASR 0.6B | 938.008.576 | no disponible | en, zh | apache-2.0 | Orientado a edge y baja latencia |
| Zen ASR (`zenlm/zen-asr`) | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada | Modelo de la misma coleccion, referenciado en la model card |
| Zen Aligner (`zenlm/zen-aligner`) | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada | Orientado a alineacion, mismo ecosistema |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos de la misma coleccion para establecer una comparativa de rendimiento. No hay informacion en la documentacion proporcionada sobre modelos comparables de terceros (Whisper, Parakeet u otros) que permita una tabla cuantitativa.

## Limitaciones y advertencias

- Cobertura de idiomas limitada: solo se declaran ingles y chino; no se documenta el comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinacion en ASR: como cualquier modelo de transcripcion, puede producir texto plausible no presente en el audio; no se publican tasas de error (WER) que permitan acotar el riesgo.
- Sin datos de benchmarks ni de evaluacion: no existen cifras publicadas de WER, latencia o throughput, lo que impide validar las afirmaciones de `low-latency` y `edge` antes de un despliegue en produccion.
- Documentacion tecnica incompleta: no se especifican contexto, arquitectura interna, datos de entrenamiento ni proceso de cuantizacion.
- Licencia Apache-2.0: permite uso comercial y modificacion con las obligaciones habituales de atribucion y aviso; deben revisarse los ficheros `LICENSE` y `NOTICE` del repositorio.
- Popularidad muy baja: 28 descargas y 0 likes en el momento de la consulta, sin evidencia de comunidad ni soporte amplio.
- Fecha de creacion y actualizacion: repositorio creado el 2026-05-30 y actualizado el 2026-12-25; conviene verificar el historial de cambios antes de fijar una version.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zenlm/zen-asr-0.6b
- Web de Zen LM: https://zenlm.io
- Documentacion: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Coleccion Zen ASR: https://huggingface.co/collections/zenlm/zen-3-asr-transcription-and-alignment
- Modelo Zen ASR: https://huggingface.co/zenlm/zen-asr
- Modelo Zen Aligner: https://huggingface.co/zenlm/zen-aligner
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
