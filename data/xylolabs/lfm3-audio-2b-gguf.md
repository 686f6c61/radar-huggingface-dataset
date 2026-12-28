# Xylolabs/LFM3-Audio-2B-GGUF

## Resumen

LFM3-Audio-2B-GGUF es la version cuantizada en formato GGUF del modelo multimodal any-to-any LiquidAI/LFM3-Audio-2B, publicada por Xylolabs. El modelo base, desarrollado por Liquid AI, procesa y genera tanto audio como texto en una unica arquitectura conversacional, con aproximadamente 1.729 millones de parametros en sus pesos completos. Esta variante GGUF esta pensada para ejecucion local con llama.cpp y llama-mtmd-cli, lo que permite desplegar un modelo de audio y texto en GPU de consumo.

La relevancia de esta version reside en la cuantizacion con imatrix: Xylolabs publica varias profundidades de cuantizacion (desde Q8_0 hasta Q3_K_M) con metricas de divergencia KL frente a BF16 sobre WikiText-2, chat y texto reservado, de modo que el usuario puede elegir el compromiso entre tamano y fidelidad con datos medidos. La variante Q8_0 (1,85 GB) cabe en una GPU de 8 GB con 32K de contexto. El modelo se distribuye bajo la licencia LFM Open License v1.0 y requiere un proyector de audio separado (mmproj-LFM3-Audio-2B-Q8_0.gguf, 0,30 GB).

El repo acumula 1628 descargas desde su creacion el 20 de diciembre de 2026. La model card advierte de un comportamiento concreto: en conversaciones solo de texto algunas respuestas, sobre todo traducciones, se alargan hasta el limite de tokens, por lo que recomienda fijar `-n` o emplear la variante LFM3-Omni-2B-GGUF para texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal any-to-any de audio y texto; arquitectura interna del base no detallada en la informacion) |
| Parametros totales | 1.728.801.600 (metadatos del Hub, pesos completos) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (referencia de la model card: Q8_0 cabe en 8 GB con 32K de contexto) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M (imatrix) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF (proyector de audio mmproj-Q8_0 en GGUF) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de bloque, atencion, composicion del entrenamiento o uso de RLHF/DPO). Se sabe que es un modelo any-to-any que combina un modelo de lenguaje de aproximadamente 2B parametros con un proyector de audio, y que la inferencia multimodal se realiza mediante llama.cpp y el binario llama-mtmd-cli con la opcion `--audio`.

El valor tecnico anadido de esta publicacion es la cuantizacion: los pesos GGUF se generaron con imatrix y se midieron contra BF16 con llama.cpp (b13270, `-ngl 99`) sobre tres conjuntos (WikiText-2, chat y texto reservado), reportando divergencia KL media y porcentaje de acuerdo Top-1. Los resultados muestran que Q8_0 preserva el 97,91 % de acuerdo Top-1 (KL media 0,00161) y Q4_K_M cae al 92,66 % (KL media 0,02327); por debajo de 4,5 bpw (IQ4_XS y Q3_K_M) la degradacion se acentua claramente, con KL media de 0,03454 y 0,08838 respectivamente.

## Capacidades

- Generacion de texto conversacional y procesamiento de audio en entrada y salida (pipeline any-to-any), incluyendo transcripcion de audio (ejemplo oficial: `llama-mtmd-cli -hf Xylolabs/LFM3-Audio-2B-GGUF:Q4_K_M --audio test-2.mp3 -p "Transcribe this audio."`).
- Razonamiento y generacion de texto en modo chat; la model card menciona traduccion como caso de uso observado.
- Soporte de cuantizacion en multiples niveles para ajuste a memoria disponible.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades de tool calling, agentes, vision, thinking mode o audio generativo (texto a audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Transcripcion local de audio: cargar el GGUF con el proyector mmproj y pasar ficheros de audio a llama-mtmd-cli para obtener transcripciones sin salida a red, aprovechando que Q8_0 cabe en una GPU de 8 GB.
- Asistentes de voz en el borde: integrar el modelo en aplicaciones de escritorio o dispositivos con GPU de gama media (8-12 GB) para conversaciones de audio con contexto de hasta 32K tokens.
- Procesamiento por lotes de grabaciones: con Q4_K_M (1,19 GB) se pueden procesar muchos ficheros de audio por instancia en GPUs economicas o incluso en CPU mediante llama.cpp, aceptando un acuerdo Top-1 del 92,66 %.
- Traduccion y resumen de contenido hablado: el modelo base esta orientado a conversacion y la model card cita traducciones entre las tareas que aparecen en chats de texto; conviene fijar `-n` para evitar respuestas que se alargan hasta el limite.
- Prototipado rapido de pipelines any-to-any: usar el repo como referencia reproducible (imatrix, metricas KL publicadas) para evaluar el impacto de cada cuantizacion antes de decidir el despliegue.
- Integracion en aplicaciones existentes via llama.cpp: al estar en GGUF y ser compatible con endpoints, se puede servir con un servidor llama.cpp y consumir desde clientes HTTP sin infraestructura adicional.

## Benchmarks y rendimiento

Metricas de fidelidad de cuantizacion publicadas en la model card (llama.cpp b13270, `-ngl 99`, frente a BF16):

| Cuantizacion | Fichero | Tamano | KL WikiText-2 | KL Chat | KL Held-out | KL media | Top-1 |
|---|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | LFM3-Audio-2B-Q8_0.gguf | 1,85 GB | 0,00163 | 0,00153 | 0,00168 | 0,00161 | 97,91 % |
| Q6_K | LFM3-Audio-2B-Q6_K.gguf | 1,43 GB | 0,00604 | 0,00460 | 0,00781 | 0,00615 | 96,15 % |
| Q5_K_S | LFM3-Audio-2B-Q5_K_S.gguf | 1,28 GB | 0,00992 | 0,00956 | 0,01168 | 0,01039 | 95,22 % |
| Q4_K_M | LFM3-Audio-2B-Q4_K_M.gguf | 1,19 GB | 0,02215 | 0,02151 | 0,02614 | 0,02327 | 92,66 % |
| Q4_K_S | LFM3-Audio-2B-Q4_K_S.gguf | 1,12 GB | 0,02721 | 0,02518 | 0,03097 | 0,02779 | 92,07 % |
| IQ4_XS | LFM3-Audio-2B-IQ4_XS.gguf | 1,07 GB | 0,03515 | 0,02970 | 0,03877 | 0,03454 | 90,88 % |
| Q3_K_M | LFM3-Audio-2B-Q3_K_M.gguf | 0,97 GB | 0,08524 | 0,07423 | 0,10566 | 0,08838 | 86,16 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, WER de transcripcion, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q8_0 (1,85 GB de pesos) + proyector de audio (0,30 GB) cabe en una GPU de 8 GB con contexto de 32K, segun la model card; Q4_K_M (1,19 GB) y cuantizaciones inferiores dejan mas margen para contexto y KV cache.
- GPU recomendadas: no disponibles en la informacion; la referencia oficial es una GPU de 8 GB para Q8_0 con 32K de contexto. La cuantizacion imatrix y el uso documentado con llama-mtmd-cli (`-ngl 99`) indican ejecucion en GPU de consumo, aunque no se nombran modelos concretos.
- Cabe en GPU de consumo: si, al menos en GPUs de 8 GB con Q8_0 a 32K de contexto.
- Opciones de despliegue: llama.cpp (binario llama-mtmd-cli para audio, servidor llama.cpp para endpoints compatibles); Ollama, vLLM o TGI no estan mencionados en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/LFM3-Audio-2B-GGUF | ~1,73 B | 32K (referencia en Q8_0) | GGUF cuantizado (imatrix) | LFM Open License v1.0 | Variante cuantizada de LiquidAI/LFM3-Audio-2B, any-to-any con audio |
| Xylolabs/LFM3-Omni-2B-GGUF | no disponible | no disponible | GGUF | no disponible | Recomendado por la model card para chats solo de texto |
| LiquidAI/LFM3-Audio-2B | ~1,73 B | no disponible | pesos completos (BF16) | LFM Open License v1.0 | Modelo base upstream; referencia de calidad para las metricas KL |
| LiquidAI/LFM3-1.7B | no disponible | no disponible | no disponible | no disponible | Mencionado solo mediante enlace en la model card; no hay datos comparativos |

No hay datos de rendimiento en tareas para comparar con modelos de terceros; la unica comparacion cuantitativa disponible es frente a BF16 del propio modelo base.

## Limitaciones y advertencias

- En chats solo de texto, algunas respuestas (especialmente traducciones) continuan hasta agotar el limite de tokens; la model card recomienda fijar `-n` o usar LFM3-Omni-2B-GGUF para texto.
- Las cuantizaciones por debajo de 4,5 bpw (IQ4_XS y Q3_K_M) presentan degradacion notable: 90,88 % y 86,16 % de acuerdo Top-1 frente a BF16.
- La licencia LFM Open License v1.0 es "other" (no estandar OSI); es necesario revisar sus terminos antes de uso comercial.
- No se detallan sesgos conocidos, idiomas soportados ni riesgo de alucinacion en la informacion proporcionada.
- El modelo requiere el proyector de audio separado (mmproj-LFM3-Audio-2B-Q8_0.gguf, 0,30 GB); sin el, las capacidades de audio no estan disponibles.
- El repositorio ocupa 9,2 GB en total, por lo que conviene descargar solo la cuantizacion elegida y el proyector.
- No hay metricas de calidad en tareas (transcripcion, traduccion, etc.) publicadas en la informacion: las metricas KL miden fidelidad respecto a BF16, no capacidad absoluta.
- Es una cuantizacion de terceros (Xylolabs) sobre el modelo de Liquid AI; conviene validar el comportamiento frente al BF16 en el caso de uso concreto.

## Enlaces

- [Hugging Face: Xylolabs/LFM3-Audio-2B-GGUF](https://huggingface.co/Xylolabs/LFM3-Audio-2B-GGUF)
- [Modelo base: LiquidAI/LFM3-Audio-2B](https://huggingface.co/LiquidAI/LFM3-Audio-2B)
- [Variante para texto: Xylolabs/LFM3-Omni-2B-GGUF](https://huggingface.co/Xylolabs/LFM3-Omni-2B-GGUF)
- [Guia del Model Zoo de Xylolabs](https://modelzoo.xylolabs.com/m/lfm3-audio-2b-gguf/)
- [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)
- [Repositorio tensix-bfp-gptq de Xylolabs](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [Documentacion de Liquid AI](https://docs.liquid.ai/lfm/getting-started/welcome)
- [Playground de Liquid AI](https://playground.liquid.ai/talk)
- [Consola de Liquid AI](https://console.liquid.ai/dashboard)
- [Paper referenciado en los tags: arXiv:2612.00514](https://arxiv.org/abs/2612.00514)
- Ficheros de metricas en el repo: BENCHMARKS.md, accuracy-by-size.csv (referenciados en la model card)
- Mencion adicional: [LiquidAI/LFM3-1.7B](https://huggingface.co/LiquidAI/LFM3-1.7B)
