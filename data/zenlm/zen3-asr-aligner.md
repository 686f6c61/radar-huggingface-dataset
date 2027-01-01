# zenlm/zen3-asr-aligner

## Resumen
Zen Aligner (ID en el Hub `zenlm/zen3-asr-aligner`, slug de repositorio `zenlm/zen-aligner`) es un modelo abierto de alineamiento forzado entre texto y audio, especializado en asignar marcas de tiempo a nivel de palabra para la generación de subtítulos y leyendas. Lo desarrolla Zen LM, una suite de especialistas independientes co-desarrollada por Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation (organización 501(c)(3)).

A diferencia de un modelo de reconocimiento de voz completo, su tarea es recibir una transcripción ya conocida junto con el audio y determinar en qué instante se pronuncia cada palabra, lo que resulta útil en pipelines de subtitulado, doblaje y sincronización. El modelo se publica bajo licencia Apache-2.0, con pesos en formato safetensors y compatibilidad con la librería `transformers` mediante el pipeline `automatic-speech-recognition`.

Los metadatos del Hub indican 917.728.896 parámetros y un tamaño de repositorio de 1,8 GB. La información publicada no detalla la arquitectura interna, el proceso de entrenamiento ni resultados de benchmarks, por lo que los apartados correspondientes se limitan a lo disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el Hub la etiqueta como `qwen3_asr` a nivel de tipo de transformers) |
| Parametros totales | 917.728.896 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La información disponible no describe la arquitectura interna del modelo. Los metadatos del Hub lo clasifican dentro del tipo `qwen3_asr` de `transformers` y el pipeline es `automatic-speech-recognition`, lo que sugiere una implementación basada en la familia de modelos ASR de Qwen3, pero la model card no confirma detalles sobre capas, mecanismo de atención ni si emplea alguna variante híbrida.

Tampoco se publican datos sobre el entrenamiento: no se indica el número de tokens, la composición del dataset de audio-texto, ni si hubo etapas de ajuste supervisado, RLHF o preferencias. El único dato operativo explícito es que se trata de un modelo de alineamiento forzado (forced alignment) orientado a producir marcas de tiempo por palabra.

## Capacidades
- Alineamiento forzado entre una transcripción dada y la señal de audio, asignando marcas de tiempo a nivel de palabra.
- Generación de marcas de tiempo para subtítulos y leyendas.
- Integración con el pipeline `automatic-speech-recognition` de `transformers`.
- Soporte de los idiomas inglés (en) y chino (zh) según los metadatos del Hub.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el Hub).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso ni modo thinking.

## Casos de uso
- Subtitulado automático de vídeo: a partir de una transcripción existente y el audio, el modelo asigna los instantes de inicio y fin de cada palabra para generar ficheros SRT o VTT sincronizados.
- Sincronización de transcripciones de reuniones: partiendo de una transcripción revisada por humanos, se obtienen marcas de tiempo que permiten navegar por el audio y resaltar el segmento correspondiente.
- Doblaje y localización: el alineamiento por palabra permite ajustar la duración de frases dobladas y verificar la sincronía con la locución original.
- Indexación y búsqueda en archivos de audio: las marcas de tiempo habilitan búsquedas por palabra clave que devuelven el instante exacto en el que se pronuncia.
- Procesado por lotes de archivos de audio en inglés o chino: al ser compatible con el pipeline `automatic-speech-recognition` de `transformers`, puede integrarse en scripts de transcripción masiva.
- Post-procesado de ASR: combinar la salida de un modelo de transcripción (como Zen ASR o Zen ASR 0.6B, citados en la model card) con este alineador para añadir timestamps por palabra a transcripciones que no los incluyen.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: con 917.728.896 parámetros y pesos safetensors en fp16, la estimación ronda los 1,8 GB solo de pesos, más la memoria correspondiente a las activaciones y al extractor de características del audio. La información disponible no detalla cuantizaciones soportadas.
- GPU recomendadas: no se especifican en la model card. Por tamaño de pesos, el modelo es inferior a 2 GB en precisión de 16 bits, lo que lo hace asequible en GPU de consumo.
- Cabe en GPU de consumo: sí, con toda probabilidad, por el tamaño de pesos indicado (consumo típico habitual en tarjetas con 4 GB o más de VRAM), aunque no hay cifras oficiales publicadas.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`) y endpoints compatibles; no se documentan soporte específico de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
La información disponible no incluye comparaciones con otros modelos de alineamiento forzado (como WhisperX o los alineadores de MMS). Los únicos modelos relacionados citados en la model card son Zen ASR y Zen ASR 0.6B, que pertenecen a la misma suite y cubren la tarea complementaria de transcripción, no de alineamiento.

## Limitaciones y advertencias
- Solo se documentan los idiomas inglés y chino; no se garantiza el rendimiento en otros idiomas.
- Al ser un modelo de alineamiento forzado, su funcionamiento depende de disponer de una transcripción previa; no sustituye a un modelo ASR completo.
- No se han publicado benchmarks ni variantes cuantizadas, por lo que el comportamiento real en producción no puede verificarse con datos.
- No se documentan sesgos conocidos, pero no hay información sobre la composición de los datos de entrenamiento que permita evaluarlos.
- Riesgo de alucinación o desalineación no cuantificado en la documentación disponible.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar los ficheros `LICENSE` y `NOTICE` del repositorio.
- El repositorio `zenlm/zen3-asr-aligner` mantiene el slug `zenlm/zen-aligner` para compatibilidad de enlaces, lo que puede generar confusión en scripts y referencias.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/zenlm/zen3-asr-aligner
- Zen LM: https://zenlm.io
- Documentación: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Hanzo AI, Inc.: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zen ASR: https://huggingface.co/zenlm/zen-asr
- Zen ASR 0.6B: https://huggingface.co/zenlm/zen-asr-0.6b
- Colección Zen ASR: https://huggingface.co/collections/zenlm/zen-3-asr-transcription-and-alignment
