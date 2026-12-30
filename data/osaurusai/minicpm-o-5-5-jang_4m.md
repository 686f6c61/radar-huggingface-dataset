# OsaurusAI/MiniCPM-o-5.5-JANG_4M

## Resumen

MiniCPM-o-5.5-JANG_4M es un paquete cuantizado en formato JANG del modelo abierto openbmb/MiniCPM-o-5_5, publicado por OsaurusAI. El modelo base es un mixtura de expertos (MoE) omnimodal de 35,9B parametros totales con unos 3B parametros activos, pensado para procesar y generar texto, imagen, video, audio y voz en un unico modelo ("any-to-any").

La aportacion de esta version es la compresion: pasa de 71,89 GB de pesos en BF16 a 22,48 GiB con 5,372 bits efectivos por parametro, manteniendo alta fidelidad frente al maestro (KL media 0,0050 y top-1 del 98,46% sobre posiciones de respuesta en held-out). Incluye ademas un drafter de decodificacion especulativa DSpark de 508,1 MiB y soporte para prefill INT8 NAX en Apple Silicon, lo que lo orienta a inferencia local en Mac con libreria MLX.

Su relevancia practica esta en ofrecer capacidades omnimodales (vision, video, audio, TTS full-duplex y razonamiento con tool calling) en un tamano manejable para hardware de consumo Apple Silicon, bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 40 capas con atencion lineal Gated DeltaNet y atencion completa GQA con puertas (proporcion 3:1); 256 expertos enrutados con top-8 mas experto compartido |
| Parametros totales | 35,9B (modelo base) |
| Parametros activos | ~3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | JANG 4-bit mixto (4/6 bits en expertos enrutados, 8 bits en experto compartido, atencion, embeddings y lm_head; 6/8 bits en encoders de vision y audio; BF16 en routers, normas, conv1d, A_log, dt_bias y pila TTS). Promedio 5,372 bits/parametro |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx; tags onnx y mlx), mas drafter DSpark |

## Arquitectura y entrenamiento

El modelo base combina atencion lineal Gated DeltaNet con atencion completa GQA con puertas en una proporcion 3:1 a lo largo de 40 capas, y un bloque MoE con 256 expertos enrutados mediante top-8 mas un experto compartido. Sobre la columna vertebral LLM se acoplan encoders y proyecciones para multiples modalidades: `vpm` y `merger` para vision y video, `apm` (basado en Whisper-Medium) y `audio_projection_layer` para audio, y un stack TTS (`tts` mas `token2wav_causal_vocoder`) para sintesis de voz full-duplex. Ademas se incluye DSpark, un drafter de decodificacion especulativa con `block_size=15` y taps `[3, 11, 19, 27, 35]`.

La cuantizacion de esta ficha, realizada por OsaurusAI, usa alineamiento APFS de 16 KiB y es compatible con prefill INT8 NAX en Apple Silicon (`high_crest_modules = 0`, `weight_crest_p95 = 11.488`). El trunk 8-bit del drafter presenta coseno de peso de 0,99998 frente a BF16. El modelo base upstream no incluye tensores `mtp.*` (`drop_mtp: true`). No se dispone en la informacion proporcionada de detalles del dataset de entrenamiento, numero de tokens, composicion ni si se aplico RLHF/DPO al modelo base.

## Capacidades

- Generacion de texto y razonamiento con multiples modos de pensamiento (non-thinking, short, medium y deep thinking).
- Llamada a herramientas en formato XML (tool calling).
- Vision: imagenes, graficos, tablas y OCR.
- Video: procesamiento de video con el encoder `vpm` y `merger`.
- Audio: entrada de voz con reconocimiento de habla (ASR) y preguntas y respuestas sobre audio en ingles y chino.
- Sintesis de voz full-duplex mediante el stack TTS y el vocoder causal.
- Modo omnimodal conjunto de audio y vision.
- Decodificacion especulativa con DSpark para entradas de texto y vision.
- Control del modo de razonamiento mediante la bandera `enable_thinking` (por defecto `false`; se activa con `enable_thinking=true`).
- Soporte multilingue limitado a ingles y chino.

## Casos de uso

- Asistente local en Mac: ejecucion en Apple Silicon con MLX aprovechando el formato JANG 4-bit (22,48 GiB) y el prefill INT8 NAX para tareas de conversacion y razonamiento sin salida a la nube.
- OCR y extraccion de tablas: descripcion y transcripcion de documentos escaneados, graficos y tablas mediante el encoder de vision cuantizado, con fidelidad de embedding frente a BF16 (coseno 0,99953).
- Atencion al cliente con voz: entrada de audio ASR y salida TTS full-duplex para dialogos por voz en ingles y chino sobre la misma maquina.
- Analisis de video: descripcion y preguntas y respuestas sobre clips de video usando el modo vision/video del modelo.
- Automatizacion con agentes y herramientas: pipelines donde el modelo invoca herramientas en XML; el modo de razonamiento se ajusta segun la tarea para equilibrar latencia y calidad.
- Transcripcion y QA de audio en bilingue: ASR y preguntas sobre grabaciones en ingles y chino con el modelo `apm` (Whisper-Medium) incluido.
- Aceleracion en produccion local: uso de DSpark para generacion de texto y vision con `block_size=15` cuando el modo de audio full-duplex no es necesario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si publica metricas de fidelidad de la cuantizacion frente al maestro BF16 sobre 14.749 posiciones de respuesta held-out y 30 prompts disjuntos:

| Variante | Tamano | KL mediana | KL media | Top-1 | dNLL |
|---|---:|---:|---:|---:|---:|
| JANG_4M | 22,48 GiB | 0,00e+00 | 0,0050 | 98,46% | +0,0034 |
| JANG_4M (sim prefill INT8 NAX) | 22,48 GiB | 1,00e-05 | 0,0061 | 98,24% | +0,0045 |

Desglose por modalidad:

| Modalidad | KL mediana | KL media | Top-1 | dNLL |
|---|---:|---:|---:|---:|
| Texto / razonamiento / codigo / herramientas | 1,00e-05 | 0,0048 | 98,35% | +0,0037 |
| Vision (imagenes, graficos, tablas, OCR) | 0,00e+00 | 0,0059 | 99,15% | +0,0004 |
| Audio (QA de voz y ASR EN/ZH) | 0,00e+00 | 0,0066 | 98,92% | +0,0037 |
| Audio y vision conjuntos | 0,00e+00 | 0,0032 | 99,03% | +0,0149 |

Desglose por modo de razonamiento:

| Modo | KL mediana | KL media | Top-1 | dNLL |
|---|---:|---:|---:|---:|
| Non-thinking (`enable_thinking=false`) | 3,00e-05 | 0,0099 | 97,48% | +0,0064 |
| Short thinking | 0,00e+00 | 0,0037 | 99,07% | +0,0017 |
| Medium thinking | 0,00e+00 | 0,0037 | 98,64% | +0,0032 |
| Deep thinking | 2,00e-05 | 0,0039 | 98,50% | +0,0028 |

Paridad de embeddings de encoders cuantizados frente a BF16: vision coseno 0,99953 (rel-L2 0,02903), audio coseno 0,999907 (rel-L2 0,01363). El drafter DSpark tiene coseno de peso 8-bit frente a BF16 de 0,99998.

## Requisitos de hardware

- VRAM/RAM estimada: el paquete ocupa 22,48 GiB en disco (más 508,1 MiB del drafter); requiere memoria unificada de al menos 24 GB para cargar los pesos en memoria, con margen adicional para el KV cache que dependa de la longitud de contexto (no disponible).
- GPU recomendadas: Apple Silicon con memoria unificada >= 24 GB (orientado a MLX); no se indican GPU NVIDIA compatibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: disenado para Apple Silicon; el prefill INT8 NAX es una optimizacion especifica de esa plataforma.
- Opciones de despliegue: libreria MLX en Osaurus (runtime Osaurus 1.0.26 o superior, con `osaurus.json` y `required_osaurus_version`). No se documentan vLLM, llama.cpp, Ollama ni TGI para esta ficha.
- Latencia y throughput: no disponibles; la decodificacion especulativa con DSpark (`block_size=15`) esta pensada para acelerar texto y vision, no el modo de audio full-duplex.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|---|
| OsaurusAI/MiniCPM-o-5.5-JANG_4M | 35,9B (base) | ~3B | no disponible | texto, vision, video, audio, TTS | apache-2.0 | Hugging Face (0 descargas al empaquetar) |
| openbmb/MiniCPM-o-5_5 | 35,9B | ~3B | no disponible | texto, vision, video, audio, TTS | apache-2.0 | Hugging Face |
| openbmb/MiniCPM-o-5_5-VL-only-DSpark | no disponible | no disponible | no disponible | vision/lenguaje | apache-2.0 | Hugging Face |

El modelo base y la variante VL-only-DSpark se citan explicitamente en la model card como origen de licencia y drafter; no se dispone de datos de rendimiento comparativo de terceros.

## Limitaciones y advertencias

- Idiomas soportados unicamente ingles y chino (en, zh); no se declara soporte de castellano ni de otros idiomas.
- La model card no publica resultados de benchmarks estandar; solo metricas de fidelidad de cuantizacion frente a BF16.
- Riesgo de alucinacion no cuantificado en la informacion proporcionada; aplica a todos los modos, en particular en `enable_thinking=false`.
- Requiere runtime Osaurus 1.0.26 o superior y libreria MLX; no hay instrucciones para otros runtimes.
- El drafter DSpark no soporta el modo de audio full-duplex; solo acelera texto y vision.
- El paquete pesa 22,48 GiB en disco; no cabe en equipos con menos de 24 GB de memoria unificada con margen para KV cache.
- Licencia Apache-2.0 heredada de openbmb/MiniCPM-o-5_5; habria que revisar las condiciones de uso del modelo base upstream para uso comercial.
- Los tags incluyen `onnx`, pero la model card solo documenta la libreria `mlx`; la disponibilidad de pesos ONNX no esta detallada.
- La cuenta de parametros esta marcada como no verificada en los metadatos de Hugging Face; los parametros 35,9B y ~3B activos provienen de la model card y no se han comprobado a partir del tamano de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/OsaurusAI/MiniCPM-o-5.5-JANG_4M
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Modelo relacionado de licencia/drafter: https://huggingface.co/openbmb/MiniCPM-o-5_5-VL-only-DSpark
- Sitio del autor: https://osaurus.ai
