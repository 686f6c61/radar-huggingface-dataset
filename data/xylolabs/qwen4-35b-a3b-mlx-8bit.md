# Xylolabs/Qwen4-35B-A3B-MLX-8bit

## Resumen
Qwen4-35B-A3B-MLX-8bit es una cuantizacion en 8 bits del modelo Qwen4-35B-A3B de Alibaba (familia Qwen), realizada por Xylolabs para el ecosistema MLX de Apple (mlx-lm y oMLX). El modelo base es texto generativo con arquitectura Mixture of Experts (MoE) y 35B de parametros totales con 3B activos por token, heredando la arquitectura Qwen4, que combina atencion lineal y atencion dispersa (sparse attention) mas embeddings n-gram para reducir el coste de cache en secuencias largas.

El problema que resuelve esta cuantizacion es el consumo de memoria: el peso en BF16 resulta inviable en equipos Apple Silicon, y la version MLX-8bit reduce el repositorio a 60,26 GB, permitiendo ejecucion local en Mac Studio con 128 o 256 GB de memoria unificada con contexto de hasta 128K o 256K tokens. Incluye ademas un drafter MTP en 8 bits (model-mtp.safetensors, 913 MB) para decodificacion especulativa.

Es relevante porque muestra la viabilidad de desplegar un MoE de 35B en hardware de escritorio de Apple con degradacion de precision medible y acotada (KL de 0,0269 en WikiText-2, 93,37% de acuerdo top-1 frente al BF16 de referencia), y porque el modelo base presume de ventana nativa de 1.000.000 de tokens y capacidades agenticas de largo horizonte.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) Qwen4, hibrido de atencion lineal y atencion dispersa; weights `qwen4_moe` |
| Parametros totales | 35B (segun nombre e ID: A3B = 3B activos) |
| Parametros activos | 3B |
| Longitud de contexto | Ventana nativa del modelo base: 1.000.000 de tokens. Reportado en card para hardware: 128K (Mac Studio M5 Max, 128 GB) y 256K (Mac Studio M5 Ultra, 256 GB) |
| Tipos de cuantizacion | 8 bits (MLX). Xylolabs publica tambien versiones 6, 4 y 3 bits con distinto tamano |
| Idiomas soportados | No disponible (la model card menciona pruebas en coreano, codigo y prosa) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX). Drafter MTP: `model-mtp.safetensors` (913 MB, 76 tensores `mtp.*`) |
| Tamano del repo | 60,26 GB (60.3 GB) |
| Libreria / runtime | mlx (requiere `mlx >= 0.32.5` y `mlx-lm` con soporte Qwen4, PR #2140), oMLX >= 0.8.6rc1 |
| Modelo base | Qwen/Qwen4-35B-A3B (revision `e45bb9529f`) |
| Descargas / likes | 2.546 descargas, 1 like |

## Arquitectura y entrenamiento
La familia Qwen4 emplea un diseno hibrido: atencion lineal combinada con atencion dispersa y embeddings n-gram. Segun la model card del base, este diseno reduce drasticamente el footprint de la cache KV y acelera la inferencia en secuencias largas, habilitando 1.000.000 de tokens de contexto nativos sin coste adicional de computo ni de memoria por los embeddings n-gram. El modelo es MoE: 35B de parametros totales, 3B activos por token, lo que resulta en un coste de computo por token equivalente a un modelo denso de ~3B.

Xylolabs convierte los pesos de texto a MLX y los cuantiza a 8 bits. No se documentan en la informacion disponible la metodologia exacta de cuantizacion (por ejemplo, GPTQ, AWQ, etc.), aunque el repositorio referenciado (`tensix-bfp-gptq`) sugiere el uso de tecnicas GPTQ. Tambien se anade un drafter MTP en 8 bits (multi-token prediction, decodificacion especulativa) con 76 tensores `mtp.*` extraidos de la revision base. Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles; la model card del base solo menciona que el modelo Qwen4-35B-A3B es post-trained y se enfoca en capacidades agenticas de largo horizonte.

## Capacidades
- Generacion de texto conversacional y de proposito general (pipeline: text-generation).
- Razonamiento de largo horizonte y agentico, explícitamente destacado en la familia Qwen4 (workflows de trabajo intelectual, despliegue autoalojado).
- Procesamiento de contexto largo: el base admite hasta 1.000.000 de tokens; en la cuantizacion MLX-8bit la card recomienda 128K (128 GB) o 256K (256 GB).
- Generacion de codigo y prosa (comprobado en el conjunto held-out con coreano, codigo y prosa).
- Decodificacion especulativa mediante el drafter MTP 8-bit incluido.
- Soporte de multiples idiomas (el base es multilingue; los idiomas exactos no se enumeran en la informacion).
- Compatible con mlx-lm y oMLX; el modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed (aunque esta cuantizacion es especifica de MLX).

## Casos de uso
- **Asistente local en Apple Silicon**: en un Mac Studio con 128 GB (M5 Max) se puede servir el modelo 8-bit con ventana de 128K tokens, util para agentes de codigo y conversaciones largas sin salir a la nube. La cuantizacion mantiene 93,37% de acuerdo top-1 con el BF16 de referencia.
- **Agentes de codigo autonomos**: el modelo base prioriza capacidades agenticas de largo horizonte; combinado con 128K-256K de contexto en local, permite tareas de refactorizacion, navegacion de repositorios y edicion multi-archivo en bucles de varios pasos.
- **Procesamiento de documentos extensos**: con atencion lineal/dispersa y cache reducida, el modelo maneja contratos, informes o transcripciones de cientos de miles de tokens sin el coste normalmente asociado a un MoE de 35B.
- **Despliegue air-gapped o con privacidad estricta**: al correr localmente en mlx-lm u oMLX y tener licencia Apache 2.0, encaja en entornos sanitarios, legales o financieros que no pueden enviar datos a APIs externas.
- **Investigacion con decodificacion especulativa**: el drafter MTP de 913 MB permite medir speedups de generacion; util para experimentar con tecnicas de especulacion en MLX.
- **Evaluacion de cuantizaciones**: Xylolabs publica comparativas de 3/4/6/8 bits con KL y top-1; util para investigadores que estudian el trade-off tamano-precision en MoE.
- **Generacion de codigo asistida en local**: para tareas de autocompletado, explicacion y test generation, aprovechando el MoE con 3B activos y la baja latencia relativa.

## Benchmarks y rendimiento
Xylolabs publica metricas de fidelidad respecto al BF16 de referencia (no benchmarks de tarea como MMLU o HumanEval):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Held-out KL | Held-out top-1 | 7-Q check |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Xylolabs MLX-8bit** | 60,26 GB | 0,026875 | 93,37% | 0,012320 | 0,027814 | 94,05% | 7/7 |
| Xylolabs MLX-6bit | 47,09 GB | 0,029675 | 93,21% | 0,015203 | 0,033112 | 93,65% | 7/7 |
| Xylolabs MLX-4bit | 35,73 GB | 0,053613 | 90,36% | 0,031849 | 0,063852 | 91,72% | 6/7 |
| Xylolabs MLX-3bit | 28,67 GB | 0,116015 | 86,54% | 0,066542 | 0,156930 | 86,83% | 7/7 |

Evaluaciones: WikiText-2 (80 chunks), Chat (40 chunks) y Held-out Korean/code/prose (40 chunks). El "7-Q check" es una comprobacion de 7 preguntas; la respuesta final es la que se puntua. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- **Memoria recomendada**: el archivo pesa 60,26 GB; la card indica que no cabe en MacBook Pro/Mac Studio con 64 GB de memoria unificada.
- **Mac Studio M5 Max (128 GB)**: cabe con 128K de contexto.
- **Mac Studio M5 Ultra (256 GB)**: cabe con 256K de contexto.
- **MacBook Pro (M4/M5 Max, 48 GB)**: no cabe.
- **GPU de servidor**: no hay datos sobre NVIDIA; el formato MLX es especifico de Apple Silicon (Metal).
- **Despliegue**: `mlx_lm.generate` (mlx-lm con PR #2140 para Qwen4) y `omlx serve` con `mtp_enabled = true` en oMLX >= 0.8.6rc1.
- **Requisitos de software**: `mlx >= 0.32.5`.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Tamano repo | Licencia | Precis. / runtime |
|---|---|---|---|---|---|
| Xylolabs Qwen4-35B-A3B-MLX-8bit | 35B totales / 3B activos | 1.000.000 nativo; 128K-256K en la card | 60,26 GB | Apache 2.0 | MLX 8-bit |
| Xylolabs Qwen4-35B-A3B-MLX-6bit | 35B / 3B | Idem | 47,09 GB | Apache 2.0 | MLX 6-bit |
| Xylolabs Qwen4-35B-A3B-MLX-4bit | 35B / 3B | Idem | 35,73 GB | Apache 2.0 | MLX 4-bit |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B | 1.000.000 | No disponible | Apache 2.0 | BF16, Hugging Face Transformers, vLLM, SGLang, TokenSpeed |

Otras alternativas de modelo base (por ejemplo, MoE industriales como Qwen3-MoE o Mixtral) no aparecen en la informacion disponible; no se realizan comparaciones adicionales.

## Limitaciones y advertencias
- **Cuantizacion**: la cuantizacion 8-bit introduce una divergencia medible frente al BF16 (KL 0,026875 en WikiText-2, 93,37% de acierto top-1). Tareas sensibles a precision pueden degradarse; Xylolabs sugiere 6/8 bits como equilibrio y advierte de caida notable en 4 y 3 bits (especialmente 7-Q check).
- **Solo Apple Silicon**: los pesos estan en formato MLX; no se pueden cargar directamente en vLLM, SGLang o llama.cpp. Requiere `mlx >= 0.32.5` y una version de `mlx-lm` con soporte Qwen4 (PR #2140), lo que implica dependencia de codigo no fusionado.
- **Memoria**: no cabe en equipos por debajo de 96-128 GB unificados; la propia card lo declara inviable en 64 GB.
- **Modelo base text-only**: la cuantizacion es solo de texto; no hay soporte de vision, audio ni multimodal.
- **Idiomas**: la model card no enumera los idiomas soportados por el base; la evaluacion held-out incluye coreano, pero no se detalla la cobertura completa.
- **Sesgos y alucinaciones**: no se documentan en la informacion disponible; hereda los del modelo base (no especificados en la card).
- **Licencia Apache 2.0**: permisiva para uso comercial; el repo conserva el archivo LICENSE y declara que la conversion y cuantizacion son obra de Xylolabs sobre el base de Qwen.
- **Reproducibilidad**: el base se referencia con revision `e45bb9529f`; versiones futuras del base o del PR #2140 pueden cambiar el comportamiento.
- **Compromiso de contexto**: el maximo de 1.000.000 es del base; en la cuantizacion MLX-8bit la card solo confirma 128K y 256K segun memoria, no promete el millon completo.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen4-35b-a3b-mlx-8bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm (PR #2140: https://github.com/ml-explore/mlx-lm/pull/2140)
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (inferencia gestionada del base): https://www.qwencloud.com/models/qwen4-35b-a3b
- BENCHMARKS.md y accuracy-by-size.csv: en la raiz del repo de Hugging Face
