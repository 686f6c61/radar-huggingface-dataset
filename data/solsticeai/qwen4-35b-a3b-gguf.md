# SolsticeAI/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal desarrollado por el equipo Qwen (Alibaba), publicado bajo licencia Apache 2.0. Se trata de un transformer híbrido de tipo Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que lo sitúa en la categoria de modelos de alta eficiencia computacional. Incorpora una tabla de embeddings n-gram por capa de unos 20.000 millones de parámetros (denominada "engram"), una cabeza de prediccion multi-token (MTP) de una capa y capacidades nativas de vision, todo ello con una ventana de contexto nativa de 1.048.576 tokens.

La ficha que nos ocupa, SolsticeAI/Qwen4-35B-A3B-GGUF, es una suite de cuantizaciones GGUF del modelo base, producida por SolsticeAI. Incluye 27 conjuntos de pesos (BF16 mas 26 cuantizaciones: 10 del estilo Unsloth-Dynamic, 10 K-quants estandar y 6 I-quants), todos ellos divididos en dos shards donde el segundo contiene unicamente la tabla n-gram y puede residir en RAM de CPU. La suite incorpora MTP en cada fichero para decodificacion especulativa sin modelo borrador separado y publica una receta de cuantizacion abierta y reproducible.

La relevancia actual de esta ficha reside en que permite ejecutar un modelo MoE multimodal de 35B con contexto de 1M tokens en hardware de consumo, gracias a la combinacion de pocos parametros activos, cuantizacion agresiva y la posibilidad de descargar la tabla engram a CPU. La arquitectura `qwen4exp` es soportada de forma nativa por llama.cpp desde la build b12969.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4exp, transformer hibrido MoE (40 capas) |
| Parametros totales | 56.376.690.560 (35B base + 20B engram + 2B MTP) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1.048.576 tokens (1M, nativo) |
| Tipos de cuantizacion | BF16, 10 UD (Unsloth-Dynamic), 10 K-quants, 6 I-quants (27 conjuntos) |
| Idiomas soportados | en, zh (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards por fichero) + mmproj BF16/F16 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE hibrido de 40 capas con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. La innovacion estructural mas destacable es la tabla de embeddings n-gram por capa ("engram", `per_layer_token_embd`) de unos 20.000 millones de parametros, que se suma a los 35B del modelo y a una cabeza MTP de 1 capa (~2B). Esta cabeza MTP permite decodificacion especulativa integrada en el propio modelo, sin necesidad de un modelo borrador externo. El modelo es multimodal nativo, con soporte de vision a traves de un proyector `mmproj` en BF16 o F16.

En cuanto al entrenamiento del modelo base, la informacion disponible no detalla el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La ficha de SolsticeAI se centra en el proceso de cuantizacion: emplea una imatrix propia (bartowski-v6, plantilla de chat Qwen4, chunks de 544x512 tokens, MTP incluido via `--nextn`) para Q4_K_M y cuantizaciones inferiores, asi como para todas las I-quants, mientras que Q5_K_S, Q5_K_M, Q6_K y Q8_0 son stock sin imatrix. Los ficheros UD siguen la receta Dynamic de Unsloth con sus mapas tensoriales. La receta completa, corpus de calibracion, matrices de importancia y comandos exactos se publican en el directorio `reproduce/` del repositorio.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Comprension de imagenes (image-text-to-text) mediante proyector mmproj; marcada como no verificada por el autor.
- Contexto nativo de 1M tokens para documentos largos y conversaciones extensas.
- Decodificacion especulativa integrada via MTP (`--spec-type draft-mtp --spec-draft-n-max 3`).
- Soporte multilingue limitado a ingles y chino segun la model card.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidad de ejecucion en llama.cpp desde la build b12969.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos: con 1M tokens de contexto nativo, el modelo puede procesar libros completos, expedientes o bases de codigo en una sola pasada sin troceado, lo que simplifica pipelines de resumen y extraccion.
- Asistente conversacional bilingue ingles-chino: adecuado para atencion al cliente o soporte tecnico en entornos donde se requieran ambos idiomas, con conversaciones multi-turno largas.
- Inferencia en hardware de consumo: gracias a los ~3B parametros activos y a la separacion en dos shards (con la tabla engram en CPU), puede desplegarse en equipos con GPU de gama alta consumer, reduciendo costes frente a modelos densos equivalentes.
- Procesamiento de imagenes y texto combinados: el proyector mmproj permite tareas de descripcion de imagenes o extraccion de informacion de capturas y documentos escaneados, aunque el autor advierte que la vision no esta verificada.
- Generacion asistida con baja latencia: la cabeza MTP integrada permite decodificacion especulativa sin modelo borrador, util en servicios interactivos donde la latencia por token es critica.
- Despliegue en servidores sin GPU dedicada para la tabla engram: al poder alojar el shard 2 en RAM (`-ot per_layer_token_embd=CPU`), es viable en configuraciones con VRAM limitada pero RAM abundante.
- Investigacion y auditoria de cuantizacion: la receta abierta y las mediciones de PPL/KLD publicadas permiten reproducir y comparar estrategias de cuantizacion en modelos MoE multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card unicamente referencia mediciones de perplejidad (PPL) y divergencia KL (KLD) de las cuantizaciones frente al BF16, publicadas en el directorio `reproduce/`, pero no se incluyen los valores numericos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; depende de la cuantizacion. El repositorio completo ocupa 865,2 GB, pero cada cuantizacion individual es mucho menor. La tabla engram (shard 2) puede descargarse a RAM de CPU, reduciendo la VRAM necesaria.
- GPU recomendadas: no especificadas en la informacion disponible. Por el tamano (~3B activos) y el soporte de llama.cpp, es plausible su ejecucion en GPUs consumer de gama alta, pero no se confirma.
- Cabe en GPU consumer: probable segun el diseno de dos shards y los parametros activos, pero no se aportan cifras concretas.
- Opciones de despliegue: llama.cpp (build b12969 o superior; probado con b12973), `llama-server`, `llama-mtmd-cli` para vision. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. La decodificacion especulativa via MTP puede mejorar el throughput, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B + 20B engram | ~3B | 1M | Apache 2.0 | safetensors |
| SolsticeAI/Qwen4-35B-A3B-GGUF | 56,4B totales | ~3B | 1M | Apache 2.0 | GGUF |
| ggml-org/Qwen4-35B-A3B-GGUF | no disponible | ~3B | 1M | Apache 2.0 | GGUF (MTP como sidecar) |
| Unsloth (cuantizaciones Qwen4) | no disponible | ~3B | 1M | Apache 2.0 | GGUF (receta Dynamic) |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de rendimiento de alternativas de otros desarrolladores en la informacion proporcionada. La diferencia principal entre las suites GGUF es el tratamiento del MTP (integrado en SolsticeAI, sidecar en ggml-org) y la politica de imatrix.

## Limitaciones y advertencias

- Vision no verificada: la prueba automatica de vision (`llama-mtmd-cli`) devolvio un error no diagnosticado; el autor recomienda tratar la vision como no validada.
- Idiomas limitados: solo ingles y chino segun la model card; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplicable el riesgo habitual de los modelos generativos.
- Sesgos: no documentados en la informacion proporcionada.
- Requiere llama.cpp b12969 o superior; versiones anteriores no soportan la arquitectura `qwen4exp`.
- El repositorio completo ocupa 865,2 GB; conviene descargar unicamente la cuantizacion necesaria.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben verificarse en su propia ficha.
- Las mediciones de PPL/KLD de las cuantizaciones no se incluyen numericamente en la informacion disponible; deben consultarse en `reproduce/`.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su uso en pipelines agenticos sin validacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta de cuantizacion: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-GGUF/tree/main/reproduce
- Problemas conocidos: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-GGUF/blob/main/reproduce/results/known_issues.md
- PR de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
- Suite GGUF de ggml-org: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Web de SolsticeAI: https://solsticeai.ml
- X: https://x.com/TheSolsticeAI
- Discord: https://discord.gg/rhE9zdKyE4
- GitHub: https://github.com/Solstice-Labs
