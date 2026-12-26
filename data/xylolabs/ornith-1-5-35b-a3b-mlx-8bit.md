# Xylolabs/Ornith-1.5-35B-A3B-MLX-8bit

## Resumen

Ornith-1.5-35B-A3B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Ornith-1.5-35B-A3B, publicado por Xylolabs a partir de los pesos BF16 de ornith-ai. Esta pensado para ejecutar inferencia local de texto en Apple Silicon mediante la libreria `mlx-lm` (y el servidor `omlx`), aprovechando la aceleracion hardware de los chips M de Apple.

El modelo base emplea una arquitectura MoE (qwen3_5_moe) con 35.000 millones de parametros totales y unos 3.000 millones activos por token, segun la nomenclatura del identificador. La version cuantizada ocupa 37,734 GB y reproducE la eleccion de siguiente token del modelo BF16 en un 94,7 % de los casos, con una divergencia KL media de 0,0173 frente a BF16 sobre WikiText-2, texto de chat y texto reservado.

Su relevancia radica en que acerca un modelo MoE de gran tamano a equipos Mac de consumo (un Mac de 64 GB puede ejecutar el modelo con una ventana de 32K) manteniendo una fidelidad alta respecto al modelo original. Ademas, ofrece decodificacion especulativa MTP mediante `omlx >= 0.8.6rc1`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen3_5_moe`) |
| Parametros totales | 35B (segun identificador; recuento sin verificar) |
| Parametros activos | 3B (segun identificador; recuento sin verificar) |
| Longitud de contexto | 32K segun el autor (con 64 GB de memoria en Mac) |
| Tipos de cuantizacion | 8 bits (MLX); existen variantes 3, 4 y 6 bits de Xylolabs |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (37,734 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento a 8 bits realizada por Xylolabs sobre los pesos BF16 de ornith-ai/Ornith-1.5-35B-A3B. El tag `qwen3_5_moe` indica una arquitectura de mezcla de expertos del linaje Qwen3, con aproximadamente 35B de parametros totales y 3B activos. La cuantizacion se ha calibrado especificamente para el runtime MLX, y la ficha compara la fidelidad de distintas profundidades de bits.

No se dispone en la informacion proporcionada de detalles sobre el preentrenamiento (numero de tokens, composicion del corpus, tecnicas de alineamiento como RLHF o DPO) del modelo base ornith-ai/Ornith-1.5-35B-A3B. Se menciona soporte para decodificacion especulativa MTP (multi-token prediction) cuando se ejecuta con `omlx >= 0.8.6rc1` y `mtp_enabled = true`.

## Capacidades

- Generacion de texto y conversacion multi-turno (tags `text-generation`, `conversational`).
- Razonamiento y respuesta a instrucciones propias de un modelo MoE de 35B.
- Inferencia local optimizada para Apple Silicon mediante `mlx-lm` y `omlx`.
- Decodificacion especulativa MTP para reducir latencia.
- Idiomas soportados: no disponibles (el modelo base declara aplicaciones conversacionales generales).
- No se documenta soporte explicito de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistencia de codigo local en Mac: ejecutable con `mlx_lm.generate` o `omlx serve` y consumible por agentes de programacion compatibles con API local, aprovechando la ventana de 32K para contexto de repositorio.
- Chat conversacional privado: el modelo corre completamente en el dispositivo, idoneo para procesar texto sensible sin salida a la nube.
- Procesamiento y resumen de documentos largos: la ventana de 32K permite resumir informes, contratos o articulos extensos en un Mac de 64 GB.
- Prototipado de pipelines RAG locales: sirve como generador final en arquitecturas de recuperacion donde la confidencialidad y la ausencia de coste por token son criticas.
- Evaluacion de modelos MoE para investigacion: comparar la fidelidad 8-bit frente al BF16 original (KL 0,0173, Top-1 94,7 %) permite estudiar el impacto de la cuantizacion en tareas generativas.
- Generacion de contenido en entornos sin GPU dedicada: uso en portatiles y equipos de escritorio con chip M y 64 GB de memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La ficha si ofrece metricas de fidelidad de cuantizacion frente al BF16, medidas sobre WikiText-2, texto de chat y texto reservado:

| Pesos | Tamano (GB) | KL media | Top-1 medio |
|---|---:|---:|---:|
| Xylolabs MLX 3-bit | 17,601 | 0,1017 | 87,4 % |
| Xylolabs MLX 4-bit | 22,298 | 0,0415 | 92,0 % |
| ornith-ai MLX 6-bit | 28,169 | 0,0296 | 93,0 % |
| Xylolabs MLX 6-bit | 29,074 | 0,0215 | 94,1 % |
| Xylolabs MLX 8-bit | 37,734 | 0,0173 | 94,7 % |

Las variantes 3-bit y 4-bit de Xylolabs se sitúan por debajo de 4,5 bpw.

## Requisitos de hardware

- Memoria: los pesos ocupan 37,734 GB; un Mac con 64 GB de memoria unificada permite 32K de contexto segun el autor.
- Hardware: exclusivamente Apple Silicon (formato MLX); no es ejecutable en GPU NVIDIA ni AMD sin conversion.
- Encaje en equipamiento de consumo: si, en Mac Studio y MacBook Pro con 64 GB o mas; los modelos de 36 GB seran insuficientes para la version 8-bit.
- Opciones de despliegue: libreria `mlx-lm` (`mlx_lm.generate`) y servidor `omlx` (`omlx serve`) con `mtp_enabled = true` para decodificacion especulativa (requiere `omlx >= 0.8.6rc1`).
- Latencia y throughput: no disponibles numericamente; se recomienda decodificacion MTP para reducir latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs Ornith-1.5-35B-A3B-MLX-8bit | 35B (3B activos) | 32K | MIT | MLX 8-bit | Top-1 94,7 % frente a BF16 |
| Xylolabs Ornith-1.5-35B-A3B-MLX-6bit | 35B (3B activos) | no disponible | MIT | MLX 6-bit | 29,074 GB; Top-1 94,1 % |
| Xylolabs Ornith-1.5-35B-A3B-MLX-4bit | 35B (3B activos) | no disponible | MIT | MLX 4-bit | 22,298 GB; Top-1 92,0 % |
| ornith-ai Ornith-1.5-35B-A3B | 35B (3B activos) | no disponible | no disponible en esta ficha | BF16 | Modelo original |

## Limitaciones y advertencias

- Cuantizacion a 8 bits: existe una divergencia medible frente a BF16 (KL media 0,0173), con aproximadamente un 5,3 % de discrepancias en la eleccion de siguiente token; en tareas sensibles a precision (generacion de codigo muy largo, matematicas exactas) puede degradar resultados frente al original.
- Dependencia de Apple Silicon: al estar en formato MLX, no se ejecuta en GPUs NVIDIA/AMD ni en servicios de despliegue estandar (vLLM, TGI, llama.cpp).
- Requisitos de memoria elevados: 37,734 GB de pesos mas KV cache impiden la ejecucion en Mac de 32 GB o menos y restringen la ventana efectiva de contexto.
- Idiomas soportados no documentados: no se especifica la cobertura multilingue del modelo base, por lo que el uso en idiomas distintos del ingles debe validarse.
- Alucinacion: no se aportan evaluaciones de veracidad; aplicar salvaguardas habituales en produccion.
- Licencia MIT: permisiva para uso comercial, pero solo cubre esta cuantizacion; verificar los terminos del modelo base ornith-ai/Ornith-1.5-35B-A3B.
- El recuento de parametros indicado en el identificador no esta verificado por el publicador de esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-3bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/ornith-1.5-35b-a3b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-8bit/blob/main/BENCHMARKS.md
