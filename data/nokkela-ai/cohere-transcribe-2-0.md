# nokkela-ai/cohere-transcribe-2.0

## Resumen

Cohere Transcribe 2.0 es un modelo de reconocimiento automatico del habla (ASR) de codigo abierto con 2.147 millones de parametros, desarrollado por Cohere y Cohere Labs. Esta ficha corresponde a un fork independiente publicado por nokkela-ai (región eu) del modelo original CohereLabs/cohere-transcribe-2.0, con los mismos pesos y licencia Apache 2.0. El modelo transcribe audio en 14 idiomas, detecta automaticamente el idioma hablado, genera marcas de tiempo a nivel de palabra y puede funcionar como alineador forzado.

Su relevancia radica en que combina en un unico checkpoint de 2B tres funciones que habitualmente requieren modelos separados: transcripcion multilingue, timestamps por palabra y forced alignment. Ademas ofrece dos modos de transcripcion (verbatim y clean) y una variante Nano de 450M parametros con las mismas capacidades.

La arquitectura es un encoder-decoder basado en Conformer (FastConformer con RoPE, normalizacion QK, SwiGLU y RMSNorm) y un decoder Transformer ligero con grouped-query attention. El modelo se distribuye en formato safetensors para la libreria transformers (v5.27.0 o superior) y el repositorio ocupa 4,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder basado en Conformer (FastConformer + decoder Transformer con GQA) |
| Parametros totales | 2.147.302.279 (2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el audio superior a 35 s se divide automaticamente en puntos de silencio y se recompone) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF) |
| Idiomas soportados | 14: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino mandarin |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea un encoder FastConformer que incorpora rotary position embeddings (RoPE), normalizacion QK, activaciones SwiGLU y RMSNorm para extraer representaciones acusticas a partir de espectrogramas log-Mel de 16 kHz en mono. El decoder es un Transformer ligero con grouped-query attention que genera los tokens de texto. Dos cabezas adicionales sobre el encoder predicen las marcas de tiempo de las palabras.

El entrenamiento se realizo desde cero con objetivo de entropia cruzada supervisada sobre los tokens de salida, complementado con CTC con riesgo de Bayes y entropia cruzada binaria para las dos cabezas de timestamps. La model card no detalla el numero de tokens de audio ni la composicion del dataset, y no menciona fases de RLHF o DPO. El audio de entrada se remuestrea a 16 kHz y se promedia a mono si es multicanal; los audios de mas de 35 segundos se segmentan automaticamente en puntos de baja energia.

## Capacidades

- Transcripcion de voz a texto en 14 idiomas (9 europeos, 4 APAC y arabe).
- Deteccion automatica del idioma hablado o seleccion manual mediante codigo de idioma.
- Generacion de marcas de tiempo a nivel de palabra.
- Modo verbatim (conserva muletillas y repeticiones) y modo clean (transcripcion depurada).
- Funcion de alineador forzado (forced alignment) sobre transcripciones existentes.
- Procesamiento de audio desde ruta local, URL o array de 16 kHz en mono.
- Segmentacion automatica de audios largos (mas de 35 s) en puntos de silencio con recompuesto mediante `audio_chunk_index`.
- Integracion nativa con transformers v5.27.0 o superior (requiere Python 3.11+).

## Casos de uso

- Subtitulado y transcripcion de video: el modelo genera marcas de tiempo por palabra, lo que permite construir subtitulos SRT/VTT alineados sin un pipeline de forced alignment adicional.
- Actas y notas de reuniones multilingues: con deteccion automatica de idioma y modo clean, se pueden transcribir reuniones con participantes en distintos idiomas y obtener texto limpio para resumenes posteriores.
- Atencion al cliente y analitica de llamadas: la transcripcion verbatim conserva muletillas y repeticiones, util para analizar calidad de conversaciones y entrenar modelos de analisis de sentimiento sobre llamadas.
- Alineacion forzada de corpus: investigadores que ya disponen de transcripciones pueden usar el modelo como forced aligner para obtener timestamps por palabra en datasets de habla.
- Pipelines de accesibilidad: transcripcion en tiempo casi real de contenido audiovisual para generar subtitulos en 14 idiomas en una unica pasada.
- Analisis de medios y periodismo: transcripcion de entrevistas, ruedas de prensa y podcasts con segmentacion automatica de audios largos sin preprocesado manual.
- Investigacion en ASR: al ser Apache 2.0 y estar disponible en el leaderboard de ASR de Hugging Face, sirve como baseline reproducible para comparar fine-tunings y tecnicas de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 2.147 millones de parametros en safetensors (pesos en fp32) el checkpoint ocupa aproximadamente 8,6 GB, y en bf16/fp16 unos 4,3 GB, a lo que hay que sumar la memoria del encoder de audio y del decoder.
- GPU recomendadas: no disponible. Por tamano, el modelo en bf16 cabe en GPUs consumer con 8-12 GB de VRAM (por ejemplo, RTX 3070/4070 o superiores con 12 GB o mas), aunque no se confirma en la model card.
- Opciones de despliegue: transformers v5.27.0 o superior con `AutoModelForSpeechSeq2Seq` y `AutoProcessor` (inferencia offline). La model card remite a una seccion de serving y alta concurrencia que no ha sido incluida en la informacion disponible. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 (este fork) | 2.147M | Segmentacion automatica > 35 s | 14 | Apache 2.0 | Hugging Face (nokkela-ai y CohereLabs) |
| Cohere Transcribe 2.0 Nano | 450M | No disponible | 14 (mismas capacidades) | Apache 2.0 | Hugging Face (CohereLabs) |
| Cohere Transcribe 03-2026 (predecesor) | No disponible | No disponible | No disponible | No disponible | Hugging Face (CohereLabs) |

No se dispone de datos comparativos de rendimiento entre estos modelos. El predecesor no incluye, segun la model card, las funciones de timestamps y alineacion forzada que si incorpora la version 2.0.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al tratarse de un modelo entrenado en 14 idiomas, el rendimiento puede variar entre idiomas y dialectos.
- Riesgo de alucinacion en audio de baja calidad, ruidoso o con musica de fondo; no se especifican metricas de WER por idioma en la informacion disponible.
- Limitacion de idioma: solo se soportan 14 idiomas concretos; otras lenguas no estan cubiertas.
- La longitud de contexto no esta documentada y el modelo trocea audios de mas de 35 segundos en puntos de silencio, lo que puede degradar la transcripcion en audios continuos sin pausas.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion.
- Este repositorio es un fork independiente de nokkela-ai con 0 descargas y 0 likes en el momento de la ficha; para produccion conviene verificar la integridad frente al modelo original CohereLabs/cohere-transcribe-2.0.
- Requiere transformers v5.27.0 o superior y Python 3.11+, lo que puede limitar entornos con versiones anteriores.
- No se documenta soporte oficial para despliegue en llama.cpp, Ollama o vLLM; la unica via confirmada es transformers.

## Enlaces

- Repositorio del fork: https://huggingface.co/nokkela-ai/cohere-transcribe-2.0
- Modelo original (CohereLabs): https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Variante Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Predecesor: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
- Demo (Space): https://huggingface.co/spaces/CohereLabs/cohere-transcribe-2.0
- Cohere: https://cohere.com
- Cohere Labs: https://cohere.com/research
- Banner del fork: https://raw.githubusercontent.com/NokkelaAI/nokkela-huggingface-fork-banner/main/nokkela-fork-banner.svg
