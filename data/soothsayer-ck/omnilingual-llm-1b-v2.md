# Soothsayer-CK/omnilingual-llm-1b-v2

## Resumen

Omnilingual ASR LLM 1B v2 es un modelo de reconocimiento automático del habla (ASR) desarrollado originalmente por Meta (repositorio `facebookresearch/omnilingual-asr`) y redistribuido en este repositorio de Hugging Face por el usuario Soothsayer-CK para su uso en el proyecto Soothsayer Saga. El modelo transcribe audio en aproximadamente 1.600 idiomas y está pensado para grabaciones, no para transcripción de voz en tiempo real.

El repositorio redistribuye los pesos originales de Meta en dos formatos: un GGUF en precisión de 16 bits (4,56 GB) y un export ONNX cuantizado a 7 bits por canal (con algunas capas mantenidas en 16 bits) pensado para CPU sin AVX2, con preparación de audio integrada que acepta entradas de 16 kHz. Los metadatos del Hub indican 2.279.609.856 parámetros totales y un tamaño de repositorio de 6,9 GB.

Su relevancia radica en la cobertura lingüística masiva (unas 1.600 lenguas) combinada con una licencia permisiva Apache 2.0 y la disponibilidad de formatos ligeros (GGUF y ONNX int8/7-bit) que permiten desplegarlo en hardware modesto, incluidos entornos sin aceleración AVX2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconocimiento del habla basado en encoder-decoder; detalles de arquitectura no especificados en la informacion proporcionada) |
| Parametros totales | 2.279.609.856 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF F16 (16 bits); ONNX con pesos redondeados a 7 bits por canal (algunas capas en 16 bits) |
| Idiomas soportados | aproximadamente 1.600 idiomas (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF y ONNX (con ficheros `.onnx.data` externos) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna, los datos de entrenamiento ni si hubo fases de RLHF o DPO. El modelo se presenta como un sistema ASR (pipeline `automatic-speech-recognition`) con encoder y decoder separados: el export ONNX incluye `encoder.int8.onnx` (2,7 MB más 0,99 GB de datos) y `decoder.int8.onnx` (1,5 MB más 1,37 GB de datos), junto con `prompt.tsv` y `tokens.txt`. Esto es consistente con una arquitectura encoder-decoder típica de los sistemas ASR basados en LLM, aunque no se confirma explícitamente.

La innovación técnica destacable de esta redistribución es el export ONNX optimizado para CPU sin AVX2, con cuantización a 7 bits por canal y preparación de audio integrada que acepta directamente audio de 16 kHz. El GGUF se convirtió desde los pesos originales de Meta en precisión de 16 bits. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni técnicas de alineación.

## Capacidades

- Reconocimiento automático del habla en aproximadamente 1.600 idiomas.
- Orientado a grabaciones (transcripción offline), no a voz en tiempo real.
- Export ONNX con preparación de audio integrada: acepta audio de 16 kHz directamente.
- Ejecución en CPU sin AVX2 mediante el export ONNX cuantizado.
- Ejecución mediante GGUF en precisión de 16 bits.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión, audio generativo o modo thinking: no disponibles (el modelo es exclusivamente ASR).

## Casos de uso

- Transcripción de archivos de audio en idiomas de bajos recursos: el modelo cubre unas 1.600 lenguas, por lo que resulta adecuado para digitalizar grabaciones de campo, entrevistas o archivos históricos en idiomas sin sistemas ASR comerciales.
- Procesamiento por lotes de grabaciones en servidores sin GPU: el export ONNX int8/7-bit funciona en CPU sin AVX2, lo que permite transcribir grandes volúmenes de audio en infraestructura convencional.
- Subtitulado y archivado de contenido audiovisual multilingüe: al aceptar audio de 16 kHz y cubrir un amplio rango de idiomas, puede integrarse en pipelines de generación de transcripciones para vídeo o radio.
- Investigación lingüística y documentación de lenguas minoritarias: la cobertura de ~1.600 idiomas lo hace útil para proyectos de preservación y análisis de corpus orales.
- Integración en aplicaciones de escritorio o edge con GGUF: el fichero GGUF F16 de 4,56 GB permite desplegar transcripción local en equipos con suficiente memoria, sin depender de servicios en la nube.
- Preprocesado para pipelines de NLP: las transcripciones generadas pueden alimentar sistemas posteriores de traducción, resumen o búsqueda, aprovechando la amplitud idiomática del modelo.
- Evaluación comparativa de ASR multilingüe: útil como referencia en estudios que midan la cobertura y calidad de transcripción en idiomas poco representados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el GGUF F16 ocupa 4,56 GB en disco; el export ONNX suma aproximadamente 2,36 GB de datos más los ficheros de grafo. La memoria en ejecución dependerá del runtime, pero se sitúa en el orden de los 2-5 GB.
- GPU recomendadas: no se especifican; el export ONNX está pensado para CPU sin AVX2, y el GGUF puede ejecutarse en GPU o CPU según el runtime.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 6-8 GB de VRAM o más (por ejemplo, RTX 3060, RTX 4060, RTX 4090), aunque no hay datos oficiales de consumo.
- Opciones de despliegue: llama.cpp/Ollama para el GGUF; ONNX Runtime para el export ONNX; no se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formatos |
|---|---|---|---|---|---|
| Omnilingual ASR LLM 1B v2 (esta ficha) | ~2,28 B | no disponible | ~1.600 | Apache-2.0 | GGUF, ONNX |
| Whisper large-v3 (OpenAI) | ~1,55 B | 30 s de audio por ventana | ~99 | MIT | safetensors, GGUF, ONNX |
| MMS (Meta) | ~1 B (segun variante) | no disponible | ~1.100+ | CC-BY-NC 4.0 | safetensors |
| SeamlessM4T v2 | ~2,3 B | no disponible | ~100 (voz) | CC-BY-NC 4.0 | safetensors |

Nota: los datos de los modelos comparables provienen de conocimiento general y pueden variar según la versión; no se han verificado contra la informacion proporcionada en esta busqueda.

## Limitaciones y advertencias

- El modelo está pensado para grabaciones, no para transcripción de voz en tiempo real; su uso en streaming no está soportado según la model card.
- No es un modelo de propósito general: no genera texto libre, no hace razonamiento ni tool calling; es exclusivamente ASR.
- La redistribución la realiza Soothsayer-CK, no Meta; Meta no respalda esta copia. Conviene verificar los checksums (`SHA256SUMS`) antes de usarla en producción.
- La cuantización ONNX a 7 bits por canal puede degradar la precisión respecto a los pesos originales de Meta; no hay benchmarks que cuantifiquen esa pérdida.
- No se dispone de información sobre sesgos, tasas de alucinación ni calidad por idioma; en idiomas de bajos recursos la precisión puede ser desigual.
- La licencia Apache-2.0 permite uso comercial, pero el modelo original es de Meta y conviene revisar también las condiciones del repositorio `facebookresearch/omnilingual-asr`.
- Los metadatos del Hub no listan los idiomas soportados de forma explícita; la cifra de ~1.600 proviene de la model card.
- El tamaño de contexto y la longitud máxima de audio procesable no están documentados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Soothsayer-CK/omnilingual-llm-1b-v2
- Repositorio original de Meta: https://github.com/facebookresearch/omnilingual-asr
