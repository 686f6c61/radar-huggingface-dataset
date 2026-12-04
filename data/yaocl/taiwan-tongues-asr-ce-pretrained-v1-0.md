# yaocl/Taiwan-Tongues-ASR-CE-pretrained-v1.0

## Resumen

Taiwan-Tongues-ASR-CE-pretrained-v1.0 es un modelo de reconocimiento automatico del habla (ASR) publicado por el usuario yaocl en Hugging Face, derivado mediante ajuste fino del checkpoint openai/whisper-large-v2. Su proposito es cubrir las lenguas habladas en Taiwan: mandarin (zh), taiwanes minnan (nan), hakka (hak) e ingles (en), un conjunto de variedades linguisticas poco representadas en los modelos ASR genericos.

El modelo se distribuye como checkpoint de preentrenamiento en formato nativo de transformers (model.safetensors), pensado para seguir afinando sobre corpus multilingues de Taiwan, no como modelo de inferencia listo para produccion. El autor remite a la version empaquetada en CTranslate2/faster-whisper para uso directo en inferencia. Cuenta con 1.609.692.160 parametros (aproximadamente 1,6 mil millones), coherente con la arquitectura Whisper large-v2.

Es relevante porque aborda un nicho con escasa cobertura: el taiwanes minnan y el hakka tienen pocos recursos ASR abiertos, y este checkpoint ofrece una base afinada sobre la que la comunidad puede construir. No obstante, el modelo tiene cero descargas y cero likes en el momento de la ficha, y la licencia "other" remite a los terminos del proyecto upstream, lo que exige revision legal antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v2) |
| Parametros totales | 1.609.692.160 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper large-v2 usa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors se puede convertir a GGUF/CT2 externamente |
| Idiomas soportados | zh (mandarin), nan (taiwanes minnan), hak (hakka), en (ingles) |
| Licencia | other (sujeta a los terminos del proyecto Taiwan-Tongues-ASR-CE) |
| Formato de pesos | safetensors (model.safetensors); la model card menciona tambien model.bin |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-large-v2, un transformer encoder-decoder con atencion completa disenado para transcripcion de audio en ventanas de 30 segundos. El checkpoint conserva la arquitectura original y ha sido afinado sobre corpus de las lenguas de Taiwan, segun indica el autor, que remite al repositorio GitHub del proyecto Taiwan-Tongues-ASR-CE para los detalles completos del pipeline de entrenamiento.

La model card no especifica el numero de tokens de audio, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o decodificacion especulativa. El autor recomienda el uso de WebDataset en formato tar para entrenamiento en streaming y menciona scripts (run.sh, train_asr.py) con parametros como model_name_or_path, corpus_data_dir, dataset_config_name y language. No se documentan innovaciones tecnicas adicionales mas alla del ajuste fino multilingue.

## Capacidades

- Transcripcion de voz a texto en mandarin, taiwanes minnan, hakka e ingles.
- Reconocimiento de habla multilingue dentro de la misma familia de lenguas de Taiwan.
- Base para ajuste fino adicional sobre corpus propios (preentrenamiento, no solo inferencia).
- Compatible con el ecosistema transformers (config.json, tokenizer.json, preprocessor_config.json).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje generativo de proposito general).
- No se documentan capacidades de vision, audio multimodal ni modo de razonamiento explicito.

## Casos de uso

- Transcripcion de archivos audiovisuales en taiwanes minnan: el modelo puede convertir grabaciones de medios o entrevistas a texto, cubriendo una lengua con pocos recursos ASR disponibles.
- Subtitulado de contenido en hakka: util para television publica o archivos culturales que necesitan subtitulos automaticos en esta variedad.
- Investigacion linguistica: generacion de transcripciones para corpus de habla espontanea en lenguas de Taiwan, con posibilidad de corregir y reentrenar sobre los resultados.
- Punto de partida para ajuste fino: equipos que dispongan de corpus propios pueden partir de este checkpoint en lugar de whisper-large-v2 para acelerar la adaptacion al dominio.
- Atencion al cliente en mandarin de Taiwan: transcripcion de llamadas o mensajes de voz en un registro local, no solo mandarin estandar.
- Documentacion de archivos orales: digitalizacion y transcripcion de entrevistas o registros historicos en lenguas minoritarias de Taiwan.
- Sistemas de accesibilidad: conversion de audio a texto para personas con discapacidad auditiva en entornos multilingues de Taiwan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,2 GB solo para pesos, mas memoria de activaciones y buffers de audio; en la practica se recomienda al menos 6-8 GB.
- En cuantizacion int8 el peso baja a unos 1,6 GB; en int4 a unos 0,8-1 GB, aunque estas conversiones no estan documentadas por el autor.
- GPU recomendadas: NVIDIA A100, H100 o L40S para lotes grandes; RTX 4090, RTX 3090 o RTX 4080 para uso individual.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 en adelante).
- Opciones de despliegue: transformers (formato nativo del checkpoint), conversion a CTranslate2/faster-whisper para inferencia optimizada, y potencialmente llama.cpp/Ollama tras conversion a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Taiwan-Tongues-ASR-CE-pretrained-v1.0 | 1,6 B | ventanas de 30 s (Whisper) | zh, nan, hak, en | other | Hugging Face (0 descargas) |
| openai/whisper-large-v2 | 1,55 B | ventanas de 30 s | ~99 idiomas (sin nan/hak especificos) | MIT | Hugging Face, ampliamente usado |
| openai/whisper-large-v3 | 1,55 B | ventanas de 30 s | ~99 idiomas | MIT | Hugging Face |
| Taiwan-Tongues-ASR-CE (inferencia) | no disponible | no disponible | zh, nan, hak, en | other | Hugging Face (CTranslate2/faster-whisper) |

## Limitaciones y advertencias

- Modelo de preentrenamiento: el autor indica explicitamente que para inferencia directa debe usarse la version CTranslate2/faster-whisper, no este checkpoint.
- Licencia "other": los terminos remiten al proyecto Taiwan-Tongues-ASR-CE; es necesario revisar las condiciones antes de cualquier uso comercial.
- Sin datos publicados de benchmarks, por lo que el rendimiento real en cada lengua no esta cuantificado.
- Riesgo de alucinacion en segmentos de audio con ruido, silencios o habla solapada, comun en modelos Whisper.
- Cobertura limitada a cuatro lenguas; no se documenta soporte de code-switching explicito entre ellas.
- Sesgos potenciales derivados del corpus de entrenamiento, no documentados por el autor.
- Modelo con cero descargas y cero likes: sin validacion comunitaria ni reportes de uso en produccion.
- La model card mezcla referencias a model.bin y model.safetensors; conviene verificar el contenido real del repositorio antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/yaocl/Taiwan-Tongues-ASR-CE-pretrained-v1.0
- Repositorio GitHub del proyecto: https://github.com/adi-gov-tw/Taiwan-Tongues-ASR-CE
- Modelo de inferencia (CTranslate2/faster-whisper): https://huggingface.co/adi-gov-tw/Taiwan-Tongues-ASR-CE
- Dataset del proyecto: https://huggingface.co/datasets/adi-gov-tw/Taiwan-Tongues-ASR-CE-dataset-zhtw
- Modelo base: https://huggingface.co/openai/whisper-large-v2
