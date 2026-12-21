# Xylolabs/Qwen3-4B-Instruct-2507-MLX-3bit

## Resumen

Xylolabs/Qwen3-4B-Instruct-2507-MLX-3bit es una cuantización en formato MLX de 3 bits del modelo Qwen/Qwen3-4B-Instruct-2507, publicada por Xylolabs para ejecución en Apple Silicon con memoria limitada. El modelo base es un transformer causal de 4.000 millones de parámetros (3.600 millones sin embeddings) desarrollado por el equipo Qwen, con 36 capas, atención GQA (32 cabezas de consulta y 8 de clave/valor) y una ventana de contexto nativa de 262.144 tokens.

La relevancia de esta versión reside en el compromiso entre tamaño y fidelidad: el repositorio ocupa 2,1 GB y los pesos cuantizados 2,039 GB (4,05 bits por peso), lo que permite cargar el modelo en equipos Mac con 8-16 GB de memoria unificada. La cuantización se ha realizado con OBS/GPTQ y un mapa de precisión mixto: capas de atención y sensibles en 4/3 bits, proyecciones MLP en 3 bits, embeddings y LM head en 6 bits, y RMSNorms en BF16.

El modelo base destaca por sus mejoras en instrucciones, razonamiento lógico, matemáticas, código y uso de herramientas respecto a la generación anterior Qwen3-4B, además de una cobertura de conocimiento de cola larga en múltiples idiomas y una alineación notablemente mejorada en tareas subjetivas y abiertas. Esta versión cuantizada conserva el modo no-thinking del modelo original y no genera bloques de etiquetas think.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3), 36 capas, GQA (32 cabezas Q / 8 cabezas KV) |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | MLX affine 3 bits (grupo 64) con mapa de precisión mixto; formatos alternativos 4, 6 y 8 bits del mismo autor |
| Idiomas soportados | No disponible (el modelo base declara cobertura multilingüe de cola larga) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Libreria | mlx-lm |
| Tamano del repo | 2,1 GB (pesos cuantizados: 2,039 GB, 4,05 bpw) |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 (commit `cdbee75f17c0`) |
| Descargas / likes | 390 / 0 |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Instruct-2507 es un transformer causal denso de 36 capas con atención por grupos (GQA) y 262.144 tokens de contexto nativo. Se entrenó en dos fases (pretraining y post-training) y su versión 2507 corresponde al modo no-thinking del Qwen3-4B, con mejoras sustanciales en seguimiento de instrucciones, razonamiento lógico, comprensión de texto, matemáticas, ciencia, código y uso de herramientas, además de una mejor alineación con preferencias del usuario en tareas subjetivas y abiertas. No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni los detalles de RLHF/DPO.

La cuantización de Xylolabs aplica OBS/GPTQ con grupo de tamaño 64 y un mapa de precisión por bloques: atención y capas sensibles tempranas/tardías en 4/3 bits mixtos, proyecciones MLP (gate/up/down) en 3 bits, embeddings y LM head (atados) en 6 bits, y RMSNorms en BF16. El resultado son 4,05 bits por peso y un archivo de 2,039 GB. El autor publica métricas de divergencia KL y acuerdo top-1 frente al BF16 del modelo base, con evaluación en WikiText-2, un conjunto de chat y un conjunto held-out.

## Capacidades

- Generación de texto conversacional en modo instruct (no-thinking).
- Razonamiento lógico, matemáticas y ciencia, con mejoras notables respecto a la versión previa del Qwen3-4B.
- Generación y comprensión de código en múltiples lenguajes.
- Uso de herramientas y function calling.
- Comprensión de contexto largo (hasta 262.144 tokens nativos).
- Cobertura multilingüe de cola larga (declarada por el modelo base).
- Alineación mejorada en tareas subjetivas y abiertas.
- No soporta modo thinking: no emite bloques de etiquetas think y no requiere `enable_thinking=False`.

## Casos de uso

- Asistentes conversacionales locales en Mac: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 262.144 tokens de ventana y a un tamaño de 2,039 GB que cabe en equipos Apple Silicon con 8-16 GB de memoria unificada.
- Generación de código en entornos de desarrollo locales: soporta tool calling y código multilingüe (MultiPL-E 76,8 en el modelo base), adecuado para autocompletado, refactorización y explicación de código en IDE sobre Apple Silicon.
- Automatización de tareas de razonamiento y matemáticas: los resultados del modelo base en AIME25 (47,4) y ZebraLogic (80,2) lo hacen apto para resolución de problemas paso a paso en asistentes educativos o de análisis.
- Procesamiento de documentos largos: con 256K de contexto puede resumir, extraer información y responder preguntas sobre informes extensos sin trocear el texto, en un equipo local.
- Agentes multi-paso con uso de herramientas: la combinación de function calling, contexto largo e IFEval de 83,4 (modelo base) permite construir flujos de agente que consultan APIs y encadenan acciones.
- Atención al cliente automatizada en entornos con requisitos de privacidad: al ejecutarse localmente en Apple Silicon, los datos no salen del dispositivo, algo relevante para sectores regulados.
- Prototipado rápido de aplicaciones de IA en Mac: la integración con mlx-lm permite lanzar inferencias con un comando (`mlx_lm.generate`) sin infraestructura de GPU.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente al modelo base en BF16 (divergencia KL, menor es mejor, y acuerdo top-1, mayor es mejor, con `step=1024`):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,274 | 0,000614 | 98,63 | 0,000708 | 98,69 | 0,000567 | 98,96 | 7/7 |
| Xylolabs MLX 6-bit | 3,366 | 0,002537 | 97,09 | 0,002420 | 97,57 | 0,002365 | 97,41 | 7/7 |
| Xylolabs MLX 4-bit | 2,318 | 0,061853 | 87,95 | 0,051801 | 88,94 | 0,055271 | 88,92 | 7/7 |
| Xylolabs MLX 3-bit | 2,039 | 0,115213 | 85,83 | 0,116386 | 85,57 | 0,104573 | 86,02 | 6/7 |

El autor indica que la versión de 3 bits está pensada para uso con memoria limitada (por debajo de 4,5 bits por peso) y que la comparación completa con rivales de la comunidad y baselines RTN está en BENCHMARKS.md.

Benchmarks del modelo base Qwen3-4B-Instruct-2507 publicados en su model card:

| Benchmark | GPT-4.1-nano-2025-04-14 | Qwen3-30B-A3B Non-Thinking | Qwen3-4B Non-Thinking | Qwen3-4B-Instruct-2507 |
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

Estos datos corresponden al modelo base sin cuantizar; la versión de 3 bits tiene una fidelidad top-1 de aproximadamente 85-86 % frente a BF16, por lo que el rendimiento efectivo será inferior al de la tabla anterior.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: alrededor de 2,5-3 GB con los pesos de 2,039 GB, más el overhead de contexto KV; con contexto largo la memoria crece de forma significativa.
- Plataforma objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX.
- Cabe en equipos consumer Mac con 8 GB de memoria unificada; con 16 GB o más se dispone de margen para contextos extensos.
- No está diseñado para GPU NVIDIA/AMD: el formato es MLX y requiere la librería mlx-lm.
- Despliegue: `mlx-lm` (comando `mlx_lm.generate` o API de Python). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Instruct-2507-MLX-3bit | 4,0B | 262.144 | Apache 2.0 | MLX safetensors 3 bits (2,039 GB) | Fidelidad top-1 ~85-86 % vs BF16 |
| Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit | 4,0B | 262.144 | Apache 2.0 | MLX safetensors 4 bits (2,318 GB) | Fidelidad top-1 ~88-89 % vs BF16 |
| Xylolabs/Qwen3-4B-Instruct-2507-MLX-6bit | 4,0B | 262.144 | Apache 2.0 | MLX safetensors 6 bits (3,366 GB) | Fidelidad top-1 ~97 % vs BF16 |
| Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit | 4,0B | 262.144 | Apache 2.0 | MLX safetensors 8 bits (4,274 GB) | Fidelidad top-1 ~98,6-99 % vs BF16 |
| Qwen/Qwen3-4B-Instruct-2507 (BF16) | 4,0B | 262.144 | Apache 2.0 | safetensors BF16 | Referencia sin cuantizar |

La comparativa con rivales de la comunidad y baselines RTN se encuentra, según el autor, en BENCHMARKS.md del repositorio; no se dispone de esos datos en la información proporcionada.

## Limitaciones y advertencias

- La cuantización de 3 bits degrada la fidelidad: el acuerdo top-1 frente a BF16 es de 85,83 % en WikiText-2, 85,57 % en chat y 86,02 % en held-out, y el answer check es 6/7 frente a 7/7 en las versiones de 4, 6 y 8 bits.
- El autor recomienda esta versión solo para entornos con memoria limitada (por debajo de 4,5 bits por peso); para uso general es preferible la de 4 bits o superior.
- Riesgo de alucinación inherente a los modelos de 4B parámetros; la cuantización agresiva puede incrementarlo en tareas de conocimiento especializado.
- No soporta modo thinking: no genera bloques de etiquetas think, lo que limita el razonamiento explícito paso a paso en comparación con variantes con modo thinking.
- Restricción de plataforma: requiere Apple Silicon y la librería MLX; no es portable a GPU NVIDIA/AMD sin reconversión.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la cuantización deben citarse conforme a la licencia.
- Los idiomas soportados no están detallados en la información disponible; el modelo base declara cobertura multilingüe de cola larga, pero no se especifica la lista.
- El contexto de 262.144 tokens es nativo del modelo base; en la versión cuantizada el uso de contextos muy largos incrementa la memoria KV y puede no ser viable en equipos con 8 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Versión 8 bits: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit
- Versión 6 bits: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-6bit
- Versión 4 bits: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-instruct-2507-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Paper arXiv: https://arxiv.org/abs/2505.09388
