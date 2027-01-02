# voicewell/omniasr-llm-1b-v2-bfloat16

## Resumen
Voicewell OmniASR-LLM-1B-v2 (bfloat16) es una variante cuantizada en bfloat16 del modelo base hf-audio/omniasr-llm-1b-v2, publicada por el usuario voicewell dentro de la familia OmniASR de reconocimiento automatico del habla (ASR). El modelo combina un modulo de codificacion de audio con un decodificador basado en transformer y lenguaje, orientado a transcripcion multilingue, y se distribuye en formato safetensors compatible con la libreria transformers. La ficha en Hugging Face declara el pipeline automatic-speech-recognition y la biblioteca transformers, e indica compatibilidad con endpoints.

El punto fuerte del modelo es su cobertura idiomatica masiva: la model card lista cientos de codigos ISO 639-3, desde lenguas ampliamente habladas (spa, eng, fra, deu, ara, hin, zho, rus) hasta lenguas minoritarias y africanas (por ejemplo, bam, ewe, hausa, yoruba, zul, nko). Esto lo posiciona como una alternativa abierta para escenarios de transcripcion automatica en idiomas con pocos recursos, donde los modelos comerciales suelen no cubrir o rendir mal.

El modelo se publica bajo licencia Apache-2.0, con un total de 2.286.560.768 parametros de pesos en los metadatos del Hub y un tamano de repositorio de 4,6 GB. La disponibilidad de una variante en bfloat16 reduce el peso respecto a un checkpoint en float32 y facilita su despliegue en GPU con tensor cores bf16, manteniendo la precision esperable para inferencia ASR. Es relevante ahora porque el ecosistema ASR abierto carece de modelos de tamano 1-2B con cobertura idiomatica tan amplia y licencia permisiva, lo que permite integrarlo en productos y en investigacion comparativa sin restricciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (nombre del modelo: omniasr-llm; pipeline: automatic-speech-recognition) |
| Parametros totales | 2.286.560.768 (metadatos del Hub) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfloat16 (variante publicada); no se detallan otras |
| Idiomas soportados | Multilingue: cientos de codigos ISO 639-3 listados en la model card (spa, eng, fra, deu, por, ita, ara, hin, zho, rus, entre muchos otros) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
La informacion disponible no describe en detalle la arquitectura interna del modelo. Los metadatos indican que se trata de un modelo ASR de la familia OmniASR (tag omniasr y omnilingual-asr), con pipeline automatic-speech-recognition y libreria transformers. Por el nombre (omniasr-llm) y por el tamano (2,29 mil millones de parametros), cabe inferir un diseno de codificador de audio seguido de un decodificador de tipo transformer de lenguaje, pero la ficha no confirma detalles como numero de capas, dimensiones, tipo de atencion (full, lineal o hibrida) ni tokenizer.

El modelo base declarado es hf-audio/omniasr-llm-1b-v2, y como dataset de entrenamiento asociado aparace facebook/omnilingual-asr-corpus. Tambien se cita el identificador arxiv:2511.09690, que corresponde a un trabajo no detallado en la informacion disponible. No se informan el numero exacto de tokens de entrenamiento, la composicion del dataset por idioma, ni si se aplicaron etapas de RLHF, DPO o ajuste por instrucciones.

## Capacidades
- Transcripcion automatica del habla (ASR) multilingue en cientos de idiomas segun los codigos ISO 639-3 declarados.
- Cobertura de lenguas de pocos recursos y lenguas africanas, ademas de idiomas mayoritarios.
- Integracion con la pipeline automatic-speech-recognition de Hugging Face (transformers).
- Compatibilidad declarada con endpoints de inferencia del Hub.
- No se dispone de informacion sobre soporte de tool calling, razonamiento multi-paso, generacion de codigo, matematicas, vision, audio output, thinking mode ni agentes; la tarea declarada es unica y exclusivamente ASR.

## Casos de uso
- Transcripcion de reuniones multilingues: el modelo puede convertir grabaciones con varios idiomas en texto, usando la cobertura de cientos de codigos ISO para identificar y transcribir cada segmento.
- Subtitulado y accesibilidad en video: integrable en un pipeline de transcripcion continua para generar subtitulos en emisiones internacionales, gracias a la licencia Apache-2.0 sin coste por uso.
- Archivo y documentacion oral en lenguas minoritarias: util en proyectos linguisticos y de preservacion patrimonial que necesitan ASR abierto en idiomas con pocos recursos, donde los modelos comerciales no suelen ofrecer cobertura.
- Atencion al cliente por voz en mercados emergentes: desplegando el modelo en un servidor con GPU para transcribir llamadas en idiomas locales antes de aplicar un LLM de post-procesado.
- Analitica de centros de contacto: transcripcion por lotes de grandes volumenes de audio para extraer metricas de calidad, con coste controlado por la licencia permisiva.
- Sistemas embebidos o edge con GPU bf16: al ser una variante bfloat16 y un modelo de ~2,3B parametros, puede ejecutarse en GPUs consumer de gama alta para prototipos o aplicaciones con audio en tiempo casi real.
- Investigacion en ASR multilingue: como baseline abierto y reproducible para comparar tecnicas de adaptacion, fine-tuning o evaluacion en lenguas con pocos recursos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: con pesos en bfloat16 de 2,29B parametros, aproximadamente 4,6 GB solo para los pesos; sumando activaciones y buffers de audio, un rango tipico estimado de 6-10 GB segun longitud de audio y batch.
- GPU recomendadas: NVIDIA A100, H100, L40S o GPUs profesionales con soporte bf16. En consumer, RTX 3090 y RTX 4090 (24 GB) son candidatas por memoria.
- Cabe en consumer GPU: si, en GPUs con al menos ~8-10 GB efectivos para lotes pequenos; no cabe en GPUs integradas o con menos de 6 GB.
- Opciones de despliegue: transformers (pipeline automatic-speech-recognition); se declara compatibilidad con endpoints del Hub. No se explicitan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible (llama.cpp y Ollama no son formatos GGUF, por lo que la ejecucion nativa requeriria conversion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cobertura idiomatica | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| voicewell/omniasr-llm-1b-v2-bfloat16 | 2.286.560.768 | No disponible | Cientos de idiomas (ISO 639-3) | Apache-2.0 | Hugging Face |
| hf-audio/omniasr-llm-1b-v2 (base) | 1B segun el nombre (valor exacto no disponible) | No disponible | Cientos de idiomas | No disponible | Hugging Face |
| Whisper (OpenAI) | No disponible en la informacion proporcionada | No disponible | ~99 idiomas | No disponible en la informacion proporcionada | Disponible en abierto |
| MMS (Meta) | No disponible en la informacion proporcionada | No disponible | Mas de 1000 idiomas | No disponible en la informacion proporcionada | Disponible en abierto |

No se dispone de datos de benchmarks que permitan comparar el rendimiento del modelo con estas alternativas.

## Limitaciones y advertencias
- La model card no documenta sesgos conocidos ni comportamientos diferenciales por idioma.
- Riesgo de alucinacion: en ASR, puede producir transcripciones plausibles pero incorrectas, especialmente con audio ruidoso, acentos no representados o lenguas de pocos recursos.
- Limitaciones de contexto y tramo de audio: no se indica la duracion maxima de audio soportada ni la longitud de contexto, por lo que en produccion habria que segmentar.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset asociado.
- Cobertura real variable: la lista de idiomas no garantiza rendimiento uniforme; los idiomas de pocos recursos pueden tener calidad inferior a la de lenguas mayoritarias.
- No se han publicado evaluaciones independientes ni puntuaciones WER por idioma en la informacion disponible.
- La variante bfloat16 puede diferir numericamente del checkpoint original en float32; no se indica niveles de degradacion.
- No se informa del tokenizer ni del formato de entrada aceptado (frecuencia de muestreo, preprocesado), lo que requiere consultar la documentacion del base hf-audio/omniasr-llm-1b-v2 antes de integrarlo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/voicewell/omniasr-llm-1b-v2-bfloat16
- Modelo base: https://huggingface.co/hf-audio/omniasr-llm-1b-v2
- Dataset asociado: https://huggingface.co/datasets/facebook/omnilingual-asr-corpus
- Paper citado (identificador arXiv): https://arxiv.org/abs/2511.09690
