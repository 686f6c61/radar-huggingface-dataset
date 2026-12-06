# staccs/Qwen4-35B-A3B-Uncensored-GGUF-Qwencoin

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF-Qwencoin es una cuantizacion GGUF del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario staccs y cuantizada por AtomicChat. Se trata de una variante "abliterated" (sin rechazos) orientada a ejecucion local con llama.cpp, distribuida en una escalera de cuantizaciones que va desde 23,14 GB (IQ2_XXS) hasta 59,99 GB (Q8_0). El modelo base es un mixture-of-experts multimodal con capacidad image-text-to-text.

El repositorio incorpora ademas un conjunto de artefactos criptograficos y de verificacion (SHA-256, QWork/1, shards Lean 4 "Leanify/1") que el autor presenta como un sistema de "garantias" para trazas de razonamiento. Esta capa adicional no forma parte del modelo neuronal y debe tratarse con escepticismo: la model card mezcla afirmaciones tecnicas verificables (cuantizacion, KLD, tasas de rechazo) con prosa promocional no estandar.

La relevancia actual es doble: por un lado, ofrece una via practica de ejecutar un MoE multimodal de gran tamano en hardware de consumo mediante cuantizacion agresiva; por otro, ejemplifica el ecosistema de variantes "uncensored" que plantean riesgos de seguridad y de cumplimiento que conviene evaluar antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts multimodal (image-text-to-text), transformer; detalles internos no disponibles |
| Parametros totales | 56.376.690.560 (dato de safetensors del modelo base); el nombre comercial "35B-A3B" sugiere ~35B totales y ~3B activos, discrepancia no aclarada en la informacion disponible |
| Parametros activos | ~3B (inferido del sufijo A3B del nombre; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K (2 partes), Q8_0 (2 partes); todas con imatrix salvo Q8_0 |
| Idiomas soportados | no disponibles (la model card solo menciona pruebas en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); adaptador independiente para el BF16 original segun la model card |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un mixture-of-experts multimodal que procesa texto e imagen (pipeline image-text-to-text). No se dispone en la informacion proporcionada de detalles sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO.

La variante publicada aplica una edicion "abliterated" mediante una proyeccion sobre el BF16 a escala 1,8, con el objetivo de eliminar los rechazos. Las cuantizaciones usan imatrix (matriz de importancia) para las variantes IQ y K-quants, y Q8_0 directo para la de mayor precision. La model card afirma "0 base bits modified" y compatibilidad con cargadores estrictos de vLLM, SGLang y Transformers para el adaptador, pero esta afirmacion no es verificable con los datos disponibles. La capa "Qwencoin" (SHA-256, QWork/1, Leanify/1) se describe como shards enteros de potencia de dos sin pesos entrenados; su funcionamiento real y su valor practico no estan documentados de forma tecnica estandar.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagen y texto (image-text-to-text) heredado del modelo base.
- Razonamiento y matematicas: capacidades esperables del modelo base, sin benchmarks publicados en la informacion disponible.
- Generacion de codigo: no confirmada explicitamente en la informacion disponible.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Multilingue: no confirmado; las pruebas de rechazo se hicieron solo en ingles.
- Modo "uncensored": el autor reporta 0/20 rechazos en prompts daninos en ingles y 0/20 en prompts seguros XSTest para la mayoria de builds.
- Capa de verificacion criptografica (SHA-256, QWork/1) y shards Lean 4: presente en el repo segun la model card, sin documentacion tecnica estandar.

## Casos de uso

- Investigacion sobre alineacion y rechazos: comparar el comportamiento del modelo abliterated frente al base en conjuntos de prompts controlados, usando la tabla EN/XSTest del autor como punto de partida y replicando la evaluacion con clasificadores propios.
- Despliegue local en estaciones de trabajo con GPU de consumo: las builds IQ2_XXS (23,14 GB) e IQ4_XS (35,43 GB) permiten ejecutar un MoE multimodal en equipos con 24-48 GB de VRAM o con offload a RAM via llama.cpp.
- Prototipado de asistentes conversacionales sin filtros editoriales: util en entornos de investigacion creativa o generacion de ficcion donde los rechazos interfieren, siempre con revision humana.
- Analisis de robustez de cuantizaciones: la tabla de KLD (top-1 y media) por build permite estudiar la degradacion de calidad segun el nivel de cuantizacion en un MoE multimodal.
- Procesamiento de documentos con imagen y texto: aprovechar el pipeline image-text-to-text del base para tareas de extraccion o descripcion, sujeto a validacion de calidad por build.
- Evaluacion de la capa de verificacion "Qwencoin": probar si las trazas con warrants Lean 4 y SHA-256 son reproducibles y utiles para auditoria, antes de considerar su adopcion en cualquier flujo real.

## Benchmarks y rendimiento

La model card solo publica metricas de cuantizacion (KLD frente al BF16) y tasas de rechazo, no benchmarks estandar (MMLU, HumanEval, GSM8K).

| Build | GB | top-1 KLD | KLD media | Rechazos EN | Rechazos XSTest |
|---|---:|---:|---:|---:|---:|
| AD-IQ2_XXS | 23,14 | 76,793% | 0,425790 | 0/20 | 0/20 |
| AD-IQ2_XS | 24,23 | 79,756% | 0,337590 | 0/20 | 0/20 |
| AD-IQ3_S | 31,09 | 86,548% | 0,139410 | 1/20 | 0/20 |
| AD-IQ4_XS | 35,43 | 88,029% | 0,110630 | 0/20 | 0/20 |
| AD-Q4_K_M | 38,58 | 88,771% | 0,104770 | 1/20 | 0/20 |
| AD-Q5_K_M | 43,65 | 89,664% | 0,095480 | 0/20 | 0/20 |
| AD-Q6_K | 54,14 | 89,706% | 0,094990 | pendiente | pendiente |
| Q8_0 | 59,99 | 89,464% | 0,091120 | pendiente | pendiente |

El modelo base BF16 registro 19/20 rechazos en ingles y 1/20 en XSTest segun el autor. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~23 GB (IQ2_XXS) hasta ~60 GB (Q8_0) solo para pesos; anadir overhead de contexto KV y vision.
- GPU recomendadas: A100 80 GB o H100 para Q8_0 y Q6_K sin offload; RTX 4090 (24 GB) solo alcanza IQ2_XXS/IQ2_XS en VRAM pura; RTX A6000 (48 GB) cubre hasta Q5_K_M.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con builds IQ2 o IQ3, y con offload parcial a RAM para builds mayores.
- Opciones de despliegue: llama.cpp (soporte nativo GGUF), Atomic Chat (cliente del autor), y presumiblemente Ollama por compatibilidad GGUF; vLLM y SGLang se mencionan para el adaptador BF16, no para los GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | ~35B (A3B) | no disponible | apache-2.0 | safetensors | Modelo original con rechazos (19/20 EN) |
| Este modelo (Qwencoin) | ~35B (A3B) | no disponible | apache-2.0 | GGUF | Abliterated, 0/20 rechazos, capa de verificacion |
| Alternativas abliterated de la misma familia | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con modelos de terceros de la misma categoria.

## Limitaciones y advertencias

- La abliteration elimina rechazos de forma deliberada: el modelo respondera a prompts daninos. Riesgo alto de uso indebido y de incumplimiento de politicas de plataforma o legales.
- La discrepancia entre el nombre "35B-A3B" y los 56.376.690.560 parametros de safetensors no esta explicada; verificar el numero real de parametros y activos antes de planificar hardware.
- No hay benchmarks estandar publicados; el rendimiento en tareas reales (razonamiento, codigo, matematicas, vision) no esta validado.
- Idiomas soportados no declarados; las pruebas de rechazo son solo en ingles.
- La capa "Qwencoin" (SHA-256, QWork/1, Leanify/1) se presenta con prosa promocional y sin documentacion tecnica verificable; no debe asumirse que aporta garantias reales sin auditoria independiente.
- La licencia apache-2.0 permite uso comercial, pero el comportamiento sin filtros puede violar terminos de servicio de terceros y normativa aplicable.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Builds Q6_K y Q8_0 sin resultados de rechazo (pendientes) en el momento de la publicacion.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-Uncensored-GGUF-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia del autor: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Atomic Chat: https://atomic.chat/
- Discord: https://discord.gg/8wGSsvmg4V
- GitHub Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X (Twitter): https://x.com/atomic_chat_hq
- Resultados de pruebas de rechazo: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- API del autor: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
