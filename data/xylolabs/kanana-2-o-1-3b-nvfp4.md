# Xylolabs/kanana-2-o-1.3b-NVFP4

## Resumen

kanana-2-o-1.3b-NVFP4 es una cuantizacion NVFP4 del modelo omnimodal kakaocorp/kanana-2-o-1.3b, publicada por Xylolabs. El modelo base, desarrollado por Kakao, es un modelo any-to-any que entiende texto, imagen y audio, y responde en texto, con aproximadamente 1.530 millones de parametros totales (incluyendo codificadores de vision y audio). Esta pensado para coreano e ingles y cubre chat general, comprension de imagenes y documentos, reconocimiento de voz con transcripcion multi-hablante, respuesta a preguntas habladas y tool calling a partir de peticiones escritas o dictadas.

La relevancia de esta version concreta es la compresion: Xylolabs aplica cuantizacion NVFP4 (FP4 E2M1 con escalas de bloque group-16 FP8 E4M3 y escalas globales FP32) sobre las 224 proyecciones lineales del decodificador de texto, manteniendo en BF16 los codificadores de vision y audio, los embeddings atados, las capas de normalizacion y el codigo de modelado original. El resultado es un unico shard de 1,44 GB que conserva la capacidad omnimodal completa y puede ejecutarse en GPU Blackwell con tensor cores FP4 nativos (W4A4) o en Hopper/Ada/Ampere (W4A16).

El modelo base se construye sobre el LLM kanana-2-1.3b-instruct de Kakao, al que se anaden el codificador de vision kanana-2-vision-encoder-tiny y el codificador de audio kanana-2-audio-encoder-tiny. Esta ficha describe la version cuantizada, senalando cuando un dato proviene del modelo base y cuando es especifico de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLM decoder + codificador de vision + codificador de audio), cuantizacion compressed-tensors NVFP4 |
| Parametros totales | 1.530.024.320 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, escalas de bloque group-16 FP8 E4M3, escalas globales FP32); W4A4 y W4A16; BF16 en embeddings, codificadores y normas |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Kanana Open License Agreement (license: other) |
| Formato de pesos | safetensors (un unico shard, 1,44 GB), compressed-tensors |
| Libreria | transformers (custom_code), plugin vLLM incluido, soporte SGLang |
| Tamano del repo | 1,4 GB |
| Modelo base | kakaocorp/kanana-2-o-1.3b (commit 5112669c1f03) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal compuesto por un decodificador de texto de 32 capas (derivado de kanana-2-1.3b-instruct) mas dos codificadores: kanana-2-vision-encoder-tiny y kanana-2-audio-encoder-tiny. La cuantizacion de Xylolabs afecta a las 224 proyecciones lineales del decodificador de texto (32 capas x 7 proyecciones), calibradas con Full-Hessian Group-16 Block-OBS, GPTQ intra-bloque E2M1, refit de escalas FP8 E4M3 y descenso de coordenadas con complemento de Schur sobre un corpus bilingue coreano/ingles/codigo de 192x1024 tokens. Los embeddings atados (embed_tokens/lm_head), el codificador de vision (model.visual), el codificador de audio (model.audio_tower), las RMSNorms y el codigo Python original se mantienen en BF16 sin modificar.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada. La model card cita dos articulos en arXiv (2605.27984 y 2604.19782) como referencias, pero no se detalla su contenido.

## Capacidades

- Generacion de texto y chat general en coreano e ingles.
- Comprension de imagenes y documentos (a traves del codificador de vision, mantenido en BF16).
- Reconocimiento de voz, incluida transcripcion multi-hablante (codificador de audio en BF16).
- Respuesta a preguntas habladas (spoken question answering).
- Tool calling / function calling a partir de peticiones escritas o dictadas.
- Procesamiento any-to-any con salida en texto (entrada texto, imagen y audio).
- Capacidad omnimodal completa preservada tras la cuantizacion (los smoke tests de imagen y audio pasan con cosenos de caracteristicas de 0,999997 y 1,000000 frente a BF16).

## Casos de uso

- Asistente de voz para atencion al cliente: el modelo recibe audio del usuario, lo transcribe con el codificador de audio y responde en texto, lo que permite integrarlo en sistemas de soporte telefonico o de mensajeria con entrada de voz.
- Transcripcion de reuniones multi-hablante: el reconocimiento de voz con soporte multi-speaker permite generar actas o resumenes a partir de audio, manteniendo el codificador de audio sin cuantizar para no degradar la calidad de transcripcion.
- Comprension de documentos escaneados: al procesar imagenes de documentos, el modelo puede extraer y responder preguntas sobre su contenido, util para digitalizacion y busqueda en archivos.
- Tool calling en asistentes de productividad: a partir de una peticion escrita o dictada, el modelo emite llamadas a funciones tipadas, lo que facilita la integracion en flujos de automatizacion (calendario, correo, consultas a APIs).
- Despliegue en hardware de gama media: con 1,44 GB de pesos y requisitos de 4 GB o mas de VRAM, el modelo cabe en GPU consumer y en entornos con recursos limitados, lo que lo hace adecuado para prototipos y servicios de borde.
- Servicio de inferencia de alto rendimiento: sobre GPU Blackwell con W4A4 y tensor cores FP4, o sobre Hopper/Ada con W4A16, se puede servir con vLLM o SGLang para aplicaciones de chat multimodal de baja latencia.
- Aplicaciones bilingues coreano/ingles: adecuado para productos dirigidos al mercado coreano que necesiten interaccion multimodal en ambos idiomas.

## Benchmarks y rendimiento

La model card de la cuantizacion reporta metricas de fidelidad frente a la referencia BF16 (KL y top-1) sobre WikiText-2 (80x512), Chat (33x512) y un conjunto held-out bilingue coreano/ingles/codigo (39x512). El control de auto-KL es 0,000000 con 100,00% de top-1 y 6/7 respuestas correctas.

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 1,44 GB | 0,032948 | 90,29% | 0,038910 | 91,40% | 0,036432 | 90,36% | 6/7 |
| Xylolabs NVFP4 (W4A4) | 1,44 GB | 0,230693 | 76,44% | 0,198776 | 79,85% | 0,213091 | 77,76% | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; la model card remite a BENCHMARKS.md para la comparacion completa frente a la cuantizacion oficial w4a16 de Kakao, NVFP4 RTN y Q4_K_M.

## Requisitos de hardware

- VRAM estimada: 4 GB o mas segun la model card, suficiente para el unico shard de 1,44 GB mas overhead de inferencia.
- GPU recomendadas: Blackwell (RTX 50xx, B100/B200) para W4A4 con tensor cores FP4 nativos; Hopper (H100) y Ada/Ampere (RTX 40xx, A100) para W4A16.
- Cabe en GPU consumer: si, en tarjetas con al menos 4 GB de VRAM.
- Opciones de despliegue: vLLM (con el plugin incluido en el repositorio), SGLang con soporte compressed-tensors NVFP4, y transformers con custom_code.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-o-1.3b-NVFP4 (este) | 1,53 B | no disponible | texto, imagen, audio (salida texto) | Kanana Open License | Hugging Face |
| kakaocorp/kanana-2-o-1.3b (BF16) | 1,53 B | no disponible | texto, imagen, audio (salida texto) | Kanana Open License | Hugging Face |
| kakaocorp/kanana-2-1.3b-instruct | no disponible | no disponible | texto | no disponible | Hugging Face |

La comparacion con alternativas de otros fabricantes no esta disponible en la informacion proporcionada. Frente al modelo base BF16, la version NVFP4 reduce el peso a 1,44 GB con una perdida medida de fidelidad (KL de 0,03 en W4A16 y 0,23 en W4A4 sobre WikiText-2).

## Limitaciones y advertencias

- La cuantizacion W4A4 degrada notablemente la fidelidad: top-1 de 76,44% en WikiText-2 y KL de 0,23, frente a 90,29% y 0,03 en W4A16. Para produccion conviene evaluar W4A16 salvo que se priorice el rendimiento FP4.
- Solo se soportan coreano e ingles; no hay soporte declarado para otros idiomas.
- La longitud de contexto no se especifica en la informacion disponible, lo que impide planificar cargas de contexto largo.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan evaluaciones de veracidad.
- Sesgos conocidos: no documentados en la informacion disponible.
- La licencia Kanana Open License Agreement impone condiciones propias; debe revisarse el archivo LICENSE antes de un uso comercial.
- Requiere confiar en codigo remoto (--trust-remote-code) y en el plugin vLLM incluido, lo que anade superficie de riesgo en el despliegue.
- La cuantizacion se calibro sobre un corpus limitado (192x1024 tokens); el comportamiento en dominios muy alejados de coreano, ingles y codigo puede degradarse mas de lo medido.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-NVFP4
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- LLM subyacente: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Codificador de vision: https://huggingface.co/kakaocorp/kanana-2-vision-encoder-tiny
- Codificador de audio: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny
- Blog de Kakao sobre kanana-2-o-1.3b: https://tech.kakao.com/posts/853
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Articulo arXiv 2605.27984: https://arxiv.org/abs/2605.27984
- Articulo arXiv 2604.19782: https://arxiv.org/abs/2604.19782
