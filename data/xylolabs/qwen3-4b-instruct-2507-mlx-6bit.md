# Xylolabs/Qwen3-4B-Instruct-2507-MLX-6bit

## Resumen

Qwen3-4B-Instruct-2507-MLX-6bit es una cuantizacion en formato MLX de 6 bits del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, publicada por Xylolabs para ejecucion en Apple Silicon. El modelo base es un transformer causal de 4.022 millones de parametros (3.6B no pertenecientes a embeddings) con 36 capas y atencion GQA (32 cabezas Q, 8 cabezas KV), disenado exclusivamente para modo no-thinking y con una ventana de contexto nativa de 262.144 tokens.

El problema que resuelve esta version concreta es el despliegue eficiente en hardware Apple: los pesos originales en BF16 ocupan unos 8 GB, mientras que esta cuantizacion MLX reduce el repositorio a 3,366 GB (6,69 bits por peso) manteniendo una divergencia KL de 0,002537 frente al modelo BF16 en WikiText-2 y un 97,09 % de acuerdo top-1. Esto permite ejecutar un modelo de 4B con contexto largo en Macs con memoria unificada modesta.

Es relevante ahora porque Qwen3-4B-Instruct-2507 mejora de forma sustancial a la generacion anterior en razonamiento, matematicas y alineacion (por ejemplo, AIME25 pasa de 19,1 a 47,4 y Arena-Hard v2 de 9,5 a 43,4), y esta cuantizacion de Xylolabs emplea tecnicas de cuantizacion post-entrenamiento (Full-Hessian 2-pass OBS con reconstruccion por bloques) que preservan la precision mucho mejor que un redondeo simple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only con GQA (32 cabezas Q, 8 cabezas KV), 36 capas |
| Parametros totales | 4.022.468.096 (4,0B; 3,6B sin embeddings) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | MLX affine 6 bits (grupo de 64) en proyecciones de atencion y MLP; 8 bits en embeddings y LM head; RMSNorms en BF16. Variantes disponibles: 8, 6, 4 y 3 bits |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base declara mejoras en cobertura multilingue de cola larga) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 3,4 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer causal decoder-only denso de 36 capas con atencion de consultas agrupadas (GQA) y 4.022 millones de parametros totales. Qwen3-4B-Instruct-2507 se entreno en dos etapas (pretraining y post-training) y es la version actualizada del modo no-thinking de Qwen3-4B; no genera bloques de razonamiento con etiquetas think y no requiere el parametro `enable_thinking=False`. La model card del modelo base no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset ni si se aplico RLHF o DPO, por lo que esos datos no estan disponibles.

La innovacion de esta publicacion concreta esta en la cuantizacion: Xylolabs aplica un esquema Full-Hessian de dos pasadas basado en OBS (Optimal Brain Surgeon) con reconstruccion por bloques sobre los pesos del commit `cdbee75f17c0` del modelo base. Las proyecciones de atencion (q/k/v/o) y de MLP (gate/up/down) se cuantizan a 6 bits con grupo de 64, los embeddings y el LM head (atados) a 8 bits, y las RMSNorms se mantienen en BF16. El resultado son 6,69 bits por peso y una divergencia KL de 0,002537 en WikiText-2 frente al BF16, con un 97,09 % de acuerdo top-1.

## Capacidades

- Generacion de texto conversacional y de instrucciones, con mejoras declaradas en seguimiento de instrucciones, razonamiento logico y comprension de texto.
- Razonamiento matematico y cientifico (AIME25, HMMT25, GPQA, SuperGPQA en los benchmarks del modelo base).
- Generacion de codigo en multiples lenguajes (LiveCodeBench v6, MultiPL-E, Aider-Polyglot).
- Comprension de contexto largo: ventana nativa de 262.144 tokens.
- Soporte de tool calling y function calling (BFCL-v3 en los benchmarks del modelo base).
- Capacidades de agente y razonamiento multi-paso.
- Capacidades multilingues con cobertura de conocimiento de cola larga (sin lista de idiomas disponible).
- Modo no-thinking exclusivamente: no emite bloques con etiquetas think.
- No incluye vision ni audio: es un modelo puramente de texto.

## Casos de uso

- Asistente local en Mac: ejecucion de un chatbot de 4B con MLX en Apple Silicon, aprovechando el formato de 6 bits (3,366 GB) para caber en equipos con 8-16 GB de memoria unificada.
- Atencion al cliente automatizada: gestion de conversaciones multi-turno con documentos de referencia largos gracias a la ventana de 262.144 tokens, sin necesidad de trocear el contexto.
- Generacion de codigo en pipelines de desarrollo: integracion via tool calling en flujos de CI/CD para generar parches, tests o explicaciones de codigo, con la ventaja de ejecutarse en local sin enviar codigo a la nube.
- Analisis de documentos extensos: resumen y extraccion de informacion de contratos, informes o expedientes que superan los 100.000 tokens en una sola pasada.
- Agentes multi-paso en local: construccion de asistentes que encadenan llamadas a herramientas (busqueda, calculo, APIs) en entornos de escritorio Apple, con latencia baja al no depender de red.
- Prototipado e investigacion: evaluacion rapida de tecnicas de prompting, RAG o agentes sobre un modelo de 4B cuantizado que mantiene el 97 % de acuerdo top-1 con el BF16.
- Educacion y tutoria: generacion de explicaciones de matematicas y ciencia con el modelo ejecutandose en el portatil del usuario.

## Benchmarks y rendimiento

Resultados de fidelidad de la cuantizacion frente al modelo BF16 (step=1024):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,274 | 0,000614 | 98,63 | 0,000708 | 98,69 | 0,000567 | 98,96 | 7/7 |
| Xylolabs MLX 6-bit | 3,366 | 0,002537 | 97,09 | 0,002420 | 97,57 | 0,002365 | 97,41 | 7/7 |
| Xylolabs MLX 4-bit | 2,318 | 0,061853 | 87,95 | 0,051801 | 88,94 | 0,055271 | 88,92 | 7/7 |
| Xylolabs MLX 3-bit | 2,039 | 0,115213 | 85,83 | 0,116386 | 85,57 | 0,104573 | 86,02 | 6/7 |

Benchmarks del modelo base Qwen3-4B-Instruct-2507 (no de la cuantizacion):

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
| Arena-Hard v2 | 15,9 | 24,8 | 9,5 | 43,4 |
| Creative Writing v3 | 72,7 | 68,1 | 53,6 | 83,5 |
| WritingBench | 66,9 | 72,2 | 68,5 | 83,4 |
| BFCL-v3 | 53,0 | 58,6 | 57,6 | 61,9 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 3,4 GB para los pesos en 6 bits; con contexto largo y cache KV (8 cabezas KV, 36 capas) el consumo crece de forma notable, por lo que para ventanas de 128K-256K se recomienda al menos 16-24 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante la libreria MLX. No esta pensado para GPU NVIDIA ni AMD.
- Cabe en equipos consumer Apple: si, en Macs con 8 GB o mas de memoria unificada para contextos cortos; 16 GB o mas para contextos medios y largos.
- Despliegue: `mlx-lm` (comando `mlx_lm.generate` o API Python), con soporte de servidor compatible con OpenAI en `mlx-lm`. No es compatible con vLLM, llama.cpp, Ollama ni TGI por el formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / plataforma | Notas |
|---|---|---|---|---|---|
| Xylolabs Qwen3-4B-Instruct-2507-MLX-6bit | 4,0B | 262.144 | Apache 2.0 | MLX safetensors, Apple Silicon | 3,366 GB, KL 0,002537, top-1 97,09 % |
| Qwen/Qwen3-4B-Instruct-2507 (BF16) | 4,0B | 262.144 | Apache 2.0 | safetensors, multiplataforma | Referencia de precision; ~8 GB de pesos |
| Xylolabs Qwen3-4B-Instruct-2507-MLX-4bit | 4,0B | 262.144 | Apache 2.0 | MLX safetensors, Apple Silicon | 2,318 GB, KL 0,061853, top-1 87,95 % |
| Xylolabs Qwen3-4B-Instruct-2507-MLX-8bit | 4,0B | 262.144 | Apache 2.0 | MLX safetensors, Apple Silicon | 4,274 GB, KL 0,000614, top-1 98,63 % |

La comparativa con modelos de otros fabricantes (por ejemplo, Llama 3.2 3B o Gemma 3 4B) no esta disponible en la informacion proporcionada; los benchmarks del modelo base incluyen como referencia GPT-4.1-nano y Qwen3-30B-A3B, pero no otros modelos de tamano similar.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de precision: frente al 8-bit (top-1 98,63 %), el 6-bit baja al 97,09 % en WikiText-2 y al 97,57 % en Chat; en tareas sensibles a tokens exactos (codigo, matematicas) conviene validar los resultados.
- El modelo base es de modo no-thinking exclusivamente: no puede activar razonamiento extendido con etiquetas think, lo que limita su rendimiento en problemas que se benefician de cadenas de razonamiento largas.
- Riesgo de alucinacion inherente a los modelos de 4B: menor cobertura de conocimiento que modelos mayores, especialmente en temas de cola larga y datos recientes.
- La model card no publica la lista de idiomas soportados ni evaluaciones por idioma; el rendimiento fuera de ingles y chino puede degradarse.
- Dependencia exclusiva de Apple Silicon y MLX: no es desplegable en GPU NVIDIA, AMD ni en la mayoria de infraestructuras cloud; limita su uso en produccion a entornos Apple.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base (tambien Apache 2.0); no se han documentado restricciones adicionales por parte de Xylolabs.
- El modelo no incluye vision ni audio, y no dispone de datos publicados de latencia o throughput para planificar capacidad en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad sobre esta cuantizacion concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-3bit
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai
- Paper de referencia (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
