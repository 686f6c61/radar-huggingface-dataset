# Xylolabs/ERNIE-5.5-Flash-Preview-GGUF

## Resumen

ERNIE-5.5-Flash-Preview-GGUF es la cuantización en formato GGUF del modelo ERNIE-5.5-Flash-Preview desarrollado por Baidu, publicada por Xylolabs. Se trata de un modelo de lenguaje de arquitectura MoE (mixture of experts) con 279.591.615.959 parámetros totales (aproximadamente 279,6 mil millones), orientado a generación de texto y conversación. Su relevancia radica en que permite ejecutar en llama.cpp un modelo de escala frontier que originalmente se distribuye en pesos FP8, algo históricamente reservado a infraestructura de centro de datos.

La conversión incluye varios niveles de cuantización (desde MXFP4-BF16 hasta IQ1_M) con matrices de importancia (imatrix) para preservar la fidelidad en los niveles más agresivos, y prescinde de la "DSpark draft head" del modelo original. Requiere una compilación específica de llama.cpp (PR #31925, commit `7d9d5c35`).

El modelo soporta inglés y chino, se distribuye bajo licencia Apache 2.0 y está pensado para despliegues que van desde una única RTX PRO 6000 Blackwell (96 GB) hasta configuraciones con varias GPUs H200/B200/B300 o Mac Studio con memoria unificada de hasta 512 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer; pesos originales en FP8 |
| Parámetros totales | 279.591.615.959 (~279,6 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | hasta 1M tokens (según hardware, KV cache f16); 32K en RTX PRO 6000, 256K en DGX Spark / Mac Studio M5 Max / B200, 1M en H200 / B300 / Mac Studio M5 Ultra |
| Tipos de cuantización | MXFP4-BF16 (expertos enrutados MXFP4, resto BF16), Q3_K_M, IQ3_XXS, Q2_K, IQ2_XXS, IQ1_M; imatrix incluida |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (multiparte, 5 archivos por cuantización); pesos originales FP8 |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE), según indican las etiquetas y la estructura de pesos (expertos enrutados cuantizados de forma independiente al resto de tensores). Los pesos originales de Baidu se distribuyen en FP8; Xylolabs ha realizado la conversión a GGUF manteniendo los expertos enrutados en MXFP4 tal como se publicaron, con normas y tensores pequeños en F32 y el resto en BF16 para la variante de mayor fidelidad. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La innovación técnica destacable de esta publicación es el pipeline de cuantización con importance matrix (imatrix), que permite niveles IQ1_M a Q3_K_M con divergencia KL controlada, y la preservación exacta de los valores FP8 originales en la variante MXFP4-BF16. La model card indica que se ha eliminado la "DSpark draft head" del modelo original, por lo que no se dispone de decodificación especulativa con ese cabezal en esta distribución.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta a instrucciones en inglés y chino.
- Compatibilidad con endpoints (`endpoints_compatible` en las etiquetas de Hugging Face).
- Ejecución local mediante llama.cpp con soporte de plantilla de chat (`--jinja --chat-template-file`).
- Contexto extenso: hasta 1M tokens con KV cache f16 en hardware de 141 GB o más (H200, B300, Mac Studio M5 Ultra).
- No se dispone de información sobre soporte explícito de tool calling, function calling, agentes, visión, audio o modo de razonamiento extendido en la información proporcionada.

## Casos de uso

- Asistencia conversacional bilingüe (inglés/chino): el modelo puede gestionar diálogos multi-turno con contexto de hasta 256K tokens en un DGX Spark o Mac Studio M5 Max, adecuado para atención al cliente en mercados asiáticos y angloparlantes.
- Análisis de documentos largos: con 1M tokens de contexto en una H200 o B300, permite resumir o extraer información de contratos, informes o bases de código extensas en una sola pasada.
- Despliegue en estación de trabajo con GPU única: la variante IQ2_XXS (82,8 GB) cabe en una RTX PRO 6000 Blackwell de 96 GB con 32K de contexto, lo que habilita prototipado local de un modelo de ~280B parámetros.
- Inferencia en hardware Apple: Q2_K (108,2 GB) cabe en un Mac Studio M5 Max de 128 GB con 256K de contexto, útil para equipos de investigación sin acceso a GPUs de centro de datos.
- Servicio self-hosted con llama-server: la compatibilidad con endpoints permite montar una API interna compatible con el ecosistema OpenAI sobre llama.cpp, con control total de datos.
- Experimentación con cuantización extrema: la disponibilidad de IQ1_M (73 GB) e imatrix permite estudiar el compromiso entre tamaño y calidad (KL de 1,119 en WikiText-2) en entornos con memoria muy limitada.
- Evaluación comparativa de cuantizaciones: los datos de KL y top-1 publicados por nivel permiten seleccionar el punto óptimo de calidad/memoria para un hardware concreto antes de desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card incluye métricas de fidelidad de cuantización frente a los pesos originales:

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q3_K_M | 138,51 GB | 0,159302 | 88,93% | 0,034455 | 93,82% | 0,064832 | 91,10% |
| IQ3_XXS | 127,23 GB | 0,225180 | 86,94% | 0,050677 | 92,61% | 0,101372 | 87,88% |
| Q2_K | 108,21 GB | 0,451899 | 80,26% | 0,099800 | 88,94% | 0,197415 | 83,57% |
| IQ2_XXS | 82,84 GB | 0,781156 | 72,97% | 0,251677 | 84,04% | 0,370447 | 78,00% |
| IQ1_M | 72,97 GB | 1,119074 | 66,62% | 0,404082 | 79,51% | 0,622966 | 70,45% |

## Requisitos de hardware

- VRAM/memoria estimada según archivo: IQ1_M 72,97 GB; IQ2_XXS 82,84 GB; Q2_K 108,21 GB; IQ3_XXS 127,23 GB; Q3_K_M 138,51 GB; MXFP4-BF16 162,20 GB. Añadir el KV cache (f16) según contexto.
- GPU recomendadas por la model card: RTX PRO 6000 Blackwell (96 GB) con IQ2_XXS y 32K de contexto; una H200 (141 GB) con Q2_K y 1M de contexto; una B200 (192 GB) con MXFP4-BF16 y 256K; una B300 (288 GB) con MXFP4-BF16 y 1M.
- Memoria unificada: DGX Spark (128 GB) y Mac Studio M5 Max (128 GB) con Q2_K y 256K; Mac Studio M5 Ultra (256 GB y 512 GB) con MXFP4-BF16 y 1M.
- Offload a CPU: `--n-cpu-moe 43` mantiene los pesos de expertos en RAM del sistema (97,9 GB con Q2_K), lo que permite ejecutar en configuraciones con menos VRAM que el tamaño del archivo.
- Despliegue: exclusivamente llama.cpp, compilado desde el PR #31925 (commit `7d9d5c35`), con `llama-server`, `--jinja`, plantilla de chat y `-ngl 99`. No se mencionan otras opciones (vLLM, TGI, Ollama) en la información disponible.
- Latencia y throughput: no disponibles (la model card indica que las estimaciones de hardware se basan en tamaño de archivo más KV cache, no en velocidades medidas).

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas del modelo base en la información proporcionada, por lo que la comparación se limita a características estructurales.

| Modelo | Parámetros totales | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview (GGUF, esta ficha) | ~279,6B (MoE) | hasta 1M | Apache 2.0 | GGUF multiparte, llama.cpp (PR #31925) |
| baidu/ERNIE-5.5-Flash-Preview (original) | ~279,6B (MoE) | no disponible | Apache 2.0 | FP8, incluye DSpark draft head |
| Alternativas de escala similar | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información disponible modelos comparables de terceros con datos verificables de parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- Idiomas: solo inglés y chino; el rendimiento en castellano u otras lenguas no está garantizado ni documentado.
- Riesgo de alucinación: inherente a los modelos generativos; no se han publicado evaluaciones de factualidad.
- Fidelidad de cuantización: los niveles IQ2_XXS e IQ1_M presentan divergencia KL elevada (0,78 y 1,12 en WikiText-2) y top-1 del 72,97% y 66,62%, respectivamente; pueden degradar la calidad de forma notable frente al modelo original.
- Dependencia de una compilación no fusionada de llama.cpp: requiere el PR #31925 y un commit concreto; la compatibilidad futura no está garantizada.
- Ausencia de la DSpark draft head: no se dispone de decodificación especulativa en esta distribución, lo que puede afectar al throughput frente al modelo original.
- Parámetros activos desconocidos: no se puede estimar con precisión el coste computacional por token ni el throughput esperado.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia de la release de Baidu; verificar términos del modelo base para cualquier restricción adicional.
- Repositorio de 687,8 GB: requiere almacenamiento considerable y descarga de múltiples partes por cuantización.
- Sin datos de benchmarks de tareas ni de sesgos: no es posible evaluar el rendimiento real en producción más allá de las métricas de fidelidad de cuantización.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/Xylolabs/ERNIE-5.5-Flash-Preview-GGUF
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Pull request de llama.cpp requerido: https://github.com/ggml-org/llama.cpp/pull/31925
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Gráfica de KL medio por tamaño: https://huggingface.co/Xylolabs/ERNIE-5.5-Flash-Preview-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Gráfica de top-1 por tamaño: https://huggingface.co/Xylolabs/ERNIE-5.5-Flash-Preview-GGUF/resolve/main/accuracy-top1-dark.png
