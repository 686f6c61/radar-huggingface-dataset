# Xylolabs/Qwen3-4B-Instruct-2507-MLX-6bit

## Resumen

Qwen3-4B-Instruct-2507-MLX-6bit es una versión cuantizada a 6 bits en formato MLX del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, publicada por Xylolabs para su ejecución eficiente en Apple Silicon. El modelo base es un transformer causal de 4.022 millones de parámetros (3,6B sin embeddings) con 36 capas y atención GQA (32 cabezas de consulta, 8 de clave-valor), diseñado exclusivamente para modo no-thinking, es decir, sin generar bloques de etiquetas think en la salida.

La relevancia de esta ficha concreta radica en la cuantización: Xylolabs aplica un esquema de 6 bits afín con group size 64 sobre las proyecciones de atención y MLP, empleando Full-Hessian 2-pass OBS con reconstrucción por bloques, y mantiene embeddings y LM head en 8 bits y las RMSNorm en BF16. El resultado ocupa 3,366 GB (6,69 bits por peso) y conserva una divergencia KL de 0,002537 frente al modelo BF16 en WikiText-2, con un 97,09% de acuerdo top-1, lo que lo convierte en una opción práctica para desplegar un modelo de 4B con contexto nativo de 262.144 tokens en equipos con memoria unificada limitada.

El modelo base destaca por mejoras sustanciales frente a la generación anterior en razonamiento, matemáticas, código, seguimiento de instrucciones y cobertura de conocimiento en lenguas de cola larga, además de una ventana de contexto de 256K tokens. Esta versión MLX hereda esas capacidades y las hace accesibles en portátiles y equipos de sobremesa con chip Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only con GQA (32 cabezas Q, 8 KV), 36 capas |
| Parametros totales | 4.022.468.096 (4,0B); 3,6B sin embeddings |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | 6 bits afín MLX, group size 64; embeddings y LM head en 8 bits; RMSNorm en BF16 |
| Idiomas soportados | no disponible (el modelo base declara cobertura multilingüe de cola larga, sin listado cerrado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 3,366 GB, 6,69 bits por peso |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Instruct-2507 es un transformer causal decoder-only de 36 capas con atención de consultas agrupadas (GQA), 32 cabezas de consulta y 8 de clave-valor, y 4.022 millones de parámetros totales (3,6B excluyendo embeddings). Se entrena en dos fases, preentrenamiento y postentrenamiento, y está afinado exclusivamente para modo no-thinking: no genera bloques de etiquetas think y no requiere el parámetro `enable_thinking=False`. La model card del modelo base no detalla el número de tokens de entrenamiento ni la composición exacta del dataset.

La contribución técnica de esta versión de Xylolabs es la cuantización: se aplica un esquema afín de 6 bits con group size 64 sobre todas las proyecciones de atención (q/k/v/o_proj) y de MLP (gate/up/down_proj), usando Full-Hessian 2-pass OBS (Optimal Brain Surgeon) con reconstrucción por bloques. Los embeddings de tokens y el LM head (con pesos atados) se mantienen en 8 bits afín con group size 64, y las RMSNorm en BF16. El resultado son 3,366 GB con 6,69 bits por peso, una reducción notable frente a los 4,274 GB de la variante de 8 bits, manteniendo una fidelidad alta respecto al BF16.

## Capacidades

- Generación de texto y conversación multi-turno en modo no-thinking, sin bloques de etiquetas think.
- Razonamiento lógico y matemático: el modelo base reporta mejoras fuertes en AIME25 (47,4), HMMT25 (31,0) y ZebraLogic (80,2).
- Generación de código: LiveCodeBench v6 (35,1) y MultiPL-E (76,8) en el modelo base.
- Conocimiento general y científico: MMLU-Pro (69,6), MMLU-Redux (84,2), GPQA (62,0), SuperGPQA (42,8).
- Seguimiento de instrucciones: IFEval (83,4) y alineación con preferencias en tareas subjetivas y abiertas (Arena-Hard v2 43,4, WritingBench 83,4).
- Uso de herramientas y función calling: el modelo base declara mejoras en tool usage y resultados en BFCL-v3.
- Comprensión de contexto largo: ventana nativa de 262.144 tokens.
- Capacidades multilingües: el modelo base declara mejoras en cobertura de conocimiento en lenguas de cola larga, sin listado cerrado de idiomas.
- No soporta visión ni audio según la información disponible.

## Casos de uso

- Asistente de código en local para desarrolladores con Mac: el modelo puede integrarse en editores o terminales mediante `mlx-lm`, generando y explicando código con un consumo de memoria de unos 3,4 GB, adecuado para portátiles con 16 GB de memoria unificada.
- Procesamiento de documentos largos: con 262.144 tokens de contexto nativo, permite resumir, extraer entidades o responder preguntas sobre contratos, informes o bases de código extensas sin fragmentación agresiva.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con contexto amplio y sigue instrucciones de tono y formato (IFEval 83,4), lo que facilita respuestas consistentes en dominios acotados.
- Generación de código en pipelines de CI/CD: su soporte declarado de tool calling permite integrarlo en flujos de revisión automática, generación de tests o documentación técnica.
- Razonamiento matemático y resolución de problemas: útil en herramientas educativas o de análisis que requieran pasos lógicos, dado el rendimiento del modelo base en AIME25 y ZebraLogic.
- Prototipado de agentes multi-paso en Apple Silicon: la combinación de tool calling, contexto largo y bajo consumo de memoria permite construir agentes locales que encadenen llamadas a APIs y razonamiento intermedio.
- Análisis y redacción multilingüe: para equipos que trabajan con varios idiomas y necesitan generación de texto de calidad en lenguas de cola larga, aunque la lista exacta de idiomas no está disponible.
- Evaluación y experimentación académica: al ser una cuantización reproducible con métricas KL publicadas, sirve para estudiar el impacto de la cuantización en modelos de 4B.

## Benchmarks y rendimiento

La model card del autor publica métricas de fidelidad de la cuantización frente al modelo BF16 (KL divergence menor es mejor; top-1 es el acuerdo de token principal, step=1024):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,274 | 0,000614 | 98,63 | 0,000708 | 98,69 | 0,000567 | 98,96 | 7/7 |
| Xylolabs MLX 6-bit | 3,366 | 0,002537 | 97,09 | 0,002420 | 97,57 | 0,002365 | 97,41 | 7/7 |
| Xylolabs MLX 4-bit | 2,318 | 0,061853 | 87,95 | 0,051801 | 88,94 | 0,055271 | 88,92 | 7/7 |
| Xylolabs MLX 3-bit | 2,039 | 0,115213 | 85,83 | 0,116386 | 85,57 | 0,104573 | 86,02 | 6/7 |

Resultados del modelo base Qwen3-4B-Instruct-2507 frente a alternativas (según la model card upstream):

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

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) específicos para la versión cuantizada MLX 6-bit en la información disponible; los datos de fidelidad KL son los únicos publicados por el autor.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: aproximadamente 3,4 GB para los pesos en 6 bits, más overhead de contexto KV; con 262K tokens de contexto el consumo de KV crece de forma significativa y conviene limitar la ventana según el hardware.
- GPU recomendadas: exclusivamente Apple Silicon (MLX). El formato no es compatible con CUDA ni ROCm. Chips recomendados: M1/M2/M3/M4 en sus variantes Pro, Max y Ultra.
- Cabe en GPU de consumo: sí, en cualquier Mac con al menos 8 GB de memoria unificada para contextos cortos; 16 GB o más es recomendable para contextos largos.
- Opciones de despliegue: `mlx-lm` (librería oficial), con comandos como `mlx_lm.generate`; también puede usarse a través de `mlx-lm` como servidor compatible con la API de OpenAI. No es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Xylolabs Qwen3-4B-Instruct-2507-MLX-6bit | 4,0B | 262.144 | Apache 2.0 | MLX safetensors 6-bit | KL 0,002537 en WikiText-2, 3,366 GB |
| Xylolabs Qwen3-4B-Instruct-2507-MLX-8bit | 4,0B | 262.144 | Apache 2.0 | MLX safetensors 8-bit | KL 0,000614, 4,274 GB |
| Xylolabs Qwen3-4B-Instruct-2507-MLX-4bit | 4,0B | 262.144 | Apache 2.0 | MLX safetensors 4-bit | KL 0,061853, 2,318 GB, perdida notable de fidelidad |
| Qwen3-4B-Instruct-2507 (BF16) | 4,0B | 262.144 | Apache 2.0 | safetensors BF16 | Referencia de calidad; requiere aproximadamente 8 GB |

La comparación con modelos de otros fabricantes del mismo tamaño (Llama 3.2 3B, Gemma 3 4B, Phi-4-mini) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 6 bits introduce una divergencia KL de 0,002537 y un acuerdo top-1 del 97,09% frente al BF16; aunque es pequeña, puede afectar a tareas de alta precisión como matemáticas o código.
- El modelo base está limitado a modo no-thinking: no genera bloques de etiquetas think, por lo que no se beneficia de razonamiento extendido explícito.
- Riesgo de alucinación inherente a los modelos de lenguaje de 4B, especialmente en conocimiento factual de cola larga y en contextos muy extensos.
- La lista exacta de idiomas soportados no está disponible; el modelo base declara cobertura multilingüe, pero sin garantías por idioma.
- El formato MLX solo funciona en Apple Silicon; no es desplegable en GPUs NVIDIA, AMD ni en entornos cloud x86 convencionales.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento originales.
- El contexto de 262.144 tokens es nativo, pero el consumo de memoria KV puede exceder la memoria disponible en equipos con poca RAM unificada; se recomienda validar el rendimiento en contextos largos antes de producción.
- No se han publicado evaluaciones de sesgos ni de seguridad específicas para esta cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-3bit
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai
- Paper de referencia (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
