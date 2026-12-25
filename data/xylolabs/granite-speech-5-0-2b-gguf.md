# Xylolabs/granite-speech-5.0-2b-GGUF

## Resumen

Granite Speech 5.0 2B es un modelo de voz-lenguaje compacto de IBM disenado para reconocimiento automatico del habla (ASR) multilingue y traduccion automatica del habla (AST) bidireccional en ingles, frances, aleman, espanol, portugues y japones. El modelo base ha sido entrenado mediante la alineacion de modalidades de un checkpoint intermedio de granite-4.0-1b-base con datos de audio y texto, lo que permite transcribir y traducir audio directamente sin depender de un pipeline separado de ASR y traduccion.

Esta ficha corresponde a la cuantizacion GGUF publicada por Xylolabs, que redistribuye el modelo base en seis tamanos de cuantizacion (Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS y Q3_K_M) junto con un codificador de audio en Q8_0 de 515 MB (frente a los 1.16 GB del original). El modelo base cuenta con aproximadamente 1.837 millones de parametros (metadatos del Hub) y esta pensado para despliegues en entornos con recursos limitados, incluyendo GPU de consumo.

Su relevancia actual radica en que ofrece capacidades de transcripcion y traduccion de voz de codigo abierto con licencia Apache-2.0, soporte para listas de palabras clave de hasta 2000 terminos (keyword-biased ASR), identificacion de idioma de entrada y una calidad que, segun la model card, se mantiene al nivel del modelo BF16 hasta la cuantizacion IQ4_XS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de voz-lenguaje (encoder de audio + modelo de lenguaje tipo transformer); arquitectura interna detallada no disponible en la informacion proporcionada |
| Parametros totales | 1.837.275.136 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M (modelo de lenguaje); codificador de audio en Q8_0 |
| Idiomas soportados | Ingles (en), frances (fr), aleman (de), espanol (es), portugues (pt), japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizado con imatrix) |

## Arquitectura y entrenamiento

Granite Speech 5.0 2B combina un codificador de audio con un modelo de lenguaje de aproximadamente 1.837 millones de parametros derivado de granite-4.0-1b-base. El entrenamiento se realizo alineando modalidades: se partio de un checkpoint intermedio de granite-4.0-1b-base y se adapto con datos de audio de 390.000 horas provenientes de corpus publicos para ASR y AST, ademas de datos sinteticos orientados a ASR en japones, ASR con sesgo por palabras clave y traduccion del habla.

Respecto a su predecesor (granite-speech-4.1-2b), mantiene el mismo numero de parametros pero incorpora mejoras en precision de transcripcion de voz corta en ingles, mayor robustez frente a ruido, reverberacion y microfonos lejanos, soporte de identificacion de idioma de entrada, mejor traduccion de voz conversacional y de formato largo, y listas de palabras clave ampliadas hasta 2000 terminos. Los detalles concretos sobre la funcion de perdida, tecnicas de RLHF/DPO o innovaciones especificas de atencion no estan disponibles en la informacion proporcionada.

La cuantizacion GGUF de Xylolabs emplea imatrix y mantiene el codificador de audio en Q8_0. Los archivos van de 0.95 GB (Q3_K_M) a 1.96 GB (Q8_0), reduciendo el codificador de audio de 1.16 GB a 515 MB.

## Capacidades

- Reconocimiento automatico del habla multilingue en ingles, frances, aleman, espanol, portugues y japones.
- Traduccion automatica del habla bidireccional (de cualquier idioma soportado al ingles y del ingles a los idiomas soportados).
- Identificacion de idioma de entrada mediante prompting para ASR multilingue.
- ASR con sesgo por palabras clave (keyword-biased ASR y AST) con listas de hasta 2000 terminos, util para vocabulario tecnico, nombres propios y dominios especializados.
- Transcripcion de voz de formato largo y conversacional.
- Robustez frente a ruido, reverberacion y captura con microfono lejano.
- Generacion de texto a partir de audio mediante interfaz conversacional compatible con `/v1/chat/completions` (endpoints compatibles con OpenAI, segun los tags del Hub).
- El modelo no es un asistente de texto generalista; sus capacidades se centran en tareas de voz a texto y traduccion de voz.

## Casos de uso

- **Transcripcion de reuniones y actas**: el modelo puede procesar grabaciones de voz conversacional y de formato largo en ingles, frances, aleman, espanol, portugues o japones, generando transcripciones con puntuacion y mayusculas. Es adecuado por su soporte de voz conversacional y de microfono lejano.
- **Subtitulado y doblaje automatizado**: puede transcribir y traducir simultaneamente contenido audiovisual en escenarios de traduccion bidireccional, reduciendo la necesidad de dos sistemas independientes (ASR y traductor).
- **Atencion al cliente multilingue**: integrado via llama-server como endpoint compatible, permite transcribir llamadas en tiempo casi real y derivarlas al agente adecuado; el sesgo por palabras clave hasta 2000 terminos ayuda a reconocer nombres de productos y terminos de negocio.
- **Documentacion clinica o legal dictada**: el ASR con sesgo por palabras clave permite incorporar terminologia especializada (diagnosticos, articulos legales) en la lista de biasing para mejorar la fidelidad de la transcripcion.
- **Transcripcion de contenido de herramientas de accesibilidad**: al ejecutarse en GGUF sobre llama.cpp, puede desplegarse en equipos locales, portatiles o dispositivos con poca memoria, ampliando el acceso a transcripcion de voz sin depender de la nube.
- **Analisis de grabaciones de call center a escala**: la cuantizacion Q4_K_M (1.14 GB) o IQ4_XS (1.05 GB) permite ejecutar transcripcion masiva en GPU de consumo o en servidores modestos manteniendo, segun la model card, una tasa de error equivalente al BF16.
- **Traduccion de entrevistas y contenido de video**: la combinacion de ASR y AST en un unico modelo simplifica pipelines de localizacion para contenido en los seis idiomas soportados.

## Benchmarks y rendimiento

La model card del repositorio GGUF publica la siguiente tabla con la tasa de error de palabras (WER) en 60 clips de prueba de FLEURS por idioma en ingles, aleman, frances, espanol y portugues, y tasa de error de caracteres (CER) en japones, usando el codificador de audio Q8_0. El modelo BF16 con su codificador BF16 obtiene un WER del 7,42 % y una CER del 6,50 %.

| Cuantizacion | Tamano | WER | CER japones | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 1.96 GB | 7.21% | 6.50% | 0.0030 | 97.27% |
| Xylolabs Q6_K | 1.51 GB | 7.23% | 6.74% | 0.0138 | 94.23% |
| Xylolabs Q5_K_M | 1.32 GB | 7.25% | 6.44% | 0.0204 | 93.41% |
| Xylolabs Q4_K_M | 1.14 GB | 7.19% | 6.47% | 0.0558 | 88.86% |
| Xylolabs IQ4_XS | 1.05 GB | 7.34% | 6.47% | 0.0751 | 87.14% |
| Xylolabs Q3_K_M | 0.95 GB | 7.53% | 6.88% | 0.2621 | 76.87% |

Donde KL y Top-1 comparan el modelo de texto cuantizado con BF16 sobre WikiText-2, datos de chat y texto no visto. El emisor senala que hasta IQ4_XS las tasas de error se mantienen al nivel de BF16, mientras que Q3_K_M transcribe ligeramente peor, y que las diferencias de unas decimas de punto estan dentro de lo que puede resolver una muestra tan pequena.

La model card del modelo base menciona evaluaciones en el Open ASR Leaderboard, el FFASR leaderboard, CommonVoice, CoVoST y FLEURS, pero solo en forma de graficas, sin cifras numericas explicitas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente entre 1 y 2,5 GB segun cuantizacion (archivos de 0.95 GB a 1.96 GB) mas el codificador de audio Q8_0 (515 MB) y memoria para el KV cache, cuyo tamano depende de la longitud de contexto no disponible.
- Capaz de ejecutarse en GPU de consumo de gama media y baja (por ejemplo, tarjetas con 4-8 GB de VRAM, como RTX 3050, RTX 4060 o superiores), dado el reducido tamano de los archivos.
- Tambien viable en CPU usando el backend de llama.cpp con los archivos Q4_K_M o IQ4_XS.
- Opciones de despliegue documentadas: `llama-server` con `llama-server -hf Xylolabs/granite-speech-5.0-2b-GGUF:Q4_K_M`, que descarga automaticamente el codificador de audio. Al ser GGUF, es compatible con el ecosistema llama.cpp (llama.cpp, Ollama, etc.); la compatibilidad con vLLM o TGI no esta confirmada en la informacion proporcionada.
- Interfaz: envio de audio como `input_audio` al endpoint `/v1/chat/completions` con un prompt como "transcribe the speech with proper punctuation and capitalization".
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| granite-speech-5.0-2b (IBM) | 1.837M (aprox.) | en, fr, de, es, pt, ja | No disponible | Apache-2.0 | safetensors (BF16) | Hugging Face |
| granite-speech-5.0-2b-GGUF (Xylolabs) | 1.837M (aprox.) | en, fr, de, es, pt, ja | No disponible | Apache-2.0 | GGUF (6 cuantizaciones) | Hugging Face |
| granite-speech-4.1-2b (IBM) | Mismo numero de parametros que 5.0 | No disponible | No disponible | Apache-2.0 | No disponible | Hugging Face |

Predecesor (granite-speech-4.1-2b): mantiene el mismo recuento de parametros que la version 5.0, pero segun la model card del base no incorpora las mejoras de robustez frente a ruido, identificacion de idioma de entrada, listas de palabras clave de hasta 2000 terminos ni la mejora en traduccion de voz conversacional y de formato largo. No se dispone de datos adicionales de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- **Idiomas limitados**: solo cubre ingles, frances, aleman, espanol, portugues y japones; no soporta otros idiomas.
- **Riesgo de alucinacion**: como modelo de voz-lenguaje, puede generar texto no fiel al audio en condiciones de ruido extremo o audio de baja calidad; la model card indica mejoras en robustez, pero no cuantifica el riesgo.
- **Muestra de benchmarks pequena**: los resultados de la comparativa de cuantizaciones provienen de 60 clips por idioma, lo que limita la precision estadistica de las diferencias entre cuantizaciones.
- **Degradacion en Q3_K_M**: segun la model card, la cuantizacion Q3_K_M presenta un WER ligeramente peor (7,53 %) y un Top-1 de 76,87 %, con un Mean KL de 0,2621, muy superior al resto; no se recomienda para produccion sensible a la precision.
- **Licencia**: Apache-2.0, que permite uso comercial sin restricciones adicionales conocidas, pero debe revisarse el archivo NOTICE incluido en el repositorio.
- **Contexto no especificado**: no se dispone de longitud maxima de contexto, lo que dificulta planificar cargas de audio muy largas en produccion.
- **Dependencia de la interfaz**: el uso recomendado pasa por llama.cpp y el endpoint compatible con OpenAI; otros frameworks (vLLM, TGI) no estan confirmados.
- **Repositorio comunitario**: la cuantizacion la publica Xylolabs, no IBM; conviene verificar la fidelidad de los archivos frente al modelo base en despliegues criticos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/granite-speech-5.0-2b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-speech-5.0-2b
- Modelo de lenguaje de partida: https://huggingface.co/ibm-granite/granite-4.0-1b-base
- Predecesor: https://huggingface.co/ibm-granite/granite-speech-4.1-2b
- Open ASR Leaderboard: https://huggingface.co/spaces/hf-audio/open_asr_leaderboard
- FFASR Leaderboard: https://huggingface.co/spaces/treble-technologies/ffasr
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repositorio GGUF: https://huggingface.co/Xylolabs/granite-speech-5.0-2b-GGUF/blob/main/BENCHMARKS.md
- Datos de precision por tamano: https://huggingface.co/Xylolabs/granite-speech-5.0-2b-GGUF/blob/main/accuracy-by-size.csv
- Referencias arXiv listadas en el repositorio: arxiv:2310.02943, arxiv:2505.08699, arxiv:2603.11243, arxiv:2604.12398, arxiv:2604.22817, arxiv:2604.11269, arxiv:2603.08397 (sin descripcion individual en la informacion proporcionada)
