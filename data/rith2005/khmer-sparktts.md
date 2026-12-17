# rith2005/khmer-sparktts

## Resumen

Khmer Spark-TTS es un checkpoint de ajuste fino (fine-tuning) del modelo Spark-TTS orientado a la síntesis de voz (text-to-speech) a partir de texto en jemer (khmer). Lo publica el usuario rith2005 en Hugging Face y está pensado para inferencia local en CPU mediante una aplicación Docker alojada en un repositorio de GitHub del propio autor.

El modelo se apoya en la arquitectura de Spark-TTS, un sistema TTS basado en un backbone tipo Qwen2 (según los tags del repositorio) con un decodificador de audio BiCodec que se descarga por separado desde `unsloth/Spark-TTS-0.5B`. El repositorio pesa 2,0 GB y los metadatos del Hub indican 506.634.112 parámetros en los pesos.

Es relevante porque el jemer es un idioma con escaso soporte en sistemas TTS de código abierto, y este checkpoint representa un intento de adaptar un modelo TTS moderno a ese idioma. No obstante, la model card advierte explícitamente de que los pesos del checkpoint ajustado y los ficheros del tokenizer todavía no se han subido al repositorio, por lo que el modelo no es utilizable tal cual en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone tipo Qwen2 con decodificador de audio BiCodec (Spark-TTS) |
| Parametros totales | 506.634.112 (según metadatos del Hub) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Jemer (khmer), según tags y model card |
| Licencia | No disponible |
| Formato de pesos | Safetensors (según tags); pesos del checkpoint aún no subidos |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Spark-TTS, un sistema de síntesis de voz que combina un modelo de lenguaje tipo transformer (Qwen2, según los tags del repositorio) con un decodificador de audio BiCodec. El decodificador BiCodec no se incluye en este repositorio: la aplicación Docker lo descarga por separado desde `unsloth/Spark-TTS-0.5B`.

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens utilizados, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card indica únicamente que se trata de un checkpoint ajustado para generar voz a partir de texto en jemer y que se preparó para inferencia local en CPU mediante una aplicación Docker. Tampoco se detallan innovaciones técnicas específicas del ajuste.

## Capacidades

- Generación de voz (text-to-speech) a partir de texto en jemer.
- Salida de audio en formato WAV mono a 16 kHz, según la comprobación de humo realizada por el autor.
- Inferencia local en CPU mediante la aplicación Docker del repositorio de GitHub.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales.
- No se documentan capacidades multilingües más allá del jemer.
- No se documenta modo de razonamiento (thinking mode), visión ni audio de entrada.

## Casos de uso

- Síntesis de voz para contenidos en jemer: el modelo puede convertir texto en jemer a audio WAV de 16 kHz para locuciones, audiolibros o material educativo, aprovechando que es uno de los pocos checkpoints TTS de código abierto orientados a este idioma.
- Accesibilidad para hablantes de jemer: integrado en aplicaciones de lectura de texto en voz alta para personas con discapacidad visual, siempre que los pesos del checkpoint estén finalmente disponibles.
- Generación de avisos y anuncios automatizados: en sistemas de megafonía o notificaciones por voz en jemer, con inferencia local en CPU que evita depender de servicios en la nube.
- Prototipado de asistentes de voz en jemer: como componente TTS en pipelines de asistentes conversacionales locales, combinado con modelos de reconocimiento de voz y de lenguaje.
- Investigación en TTS de bajos recursos: como punto de partida para experimentos de ajuste fino y evaluación de síntesis de voz en jemer, dado que el autor indica que los detalles de evaluación se añadirán cuando estén disponibles.
- Despliegue en entornos sin GPU: la aplicación Docker permite ejecutar el modelo en portátiles con CPU y 16 GB de RAM, como el Apple M4 MacBook Air donde el autor realizó la comprobación de humo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se hacen afirmaciones sobre la calidad del modelo ni sobre su cobertura general del jemer.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo está pensado para inferencia en CPU; el autor lo verificó en un Apple M4 MacBook Air con 16 GB de RAM.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible; no se documenta el uso de GPU.
- Opciones de despliegue: aplicación Docker del repositorio de GitHub del autor; descarga de pesos mediante `hf download rith2005/khmer-sparktts --local-dir khmer_sparktts_final`; decodificador BiCodec descargado por separado desde `unsloth/Spark-TTS-0.5B`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos TTS para jemer ni con alternativas de la misma categoría.

## Limitaciones y advertencias

- Los pesos del checkpoint ajustado y los ficheros del tokenizer no se han subido al repositorio; el modelo no puede utilizarse tal cual en el momento de redactar esta ficha.
- La licencia no está especificada, por lo que no se puede confirmar la viabilidad de uso comercial.
- La model card no hace afirmaciones sobre la calidad de los benchmarks ni sobre la cobertura general del jemer; no hay evaluación publicada.
- No se documentan sesgos conocidos, pero al ser un ajuste fino sobre un idioma de bajos recursos, la cobertura y la naturalidad pueden ser limitadas.
- Riesgo de alucinación o de pronunciación incorrecta: no evaluado en la información disponible.
- El decodificador de audio BiCodec se descarga por separado desde otro repositorio (`unsloth/Spark-TTS-0.5B`), lo que añade una dependencia externa al despliegue.
- La comprobación de humo se realizó en un Apple M4 MacBook Air con 16 GB de RAM; no hay datos de rendimiento en otros entornos.

## Enlaces

- Hugging Face: https://huggingface.co/rith2005/khmer-sparktts
- Repositorio GitHub (carpeta Docker): https://github.com/DUKPagnarith/I5_Advance_Programing_For_Data_Science-/tree/codex/khmer-sparktts-docker/Docker
- Repositorio del decodificador BiCodec: https://huggingface.co/unsloth/Spark-TTS-0.5B
