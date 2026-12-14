# Xylolabs/ERNIE-5.5-Flash-Preview-GGUF

## Resumen

ERNIE-5.5-Flash-Preview-GGUF es la conversión a formato GGUF del modelo ERNIE-5.5-Flash-Preview de Baidu, publicada por Xylolabs. Se trata de un modelo de mezcla de expertos (MoE) de gran escala, con 279.591.615.959 parámetros totales según los metadatos del Hub, orientado a generación de texto y conversación en inglés y chino. Su relevancia radica en que permite ejecutar un modelo de casi 280.000 millones de parámetros en hardware local o de un solo nodo mediante cuantización agresiva, algo impensable con los pesos originales en FP8.

El repositorio ofrece seis niveles de cuantización que van desde los 162,20 GB del MXFP4-BF16 hasta los 72,97 GB del IQ1_M, todos divididos en cinco partes. La model card documenta con detalle la pérdida de fidelidad frente a los pesos originales mediante divergencia KL y acuerdo top-1, lo que facilita elegir el compromiso entre tamaño y calidad. La licencia Apache 2.0, heredada del release de Baidu, permite uso comercial sin restricciones adicionales.

La conversión requiere una compilación específica de llama.cpp (pull request #31925, commit 7d9d5c35) y prescinde de la cabeza draft DSpark del modelo original. No existe aún adaptador para MLX, por lo que el despliegue en Apple Silicon debe hacerse vía llama.cpp con memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), según tag `moe` |
| Parametros totales | 279.591.615.959 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1M tokens (según tabla de hardware con KV en f16); 32K–256K en configuraciones menores |
| Tipos de cuantizacion | MXFP4-BF16 (mixta), Q3_K_M, IQ3_XXS, Q2_K, IQ2_XXS, IQ1_M |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (5 partes por cuantización) + importance matrix `.imatrix` |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos, tal como indica el tag `moe` y la referencia a `ernie5_5_moe` en la model card. Los pesos originales se publicaron en FP8 y con los expertos enrutados en MXFP4; la conversión de Xylolabs preserva esa estructura: en el fichero MXFP4-BF16 los expertos enrutados mantienen MXFP4, las normas y tensores pequeños pasan a F32 y el resto a BF16 con los valores FP8 exactos. El repositorio no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación técnica más destacable del release original es la cabeza draft DSpark, que la conversión GGUF elimina explícitamente ("without the DSpark draft head"), por lo que no se dispone de decodificación especulativa integrada en este formato. La cuantización se realizó con una importance matrix (`.imatrix`, 1,10 GB) generada por Xylolabs y aplicada a los niveles IQ1_M hasta Q3_K_M, lo que mejora la fidelidad de las cuantizaciones de baja precisión.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y chino.
- Razonamiento y respuesta a instrucciones, según el pipeline `text-generation` y el tag `conversational`.
- Ejecución local mediante llama.cpp con soporte de plantilla de chat Jinja (`--jinja --chat-template-file`).
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere integración con APIs compatibles con OpenAI.
- Capacidad de contexto largo: hasta 1M tokens con KV en f16 en hardware de 256 GB o más.
- No se documentan capacidades de visión, audio, tool calling ni modo thinking en la información disponible.

## Casos de uso

- Asistencia conversacional bilingüe inglés-chino: el modelo cubre ambos idiomas de forma nativa, adecuado para atención al cliente en mercados asiáticos y occidentales con un único despliegue.
- Procesamiento de documentos extensos: con hasta 1M tokens de contexto en un Mac Studio M5 Ultra o un B300, permite analizar contratos, informes o bases de código completas en una sola pasada.
- Despliegue en estación de trabajo con GPU única: el fichero IQ2_XXS (82,8 GB) cabe en una RTX PRO 6000 Blackwell de 96 GB con 32K de contexto, habilitando inferencia local de un modelo de 280B parámetros.
- Servicio de inferencia en un solo H200: el Q2_K (108,2 GB) con 1M de contexto permite montar un endpoint de generación de texto de gran contexto en una GPU de 141 GB.
- Investigación y evaluación de cuantizaciones: la tabla de KL y top-1 por nivel permite estudiar el impacto de la cuantización en modelos MoE masivos con datos reproducibles.
- Prototipado en Apple Silicon: con 128 GB de memoria unificada (Mac Studio M5 Max o DGX Spark) se puede ejecutar el Q2_K con 256K de contexto, útil para equipos sin acceso a GPUs de datacenter.
- Offload híbrido CPU-GPU: con `--n-cpu-moe 43` se mantienen 97,9 GB de pesos de expertos en RAM del sistema con el Q2_K, permitiendo ejecutar el modelo en configuraciones con VRAM limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo aporta métricas de fidelidad de cuantización frente a los pesos originales:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q3_K_M | 138,51 GB | 0,159302 | 88,93% | 0,034455 | 93,82% | 0,064832 | 91,10% |
| IQ3_XXS | 127,23 GB | 0,225180 | 86,94% | 0,050677 | 92,61% | 0,101372 | 87,88% |
| Q2_K | 108,21 GB | 0,451899 | 80,26% | 0,099800 | 88,94% | 0,197415 | 83,57% |
| IQ2_XXS | 82,84 GB | 0,781156 | 72,97% | 0,251677 | 84,04% | 0,370447 | 78,00% |
| IQ1_M | 72,97 GB | 1,119074 | 66,62% | 0,404082 | 79,51% | 0,622966 | 70,45% |

## Requisitos de hardware

- VRAM/RAM estimada: desde 72,97 GB (IQ1_M) hasta 162,20 GB (MXFP4-BF16), más la caché KV en f16 según el contexto.
- GPU recomendadas: NVIDIA H200 (141 GB) con Q2_K y 1M de contexto; B200 (192 GB) o B300 (288 GB) con MXFP4-BF16 y 256K–1M de contexto; RTX PRO 6000 Blackwell (96 GB) con IQ2_XXS y 32K de contexto.
- Consumer GPU: no cabe en GPUs de consumo convencionales (RTX 4090 de 24 GB); solo es viable con offload parcial de expertos a RAM del sistema mediante `--n-cpu-moe 43` (97,9 GB de expertos en RAM con Q2_K).
- Memoria unificada: Mac Studio M5 Max (128 GB) y DGX Spark (128 GB) ejecutan Q2_K con 256K; Mac Studio M5 Ultra (256 GB o 512 GB) ejecuta MXFP4-BF16 con 1M.
- Opciones de despliegue: exclusivamente llama.cpp compilado desde el PR #31925 (commit 7d9d5c35), con `llama-server` y plantilla de chat Jinja. No hay soporte en vLLM, TGI, Ollama ni MLX documentado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas que permitan una comparación de rendimiento con alternativas. A continuación se comparan únicamente aspectos estructurales con otros modelos MoE de gran escala de los que se tiene información pública general:

| Modelo | Parametros totales | Contexto | Licencia | Formato GGUF disponible |
|---|---:|---|---|---|
| ERNIE-5.5-Flash-Preview (este) | 279,6B | hasta 1M | Apache 2.0 | Sí (Xylolabs) |
| Alternativas MoE de escala similar | no disponible | no disponible | no disponible | no disponible |

No se conocen en la información proporcionada modelos comparables concretos con datos verificables de parámetros, contexto y rendimiento; se indica "no disponible".

## Limitaciones y advertencias

- Solo soporta inglés y chino; no se documenta cobertura de castellano ni de otros idiomas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se aportan evaluaciones de factualidad.
- Las cuantizaciones bajas pierden calidad de forma medible: IQ1_M cae a 66,62% de acuerdo top-1 en WikiText-2 y IQ2_XXS a 72,97%, frente al 88,93% de Q3_K_M.
- Requiere una compilación no estándar de llama.cpp (PR #31925); no funciona con versiones estables ni con otras herramientas de inferencia.
- No incluye la cabeza draft DSpark del modelo original, por lo que se pierde la decodificación especulativa asociada.
- No hay adaptador MLX disponible; el despliegue en Apple Silicon queda limitado a llama.cpp.
- El tamaño del repositorio (687,8 GB) exige almacenamiento considerable y descargas por partes.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los términos del modelo base de Baidu por si hubiera condiciones adicionales no reflejadas en la model card.
- No se documentan capacidades de tool calling, agentes ni modo thinking, lo que limita su uso en pipelines agénticos sin validación previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/ERNIE-5.5-Flash-Preview-GGUF
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Pull request de llama.cpp #31925: https://github.com/ggml-org/llama.cpp/pull/31925
- Commit de llama.cpp requerido: https://github.com/ggml-org/llama.cpp/commit/7d9d5c35117dc67a70fb0ec6e0fb9e104633c158
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/ERNIE-5.5-Flash-Preview-GGUF/blob/main/BENCHMARKS.md
- Gráfica de KL media: https://huggingface.co/Xylolabs/ERNIE-5.5-Flash-Preview-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Gráfica de acuerdo top-1: https://huggingface.co/Xylolabs/ERNIE-5.5-Flash-Preview-GGUF/resolve/main/accuracy-top1-dark.png
- mlx-lm (sin adaptador ernie5_5_moe): https://github.com/ml-explore/mlx-lm/tree/3c5fda5c25b7a0822fbd5db7d4b9223a6f9a18ca/mlx_lm/models
