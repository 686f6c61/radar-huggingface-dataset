# Xylolabs/Qwen3-4B-Instruct-2507-MLX-6bit

## Resumen

Qwen3-4B-Instruct-2507-MLX-6bit es una cuantizacion en formato MLX de 6 bits del modelo Qwen3-4B-Instruct-2507, desarrollado por Xylolabs para ejecucion en Apple Silicon. El modelo base, creado por Alibaba Qwen, es un transformer causal de 4.000 millones de parametros (3.600 millones sin embeddings) con 36 capas y atencion GQA (32 cabezas de consulta y 8 de clave/valor), disenado para generacion de texto conversacional en modo no-thinking.

La cuantizacion emplea el formato MLX affine de 6 bits con tamano de grupo 64 y el metodo OBS/GPTQ, produciendo un checkpoint de 3,366 GB (6,69 bits por peso) que mantiene una divergencia KL de 0,002537 frente al modelo BF16 en WikiText-2 y un 97,09 % de acuerdo top-1. Las proyecciones de atencion y MLP se cuantizan a 6 bits, mientras que los embeddings y la cabeza LM (atados) permanecen a 8 bits y las RMSNorms en BF16.

Su relevancia radica en que permite ejecutar un modelo de 4B con contexto nativo de 262.144 tokens en equipos con Apple Silicon, con una perdida de calidad minima respecto al modelo original, y con licencia Apache 2.0 que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3), 36 capas, GQA (32 Q / 8 KV) |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | 6-bit MLX affine (grupo 64, OBS/GPTQ); variantes 8-bit, 4-bit y 3-bit del mismo autor |
| Idiomas soportados | No disponible (la model card del upstream menciona mejoras en cobertura multilingue de conocimiento long-tail, sin listado concreto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Instruct-2507 es un transformer causal denso de 36 capas con atencion de consulta agrupada (GQA), 32 cabezas de consulta y 8 de clave/valor, entrenado en dos fases: preentrenamiento y post-entrenamiento. La version 2507 corresponde a una actualizacion del modo no-thinking de Qwen3-4B, con mejoras en seguimiento de instrucciones, razonamiento logico, comprension de texto, matematicas, ciencia, codigo y uso de herramientas. No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO.

La cuantizacion de Xylolabs aplica OBS/GPTQ con precision mixta: proyecciones de atencion (q/k/v/o_proj) y de MLP (gate/up/down_proj) a 6 bits affine con grupo de 64, embeddings de tokens y cabeza LM atados a 8 bits, y RMSNorms en BF16. El checkpoint resultante ocupa 3,366 GB, con 6,69 bits por peso, y fue evaluado mediante divergencia KL y acuerdo top-1 frente al modelo BF16 en tres conjuntos (WikiText-2, chat y held-out).

## Capacidades

- Generacion de texto conversacional en modo no-thinking (el modelo no emite bloques de etiquetas think; no requiere `enable_thinking=False`).
- Seguimiento de instrucciones y comprension de texto, con mejoras notables frente a la version anterior de Qwen3-4B.
- Razonamiento logico y matematicas, con avances sustanciales en tareas como AIME25 y ZebraLogic.
- Generacion de codigo y soporte multilingue de programacion (evaluado en MultiPL-E y LiveCodeBench).
- Uso de herramientas (tool calling / function calling).
- Comprension de contexto largo de hasta 262.144 tokens.
- Capacidades multilingues mejoradas en conocimiento long-tail (sin listado explicito de idiomas).
- No dispone de vision ni audio segun la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 262.144 tokens, lo que permite mantener historiales largos y documentacion de referencia sin truncar.
- Generacion de codigo en produccion: soporta tool calling y generacion de codigo multilingue, adecuado para integrarse en asistentes de IDE o pipelines de revision de codigo.
- Asistentes de razonamiento y resolucion de problemas matematicos: sus resultados en AIME25 (47,4) y ZebraLogic (80,2) lo hacen util para tutoria o verificacion de pasos logicos.
- Procesamiento de documentos largos en local: con 262K de contexto y ejecucion en Apple Silicon, permite resumir o consultar contratos, informes o bases de codigo extensas sin enviar datos a la nube.
- Agentes multi-paso: el soporte de tool calling y el contexto amplio facilitan la orquestacion de tareas con varias llamadas a herramientas.
- Despliegue en portatiles Mac: al ocupar 3,366 GB en 6 bits, cabe en equipos con 8-16 GB de memoria unificada, habilitando inferencia local sin GPU dedicada.
- Generacion de texto creativo y redaccion: la mejora en tareas subjetivas y abiertas (Creative Writing v3: 83,5) lo hace apto para borradores y contenido editorial.

## Benchmarks y rendimiento

Resultados del modelo base Qwen3-4B-Instruct-2507 (BF16) frente a alternativas, segun la model card upstream:

| Benchmark | GPT-4.1-nano | Qwen3-30B-A3B Non-Thinking | Qwen3-4B Non-Thinking | Qwen3-4B-Instruct-2507 |
|---|---:|---:|---:|---:|
| MMLU-Pro | 62,8 | 69,1 | 58,0 | **69,6** |
| MMLU-Redux | 80,2 | 84,1 | 77,3 | **84,2** |
| GPQA | 50,3 | 54,8 | 41,7 | **62,0** |
| SuperGPQA | 32,2 | 42,2 | 32,0 | **42,8** |
| AIME25 | 22,7 | 21,6 | 19,1 | **47,4** |
| HMMT25 | 9,7 | 12,0 | 12,1 | **31,0** |
| ZebraLogic | 14,8 | 33,2 | 35,2 | **80,2** |
| LiveBench 20241125 | 41,5 | 59,4 | 48,4 | **63,0** |
| LiveCodeBench v6 | 31,5 | 29,0 | 26,4 | **35,1** |
| MultiPL-E | 76,3 | 74,6 | 66,6 | **76,8** |
| Aider-Polyglot | 9,8 | **24,4** | 13,8 | 12,9 |
| IFEval | 74,5 | **83,7** | 81,2 | 83,4 |
| Arena-Hard v2 | 15,9 | 24,8 | 9,5 | **43,4** |
| Creative Writing v3 | 72,7 | 68,1 | 53,6 | **83,5** |

Fidelidad de la cuantizacion 6-bit frente al BF16 (step=1024):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 4,274 | 0,000614 | 98,63 | 0,000708 | 98,69 | 0,000567 | 98,96 | 7/7 |
| **MLX 6-bit** | 3,366 | 0,002537 | 97,09 | 0,002420 | 97,57 | 0,002365 | 97,41 | 7/7 |
| MLX 4-bit | 2,318 | 0,061853 | 87,95 | 0,051801 | 88,94 | 0,055271 | 88,92 | 7/7 |
| MLX 3-bit | 2,039 | 0,115213 | 85,83 | 0,116386 | 85,57 | 0,104573 | 86,02 | 6/7 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 3,366 GB de pesos en 6 bits; con overhead de contexto y KV cache conviene reservar al menos 5-6 GB para contextos moderados. El contexto de 262K requiere memoria adicional significativa.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra), ya que el formato MLX esta disenado para el framework MLX de Apple.
- Cabe en consumer GPU: si, en Mac con memoria unificada de 8 GB o superior; no es compatible con GPUs NVIDIA o AMD en su formato actual.
- Opciones de despliegue: `mlx-lm` (libreria oficial de MLX para modelos de lenguaje). No es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversion previa.
- Latencia y throughput: no disponibles en la informacion proporcionada. El modelo ocupa 3,366 GB y esta optimizado para ejecucion en Apple Silicon, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Instruct-2507-MLX-6bit | 4,0B | 262.144 | Apache 2.0 | MLX safetensors | Cuantizacion 6-bit para Apple Silicon |
| Qwen/Qwen3-4B-Instruct-2507 (BF16) | 4,0B | 262.144 | Apache 2.0 | safetensors | Modelo original sin cuantizar |
| Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit | 4,0B | 262.144 | Apache 2.0 | MLX safetensors | 4,274 GB, mayor fidelidad (KL 0,000614) |
| Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit | 4,0B | 262.144 | Apache 2.0 | MLX safetensors | 2,318 GB, menor fidelidad (KL 0,061853) |
| GPT-4.1-nano | no disponible | no disponible | Propietaria | API | Referencia en benchmarks; MMLU-Pro 62,8 frente a 69,6 |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; como todo modelo de lenguaje, puede reflejar sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion: presente, como en cualquier LLM; la cuantizacion 6-bit introduce una divergencia KL de 0,002537 respecto al BF16, lo que puede amplificar ligeramente errores en tareas sensibles.
- Limitaciones de contexto o idioma: el contexto nativo es de 262.144 tokens, pero el uso de contextos muy largos incrementa el consumo de memoria y puede degradar la calidad. No se lista oficialmente el conjunto de idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, conviene revisar los terminos del modelo base Qwen3-4B-Instruct-2507.
- Caveats para produccion: el formato MLX solo funciona en Apple Silicon; no es portable a GPUs NVIDIA/AMD sin reconversion. La cuantizacion 6-bit esta orientada a equipos con memoria limitada; para maxima fidelidad se recomienda la variante 8-bit. El modelo es de modo no-thinking y no genera bloques de etiquetas think, por lo que no debe esperarse razonamiento explicito en la salida.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-3bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-instruct-2507-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Paper arXiv: https://arxiv.org/abs/2505.09388
