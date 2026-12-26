# Xylolabs/kanana-2-o-1.3b-NVFP4

## Resumen

kanana-2-o-1.3b-NVFP4 es una cuantizacion a 4 bits con el formato NVFP4 (mediante la libreria compressed-tensors) del modelo omnimodal kanana-2-o-1.3b de Kakao. El modelo original comprende texto, imagen y audio y responde siempre en texto, con soporte para coreano e ingles. Esta version, publicada por Xylolabs, ocupa 1.44 GB en un unico shard, frente a los 1.53B parametros del modelo en BF16.

La relevancia de esta cuantizacion radica en que mantiene las 224 proyecciones del decodificador de texto en FP4 con grupo de 16, mientras que los embeddings, el codificador de vision, el codificador de audio y las normalizaciones permanecen en BF16. Segun la model card, la divergencia KL media frente a BF16 es de 0.04998 y la coincidencia top-1 del 88.91% sobre ventanas de 512 tokens, lo que permite desplegar un modelo multimodal completo en hardware de gama media o entornos con VRAM limitada.

El modelo esta pensado para aplicaciones de reconocimiento de voz, traduccion en streaming, comprension de documentos e imagenes y tool calling desde peticiones tanto escritas como habladas. Requiere el plugin de vLLM de Kakao incluido en el propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Omnimodal: LLM decoder-only (kanana-2-1.3b-instruct) + vision encoder tiny + audio encoder tiny |
| Parametros totales | 1.53B (LLM 1.29B, vision encoder 98.7M, audio encoder 122M, proyectores 17.8M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32768 tokens (configurado en el ejemplo de vLLM de la model card) |
| Tipos de cuantizacion | NVFP4 (W4A16, group-16 FP4 en 224 proyecciones del decodificador de texto; embeddings, encoders y normas en BF16) |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | kanana-open-license (license: other) |
| Formato de pesos | safetensors (compressed-tensors), un unico shard de 1.44 GB |

## Arquitectura y entrenamiento

El modelo base kanana-2-o-1.3b combina un LLM tipo transformer decoder-only (kanana-2-1.3b-instruct, 1.29B parametros) con dos codificadores ligeros: un vision encoder tiny de 98.7M parametros acoplado mediante un proyector MLP de patch merger 2x2 (6.8M) y un audio encoder tiny de 122M parametros con proyector 1-D C-Abstractor (11M). El resultado es un modelo any-to-any que acepta texto, imagen y audio de forma conjunta y produce respuestas en texto.

Esta version concreta es una cuantizacion posterior al entrenamiento realizada por Xylolabs. Todas las proyecciones del decodificador de texto (224) se cuantizan a FP4 con grupo de 16, mientras que los modulos de entrada multimodal y las normas se mantienen en BF16. Los pesos se han redondeado unicamente a nivel de pesos (sin escalas de activacion), y las capas que vLLM fusiona comparten una unica escala. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto en coreano e ingles.
- Comprension de imagen y documentos (vision encoder tiny).
- Reconocimiento automatico del habla (ASR), incluyendo transcripcion multi-hablante de hasta 7 hablantes y hasta 20 minutos con etiquetas de hablante y marcas de tiempo.
- Traduccion y transcripcion en streaming entre coreano e ingles, emitiendo texto en bloques cortos para subtitulos o interpretacion en vivo.
- Respuesta a preguntas habladas (spoken QA) y comprension conjunta de audio, imagen y texto en una misma peticion.
- Tool calling (function calling) tanto desde peticiones escritas como habladas, mediante la interfaz estandar `tools` de OpenAI.
- Razonamiento multi-paso para agentes, segun la model card y los tags (`omnimodal`, `any-to-any`).

## Casos de uso

- Atencion al cliente por voz: el modelo transcribe y responde a peticiones habladas en coreano o ingles, con tool calling para acciones como consultar pedidos o modificar reservas; su contexto de 32768 tokens permite mantener conversaciones multi-turno con historial largo.
- Subtitulacion y traduccion en directo: la transcripcion y traduccion en streaming emite texto en bloques cortos mientras llega el audio, adecuado para subtitulos de baja latencia o interpretacion simultanea coreano-ingles.
- Transcripcion de reuniones multi-hablante: el ASR con etiquetas de hablante y marcas de tiempo procesa conversaciones de hasta 7 hablantes y 20 minutos, util para actas y analisis de reuniones.
- Comprension de documentos e imagenes: el vision encoder integrado permite extraer informacion de capturas, facturas o imagenes combinadas con preguntas en texto, por ejemplo en flujos de clasificacion documental.
- Asistentes de accesibilidad: un usuario puede hacer una pregunta hablada sobre una foto o un documento y recibir una respuesta textual.
- Automatizacion con agentes y herramientas: la interfaz `tools` de OpenAI permite integrar el modelo en un orquestador de agentes que invoque APIs desde instrucciones escritas o dictadas por voz.
- Despliegue en entornos con VRAM limitada: al ocupar 1.44 GB en FP4, puede ejecutarse en GPUs de consumo o en nodos tipo DGX Spark, habilitando pruebas locales de un modelo multimodal completo.

## Benchmarks y rendimiento

Datos de la model card, medidos en vLLM sobre NVIDIA DGX Spark y comparados con el modelo en BF16:

| Metrica | Valor |
|---|---|
| Tamano del fichero | 1.44 GB |
| KL WikiText-2 | 0.03920 |
| KL Chat | 0.06786 |
| KL Held-out | 0.04288 |
| KL media | 0.04998 |
| Coincidencia top-1 | 88.91% |
| Respuestas correctas | 6/7 (BF16: 6/7) |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad Held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, DGX Spark | solo pesos | 38.6 | 43.5 |
| BF16, DGX Spark | - | 36.7 | 41.8 |

La model card indica ademas que, si se cuantizan tambien las activaciones a 4 bits, la perplejidad en DGX Spark sube a 49.9 y 51.4 en lugar de 38.6 y 43.5. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (inferencia): el fichero de pesos ocupa 1.44 GB; con cache KV y overhead de ejecucion, se estima holgadamente por debajo de 4 GB en configuraciones tipicas.
- GPU recomendadas: NVIDIA DGX Spark (entorno de referencia de la model card); al soportar NVFP4, se beneficia de GPUs NVIDIA con soporte nativo de FP4 (familia Blackwell y posteriores).
- GPU de consumo: el tamano de 1.44 GB permite teoricamente ejecutarlo en GPUs consumer con VRAM suficiente, pero el formato NVFP4 puede requerir hardware o kernel con soporte especifico; no confirmado en la informacion disponible.
- Despliegue: vLLM 0.34.0 con el plugin de Kakao incluido en la carpeta `vllm/` del repositorio; tambien etiquetado para SGLang. No se menciona soporte de llama.cpp ni Ollama.
- Latencia y throughput: no disponibles; la model card menciona emision en bloques cortos para streaming de baja latencia, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| kanana-2-o-1.3b-NVFP4 (este) | 1.53B | 32768 | kanana-open-license | NVFP4 compressed-tensors | Multimodal texto/imagen/audio, ko/en |
| kakaocorp/kanana-2-o-1.3b (BF16) | 1.53B | 32768 (configurado) | kanana-open-license | safetensors BF16 | Modelo base sin cuantizar, mayor precision y mayor tamano |
| kakaocorp/kanana-2-1.3b-instruct | 1.29B | no disponible | no disponible | safetensors | Solo LLM de texto, sin encoders de vision ni audio |

No se dispone de datos de otros modelos multimodales comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo admite coreano e ingles; no se garantiza rendimiento en otros idiomas.
- La cuantizacion introduce degradacion medible: KL media de 0.04998, top-1 del 88.91% y perplejidad de 38.6 frente a 36.7 en BF16; en aplicaciones sensibles a la precision conviene validar frente al modelo BF16.
- Si se cuantizan tambien las activaciones a 4 bits, la perplejidad empeora significativamente (49.9 y 51.4).
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones especificas de fidelidad en la informacion disponible.
- La licencia kanana-open-license es una licencia "other" con condiciones propias; es necesario revisar LICENSE y NOTICE antes de cualquier uso comercial.
- Requiere codigo personalizado (`trust-remote-code`) y el plugin de vLLM de Kakao; el despliegue con otras herramientas (llama.cpp, Ollama, TGI) no esta documentado.
- El soporte de NVFP4 depende del hardware y del stack de vLLM indicado (vLLM 0.34.0); en GPUs sin soporte de FP4 podria no ejecutarse o hacerlo con menor eficiencia.
- El contexto de 32768 tokens se indica como configuracion del ejemplo de vLLM; no se especifica la longitud de contexto nativa del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-NVFP4
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- LLM base: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Vision encoder: https://huggingface.co/kakaocorp/kanana-2-vision-encoder-tiny
- Audio encoder: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny
- Blog de Kakao: https://tech.kakao.com/posts/853
- Repositorio del metodo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-NVFP4/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-NVFP4/blob/main/accuracy-by-size.csv
- Paper 1 (arXiv:2605.27984): https://arxiv.org/abs/2605.27984
- Paper 2 (arXiv:2604.19782): https://arxiv.org/abs/2604.19782
