# Xylolabs/Qwen3-4B-Instruct-2507-MLX-3bit

## Resumen
Qwen3-4B-Instruct-2507-MLX-3bit es una cuantizacion en formato MLX de 3 bits del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, publicada por Xylolabs. El modelo base es un transformer causal de 4.0B de parametros (3.6B no-embedding) con 36 capas y GQA (32 cabezas de consulta, 8 de clave/valor), disenado para entornos con memoria limitada en Apple Silicon.

La cuantizacion emplea el formato MLX affine de 3 bits con grupos de 64, cuantizada mediante OBS/GPTQ en lugar de rounding-to-nearest directo, con un mapa de precision mixta que protege capas sensibles, embeddings y la cabeza del modelo. El peso es de 2.039 GB (4.05 bits por peso), un tamano reducido que permite ejecutar un modelo de 4B en equipos Mac con memoria unificada reducida.

Es relevante ahora porque el ecosistema MLX permite inferencia nativa en Apple Silicon y esta ficha proporciona una alternativa de 2 GB frente a las versiones de 4, 6 y 8 bits del mismo modelo, ademas de la cuantizacion de referencia BF16. El modelo base declara una ventana nativa de 262.144 tokens y soporte solo en modo sin razonamiento explicito (no genera etiquetas think).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con GQA (32 cabezas Q, 8 KV), 36 capas |
| Parametros totales | 4.0B (3.6B no-embedding) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativa (modelo base) |
| Tipos de cuantizacion | MLX affine 3-bit, group size 64 (OBS/GPTQ); precision mixta: 4/3-bit en attention y capas sensibles, 3-bit en MLP, 6-bit en embeddings/LM head, BF16 en RMSNorms |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento
El modelo base es un transformer causal denso con 36 capas, atencion de consulta agrupada (GQA) y 262.144 tokens de contexto nativo. Qwen3-4B-Instruct-2507 es una actualizacion del modo no-thinking de Qwen3-4B, con mejoras en seguimiento de instrucciones, razonamiento logico, matematicas, ciencia, codigo y uso de herramientas, asi como en cobertura de conocimiento de cola larga multilingue y alineamiento con preferencias en tareas subjetivas.

La cuantizacion concretamente publicada por Xylolabs no modifica el entrenamiento del modelo base. Se aplica OBS (Optimal Brain Surgeon) / GPTQ sobre los pesos MLX en lugar de rounding-to-nearest, con una asignacion no uniforme de bits: las proyecciones MLP gate/up/down quedan a 3 bits; atencion y capas sensibles tempranas/tardias usan precision mixta 3/4 bits; los embeddings y el LM head (tied) se mantienen a 6 bits; los RMSNorms en BF16. Este mapa de precision busca conservar la fidelidad de las capas mas sensibles al cuantizar agresivamente. No se proporcionan detalles del numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO en la informacion disponible; la model card del autor es una cuantizacion sobre el modelo base.

## Capacidades
- Generacion de texto y conversacion instructiva, con el modelo base orientado al modo no-thinking (sin bloques de etiquetas think).
- Razonamiento logico y comprension de texto en tareas generales.
- Matematicas y ciencia, con mejoras reportadas por el modelo base respecto a Qwen3-4B no-thinking.
- Generacion de codigo, con resultados del modelo base en LiveCodeBench v6, MultiPL-E y Aider-Polyglot.
- Uso de herramientas / tool calling y function calling (reportado en las mejoras del modelo base).
- Comprension de contexto largo: ventana nativa de 262.144 tokens.
- Capacidades multilingues y cobertura de conocimiento de cola larga, sin lista explicita de idiomas en la informacion proporcionada.
- Alineamiento con preferencias en tareas subjetivas y abiertas (mejora reportada en Arena-Hard v2, Creative Writing v3).
- Inferencia nativa en Apple Silicon mediante MLX / mlx-lm.

## Casos de uso
- Asistente local en un Mac con memoria unificada limitada: el modelo cabe en 2.039 GB y puede ejecutarse con `mlx-lm` sin GPU dedicada, siendo adecuado para automatizacion personal y prototipado offline.
- Generacion de codigo en editor y pipelines de CI/CD locales: el modelo base reporta 35.1 en LiveCodeBench v6 y 76.8 en MultiPL-E, y el soporte de tool calling permite integrarlo en asistentes que ejecutan comandos o editan ficheros.
- Atencion al cliente o chat multi-turno: con 262.144 tokens de contexto (modelo base) puede gestionar conversaciones largas con historial extenso en un dispositivo Apple Silicon con recursos reducidos.
- Procesamiento de documentos largos en local: resumen, extraccion y Q&A sobre documentos extensos sin salir del ordenador, aprovechando la ventana larga y la cuantizacion de 2 GB.
- Automatizacion de agentes con razonamiento de varios pasos: el modelo base muestra mejoras en ZebraLogic (80.2) y LiveBench (63.0), utiles para tareas de planificacion y ejecucion de herramientas.
- Generacion creativa y redaccion asistida: el modelo base obtiene 83.5 en Creative Writing v3 y 83.4 en IFEval, adecuado para redaccion y ajuste de instrucciones en aplicaciones de escritorio.
- Prototipado de investigacion en IA: un checkpoint de 3 bits con mapa de precision documentado permite experimentar con tecnicas de cuantizacion y evaluar la degradacion frente a BF16 en un entorno controlado.

## Benchmarks y rendimiento
Datos de la model card de la cuantizacion (KL divergence, mas bajo es mejor; top-1 agreement frente a Qwen3-4B-Instruct-2507 BF16):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 4.274 | 0.000614 | 98.63 | 0.000708 | 98.69 | 0.000567 | 98.96 | 7/7 |
| MLX 6-bit | 3.366 | 0.002537 | 97.09 | 0.002420 | 97.57 | 0.002365 | 97.41 | 7/7 |
| MLX 4-bit | 2.318 | 0.061853 | 87.95 | 0.051801 | 88.94 | 0.055271 | 88.92 | 7/7 |
| MLX 3-bit | 2.039 | 0.115213 | 85.83 | 0.116386 | 85.57 | 0.104573 | 86.02 | 6/7 |

Benchmarks reportados para el modelo base Qwen3-4B-Instruct-2507 frente a GPT-4.1-nano y Qwen3-30B-A3B (Non-Thinking):

| Benchmark | GPT-4.1-nano | Qwen3-30B-A3B NT | Qwen3-4B NT | Qwen3-4B-Instruct-2507 |
|---|---:|---:|---:|---:|
| MMLU-Pro | 62.8 | 69.1 | 58.0 | 69.6 |
| MMLU-Redux | 80.2 | 84.1 | 77.3 | 84.2 |
| GPQA | 50.3 | 54.8 | 41.7 | 62.0 |
| SuperGPQA | 32.2 | 42.2 | 32.0 | 42.8 |
| AIME25 | 22.7 | 21.6 | 19.1 | 47.4 |
| HMMT25 | 9.7 | 12.0 | 12.1 | 31.0 |
| ZebraLogic | 14.8 | 33.2 | 35.2 | 80.2 |
| LiveBench 20241125 | 41.5 | 59.4 | 48.4 | 63.0 |
| LiveCodeBench v6 | 31.5 | 29.0 | 26.4 | 35.1 |
| MultiPL-E | 76.3 | 74.6 | 66.6 | 76.8 |
| Aider-Polyglot | 9.8 | 24.4 | 13.8 | 12.9 |
| IFEval | 74.5 | 83.7 | 81.2 | 83.4 |
| Arena-Hard v2 | 15.9 | 24.8 | 9.5 | 43.4 |
| Creative Writing v3 | 72.7 | 68.1 | 53.6 | 83.5 |
| WritingBench | 66.9 | 72.2 | 68.5 | no disponible |

Nota: los resultados de la tabla del modelo base no incluyen el efecto de la cuantizacion 3-bit, que degrada la fidelidad respecto a BF16 segun la tabla anterior.

## Requisitos de hardware
- VRAM/memoria unificada estimada: el peso de la cuantizacion es de 2.039 GB; con overhead de ejecucion y KV cache, el modelo cabe en equipos Apple Silicon con 8 GB de memoria unificada o superior.
- GPU/equipos recomendados: orientado a Apple Silicon (MLX), como Mac con chips M-series; no está disenado para CUDA.
- En GPU consumer: no aplica de forma nativa; no hay versiones GGUF publicadas por el autor en la informacion disponible.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`), Model Zoo de Xylolabs; el modelo base puede desplegarse tambien con vLLM, llama.cpp o Ollama si se usan sus propios formatos, pero esta cuantizacion MLX no.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Fidelidad/rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3-4B-Instruct-2507-MLX-3bit | 4.0B (2.039 GB) | 262.144 (base) | Apache 2.0 | KL 0.115 en WikiText-2, 85.83% top-1, 6/7 answer check | Hugging Face, MLX |
| Xylolabs Qwen3-4B-Instruct-2507-MLX-4bit | 4.0B (2.318 GB) | 262.144 (base) | Apache 2.0 | KL 0.062, 87.95% top-1, 7/7 | Hugging Face, MLX |
| Xylolabs Qwen3-4B-Instruct-2507-MLX-6bit | 4.0B (3.366 GB) | 262.144 (base) | Apache 2.0 | KL 0.0025, 97.09% top-1, 7/7 | Hugging Face, MLX |
| Qwen3-4B-Instruct-2507 BF16 | 4.0B | 262.144 | Apache 2.0 | Referencia BF16 | Hugging Face (oficial) |

Las versiones 4, 6 y 8 bits del mismo autor ofrecen mayor fidelidad a costa de mayor tamano; la 3-bit es la opcion mas compacta con degradacion medible.

## Limitaciones y advertencias
- La cuantizacion 3-bit degrada la fidelidad: KL de 0.115 en WikiText-2 frente a 0.062 en 4-bit y 0.0025 en 6-bit; el answer check baja a 6/7.
- Riesgo de alucinacion: como todo modelo de 4B y cuantizado, puede inventar datos, especialmente con contexto muy largo o conocimiento de cola larga.
- Idioma: no se especifica la lista de idiomas soportados en la informacion disponible; el modelo base menciona multilingue pero sin detalle.
- El modelo base solo soporta modo no-thinking y no genera bloques with etiquetas think; no se debe esperar razonamiento explicito.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Qwen3-4B-Instruct-2507.
- Dependencia de MLX y Apple Silicon: no es directamente portable a CUDA sin conversion.
- La cuantizacion mixta con proteccion de embeddings a 6 bits implica que el tamano de 2.039 GB es mayor que un 3-bit uniforme ingenuo; el rendimiento real en tareas especificas puede variar respecto a la metrica KL.
- Faltan benchmarks de extremo a extremo del modelo cuantizado en tareas generativas, solo hay metricas de fidelidad frente a BF16.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Variantes MLX 4/6/8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit, https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-6bit, https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-4b-instruct-2507-mlx-3bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Paper de referencia (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
