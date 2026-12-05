# Xylolabs/Qwen3-4B-Instruct-2507-MLX-3bit

## Resumen

Qwen3-4B-Instruct-2507-MLX-3bit es una cuantizacion en formato MLX de 3 bits del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, publicada por Xylolabs. El modelo base es un transformer causal de 4.022 millones de parametros (3,6B no-embedding) con 36 capas y atencion GQA (32 cabezas de consulta, 8 de clave-valor), disenado exclusivamente para modo no-thinking y con una ventana de contexto nativa de 262.144 tokens. Esta version cuantizada reduce el peso a 2,039 GB (4,05 bits por peso) para poder ejecutarse en equipos Apple Silicon con memoria limitada.

La relevancia de esta ficha reside en que la cuantizacion a 3 bits permite desplegar un modelo de 4B con contexto de 256K en Macs con 8-16 GB de memoria unificada, un escenario antes reservado a modelos mucho mas pequenos. Xylolabs aplica una tecnica de cuantizacion basada en Full-Hessian de dos pasadas con OBS (Optimal Brain Surgeon) y reconstruccion por bloques, con un mapa de precision mixta que preserva ciertas capas en 4 bits y los embeddings en 6 bits.

El modelo conserva la licencia Apache 2.0 del original y se distribuye exclusivamente en safetensors para la libreria mlx-lm. Es una opcion practica para inferencia local en macOS con requisitos de memoria muy ajustados, a costa de una perdida de fidelidad medible frente al BF16 (KL de 0,115 en WikiText-2 y 85,83% de acuerdo top-1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only con GQA (32 cabezas Q, 8 KV), 36 capas |
| Parametros totales | 4.022.468.096 (4,0B); 3,6B no-embedding |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | MLX affine 3 bits (grupo 64) con mapa mixto: atencion y capas sensibles en 4/3 bits, MLP en 3 bits, embeddings/LM head en 6 bits, RMSNorms en BF16 |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base declara mejoras en conocimiento multilingue de cola larga) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 2,039 GB, 4,05 bits por peso |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Instruct-2507 es un transformer decoder-only causal con 36 capas y atencion con query-key normalization y GQA de 32 cabezas de consulta y 8 de clave-valor, lo que reduce el coste de KV cache en contextos largos. Fue entrenado en dos fases (pretraining y post-training) por Alibaba Qwen, e incorpora mejoras en instruction following, razonamiento logico, matematicas, ciencia, codigo y uso de herramientas respecto a la version Qwen3-4B original. Soporta unicamente modo no-thinking: no genera bloques de etiquetas think y no requiere el parametro `enable_thinking=False`.

La cuantizacion de Xylolabs se realizo sobre el commit fijado `cdbee75f17c0` del modelo base, aplicando Full-Hessian de dos pasadas con OBS y reconstruccion por bloques. El mapa de precision es mixto: proyecciones MLP (gate/up/down) en 3 bits affine con grupo 64; atencion y capas tempranas/tardias sensibles en 4/3 bits; embeddings y LM head (tied) en 6 bits; y RMSNorms en BF16. El resultado son 2,039 GB con 4,05 bits por peso efectivos. No se dispone de informacion sobre el dataset de calibracion ni sobre el numero de tokens de entrenamiento del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y de instrucciones con calidad de alineacion mejorada respecto a Qwen3-4B.
- Razonamiento logico y resolucion de problemas tipo ZebraLogic (80,2 en el benchmark del modelo base).
- Matematicas competitivas: AIME25 47,4 y HMMT25 31,0 en el modelo base.
- Generacion de codigo: LiveCodeBench v6 35,1 y MultiPL-E 76,8 en el modelo base.
- Comprension de contexto largo de hasta 262.144 tokens nativos.
- Soporte de tool calling y function calling (mejoras declaradas en el modelo base).
- Capacidades multilingues con mejoras en conocimiento de cola larga (idiomas concretos no disponibles).
- Modo no-thinking exclusivo: no genera bloques de razonamiento etiquetados.
- Escritura creativa y tareas subjetivas abiertas (Creative Writing v3 83,5 en el modelo base).

## Casos de uso

- Asistente conversacional local en Mac: el modelo cabe en 2,039 GB, por lo que puede ejecutarse en un MacBook Air con 8 GB de memoria unificada usando mlx-lm, gestionando conversaciones multi-turno sin conexion.
- Procesamiento de documentos largos en local: con 262.144 tokens de contexto, permite resumir o extraer informacion de contratos, informes o libros completos en un equipo Apple Silicon sin enviar datos a la nube.
- Generacion de codigo en editores locales: se integra en flujos de autocompletado o generacion de funciones en macOS, con capacidad de tool calling para invocar APIs o ejecutar comandos.
- Analisis de repositorios y code review: la ventana de contexto permite cargar fragmentos extensos de codigo y solicitar revisiones o explicaciones, con la ventaja de mantener los datos en local.
- Prototipado de agentes multi-paso: el soporte de function calling y el contexto largo permiten construir agentes que encadenan busquedas, llamadas a herramientas y sintesis de resultados en un portatil.
- Educacion y tutoria personalizada: el modelo puede explicar conceptos de matematicas, ciencia o programacion con calidad de instruccion alta (IFEval 83,4 en el base) y ejecutarse en hardware de consumo.
- Investigacion con datos sensibles: al ejecutarse completamente en local y bajo licencia Apache 2.0, es apto para entornos donde no se permite enviar datos a servicios externos.

## Benchmarks y rendimiento

Resultados de fidelidad de la cuantizacion frente al modelo base en BF16 (KL divergence, menor es mejor; top-1 agreement, mayor es mejor), publicados por Xylolabs:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 4,274 | 0,000614 | 98,63 | 0,000708 | 98,69 | 0,000567 | 98,96 | 7/7 |
| MLX 6-bit | 3,366 | 0,002537 | 97,09 | 0,002420 | 97,57 | 0,002365 | 97,41 | 7/7 |
| MLX 4-bit | 2,318 | 0,061853 | 87,95 | 0,051801 | 88,94 | 0,055271 | 88,92 | 7/7 |
| MLX 3-bit (esta ficha) | 2,039 | 0,115213 | 85,83 | 0,116386 | 85,57 | 0,104573 | 86,02 | 6/7 |

Rendimiento del modelo base Qwen3-4B-Instruct-2507 (BF16) frente a alternativas, segun la model card original:

| Benchmark | GPT-4.1-nano | Qwen3-30B-A3B Non-Thinking | Qwen3-4B Non-Thinking | Qwen3-4B-Instruct-2507 |
|---|---:|---:|---:|---:|
| MMLU-Pro | 62,8 | 69,1 | 58,0 | 69,6 |
| MMLU-Redux | 80,2 | 84,1 | 77,3 | 84,2 |
| GPQA | 50,3 | 54,8 | 41,7 | 62,0 |
| SuperGPQA | 32,2 | 42,2 | 32,0 | 42,8 |
| AIME25 | 22,7 | 21,6 | 19,1 | 47,4 |
| HMMT25 | 9,7 | 12,0 | 12,1 | 31,0 |
| ZebraLogic | 14,8 | 33,2 | 35,2 | 80,2 |
| LiveBench 20241125 | 41,5 | 59,4 | 48,4 | 63,0 |
| LiveCodeBench v6 | 31,5 | 29,0 | 26,4 | 35,1 |
| MultiPL-E | 76,3 | 74,6 | 66,6 | 76,8 |
| Aider-Polyglot | 9,8 | 24,4 | 13,8 | 12,9 |
| IFEval | 74,5 | 83,7 | 81,2 | 83,4 |
| Arena-Hard v2* | 15,9 | 24,8 | 9,5 | 43,4 |
| Creative Writing v3 | 72,7 | 68,1 | 53,6 | 83,5 |
| WritingBench | 66,9 | 72,2 | 68,5 | 83,4 |

No se han publicado en la informacion disponible resultados de benchmarks de la version cuantizada a 3 bits sobre tareas completas (MMLU, HumanEval, GSM8K); solo se dispone de las metricas de fidelidad KL y top-1 frente al BF16.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 2,039 GB de pesos; con KV cache para contexto largo, se recomienda al menos 4-6 GB de memoria unificada para contextos moderados y 8-16 GB para aprovechar ventanas de 32K-128K tokens.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4) con memoria unificada; el formato MLX no esta pensado para GPUs NVIDIA o AMD.
- Cabe en GPU de consumo: si, en cualquier Mac con 8 GB o mas de memoria unificada; no aplica a GPUs dedicadas de consumo por el formato MLX.
- Opciones de despliegue: mlx-lm (libreria oficial), con comando `mlx_lm.generate`; tambien puede usarse mediante la API de Python de mlx-lm. No es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| Xylolabs Qwen3-4B-Instruct-2507-MLX-3bit | 4,0B | 262.144 | MLX safetensors 3-bit | Apache 2.0 | 2,039 GB, top-1 85,83% vs BF16 |
| Xylolabs Qwen3-4B-Instruct-2507-MLX-4bit | 4,0B | 262.144 | MLX safetensors 4-bit | Apache 2.0 | 2,318 GB, top-1 87,95% vs BF16 |
| Qwen3-4B-Instruct-2507 (BF16) | 4,0B | 262.144 | safetensors BF16 | Apache 2.0 | Referencia de calidad, ~8 GB |
| Qwen3-30B-A3B Non-Thinking | 30B (3B activos) | no disponible en la informacion | safetensors | Apache 2.0 | MoE, mejor en algunos benchmarks pero mucho mayor |

La comparativa directa con otras cuantizaciones de 3 bits de modelos de 4B no esta disponible en la informacion proporcionada. Frente a la version 4-bit del mismo autor, la 3-bit ahorra unos 279 MB a costa de bajar del 87,95% al 85,83% de acuerdo top-1 en WikiText-2 y fallar 1 de 7 comprobaciones de respuesta.

## Limitaciones y advertencias

- Perdida de fidelidad medible: KL de 0,115 en WikiText-2 y 85,83% de acuerdo top-1 frente al BF16; el answer check baja a 6/7, por lo que puede fallar en tareas que requieren exactitud estricta.
- La cuantizacion a 3 bits puede degradar el razonamiento matematico y la generacion de codigo mas que las metricas de perplexidad sugieren; no hay benchmarks de tareas completas para esta version.
- El modelo base solo soporta modo no-thinking; no genera bloques de razonamiento etiquetados, lo que limita su uso en tareas que se benefician de cadena de pensamiento explicita.
- Riesgo de alucinacion inherente a modelos de 4B, especialmente en conocimiento factual de cola larga y contextos muy extensos.
- Idiomas soportados no documentados en esta ficha; el modelo base declara mejoras multilingues pero sin lista concreta.
- Formato exclusivo MLX: no es portable a ecosistemas CUDA, ROCm ni a herramientas como vLLM, llama.cpp u Ollama; requiere macOS con Apple Silicon.
- Licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre el rendimiento en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre esta version concreta.
- Contexto nativo de 262.144 tokens, pero el KV cache a esa longitud puede exceder la memoria de equipos con 8 GB; se recomienda limitar la ventana en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Version 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit
- Version 6-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-6bit
- Version 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit
- Repositorio de la tecnica de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Paper de Qwen3: https://arxiv.org/abs/2505.09388
- Chat de Qwen: https://chat.qwen.ai
