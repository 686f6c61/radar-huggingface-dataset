# Xylolabs/Pine-1-GGUF

## Resumen

Pine-1 es un modelo de lenguaje multimodal de tipo mezcla de expertos (MoE) desarrollado por Xylolabs, derivado de Qwen4-35B-A3B mediante entrenamiento adicional orientado a razonamiento, codigo y coreano. El modelo lee imagenes, admite una ventana de contexto de 1 millon de tokens e incorpora una cabeza MTP (multi-token prediction) nativa para decodificacion especulativa. Su arquitectura MoE activa solo una fraccion de los parametros totales, lo que reduce el coste computacional por token en inferencia.

Esta ficha corresponde a Pine-1-GGUF, la distribucion cuantizada en formato GGUF para `llama.cpp`, que incluye el proyector multimodal (`mmproj`) y la cabeza MTP como archivos separados. Las cuantizaciones disponibles permiten ejecutar el modelo en GPUs de consumo de gama alta (Q4_K_M, 35,72 GB) o en estaciones con mas memoria (Q8_0, 59,99 GB). El modelo esta publicado bajo licencia Apache-2.0, lo que facilita su uso comercial y su integracion en pipelines propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer multimodal, con cabeza MTP nativa |
| Parametros totales | 56.376.690.560 (aproximadamente 56,4 mil millones segun metadatos del Hub); la model card indica "35B-A3B" |
| Parametros activos | No disponible en detalle (el nombre "35B-A3B" sugiere 3B activos, dato no confirmado en la ficha) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | Q4_K_M, Q8_0, BF16; archivos mmproj Q8_0 y BF16; MTP en Q4_K_M, Q8_0 y BF16; matriz imatrix |
| Idiomas soportados | No disponible (la model card menciona entrenamiento en coreano y evaluaciones en ingles y coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con archivos separados para vision (mmproj) y MTP |

## Arquitectura y entrenamiento

Pine-1 es un modelo MoE derivado de Qwen4-35B-A3B, entrenado por Xylolabs para tareas de razonamiento, generacion de codigo y coreano. La model card indica que el modelo lee imagenes, lo que lo convierte en un modelo multimodal de entrada imagen-texto-salida-texto. Incorpora una cabeza MTP nativa que permite decodificacion especulativa (speculative decoding) con `llama.cpp` mediante los flags `--spec-type draft-mtp --spec-draft-n-max 3`.

La distribucion GGUF preserva la cabeza MTP y el proyector multimodal como archivos independientes. La model card menciona una tabla n-gram de 20B que se lee de disco bajo demanda con el modo `--lazy-mode auto`, lo que reduce la VRAM necesaria en inferencia. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento configurable mediante `reasoning_effort` (`low`, `high`, `xhigh` o `none`).
- Generacion de codigo, con resultados destacados en LiveCodeBench v6 (56,3%) y HumanEval+ (90,4%).
- Razonamiento matematico, con 84,3% en MATH-500 y 85,6% en AIME 26.
- Capacidad multimodal de lectura de imagenes (pipeline `image-text-to-text`), con evaluacion en MMMU-Pro (69,7%).
- Soporte de tool calling y function calling, evaluado en BFCL (80,6%) y AutomationBench.
- Capacidades multilingues orientadas al coreano (CLIcK 82,2%, KMMLU-Pro 71,4%, KoBALT 60,1%, HAE-RAE 66,4%) y al ingles.
- Decodificacion especulativa mediante cabeza MTP nativa.
- Seguimiento de instrucciones evaluado en IFEval EN (88,4%) e IFBench (47,7%).
- Ventana de contexto de 1M tokens para tareas de contexto largo.

## Casos de uso

- Atencion al cliente en coreano: el modelo muestra un rendimiento solido en benchmarks coreanos (CLIcK, KMMLU-Pro, KoBALT) y una tasa muy baja de mezcla de idiomas (0 respuestas con caracteres chinos de 200 consultas cotidianas), lo que lo hace adecuado para conversaciones multi-turno en produccion con contexto largo.
- Generacion de codigo en pipelines de CI/CD: con 90,4% en HumanEval+ y soporte de tool calling, puede integrarse en flujos de revision de codigo, generacion de tests o agentes de desarrollo.
- Analisis de documentos con imagenes: la capacidad multimodal permite procesar capturas, diagramas o documentos escaneados junto con texto en una ventana de 1M tokens.
- Razonamiento matematico asistido: con 84,3% en MATH-500 y 85,6% en AIME 26, es util para tutoria o resolucion de problemas paso a paso con modo de pensamiento activado.
- Agentes autonomos con multiples pasos: el soporte de function calling (BFCL 80,6%) y el modo de razonamiento configurable permiten construir agentes que planifican y ejecutan acciones.
- Procesamiento de contexto largo: la ventana de 1M tokens facilita tareas de resumen, busqueda y analisis sobre corpus extensos sin fragmentacion.
- Despliegue local en estacion de trabajo: la cuantizacion Q4_K_M (35,72 GB, ~24,2 GB de VRAM con `--lazy-mode auto`) permite ejecutar el modelo en GPUs de consumo de gama alta.

## Benchmarks y rendimiento

Los siguientes resultados corresponden a Pine-1 en BF16 (no a los archivos GGUF), con decodificacion greedy y MTP desactivado, segun la model card.

| Benchmark (%) | Pine-1 | Qwen4-35B | Solar Mini 4.5 | Mi:dm 3.0 | Raon-1 | EXAONE-4.5 | Kanana-2 Think |
|---|--:|--:|--:|--:|--:|--:|--:|
| AIME 26 / GPQA | 85,6 / 84,6 | 93,3 / 85,1 | 90,0 / 86,9 | 93,3 / 80,3 | 30,0 / 54,6 | 23,3 / 39,9 | 60,0 / 61,1 |
| MATH-500 / HLE | 84,3 / 16,8 | 81,0 / 17,8 | 79,0 / 31,2 | 88,2 / 14,0 | 74,4 / 13,8 | - | 86,4 / 11,0 |
| MMLU-Pro / SuperGPQA | 82,6 / 61,8 | 84,6 / 66,5 | 82,7 / 59,8 | 80,4 / 59,8 | 78,9 / 58,8 | - | 74,8 / 49,7 |
| LCB v6 / HumanEval+ | 56,3 / 90,4 | 52,9 / 89,0 | 66,3 / 92,7 | 55,4 / 93,3 | 58,9 / 65,9 | - / 57,9 | 41,7 / 87,2 |
| IFEval EN / IFBench | 88,4 / 47,7 | 89,6 / 45,9 | 96,3 / 86,9 | 86,7 / 81,1 | 81,7 / 36,6 | - | 83,7 / 48,0 |
| CLIcK / KMMLU-Pro | 82,2 / 71,4 | 82,7 / 72,2 | 90,8 / 75,6 | 84,9 / 72,5 | 74,7 / 59,7 | 67,5 / 48,8 | 74,2 / 61,4 |
| KoBALT / HAE-RAE | 60,1 / 66,4 | 60,1 / 64,0 | 65,4 / 68,3 | 58,9 / 69,0 | 36,7 / 66,3 | 32,9 / 63,2 | 36,1 / 62,0 |
| AutomationBench 1.0 / BFCL | 41,7 / 80,6 | 46,7 / 77,8 | 13,3 / 75,4 | 1,7 / 65,1 | 10,0 / 80,6 | - | - / 80,6 |
| AutomationBench 1.5 / MMMU-Pro | 53,3 / 69,7 | 82,2 / 72,3 | - | - | - | - | - |
| 2027 CSAT /450 | 378,5 | 395,0 | 365,5 | 347,6 | 232,4 | 279,4 | 223,8 |

Segun la model card, Pine-1 esta aproximadamente 3 puntos por delante de Qwen4-35B-A3B en LiveCodeBench y MATH-500, y por detras en AIME 2026, SuperGPQA, CSAT, MMMU-Pro y AutomationBench.

Precision de las cuantizaciones GGUF respecto a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Mean KL | Respuestas |
|---|--:|--:|--:|--:|--:|--:|--:|
| Q8_0 | 59,99 GB | 0,01012 | 95,79% | 0,00496 | 0,01051 | 0,00853 | 7/7 |
| Q4_K_M | 35,72 GB | 0,01628 | 94,63% | 0,00833 | 0,02200 | 0,01554 | 7/7 |

## Requisitos de hardware

- VRAM estimada con `--lazy-mode auto`: aproximadamente 38,5 GB para Q8_0 y aproximadamente 24,2 GB para Q4_K_M (la tabla n-gram de 20B se lee de disco bajo demanda).
- Tamano en disco: 35,72 GB (Q4_K_M), 59,99 GB (Q8_0 en dos partes), mas 0,61-0,90 GB para el proyector multimodal y 1,27-3,76 GB para la cabeza MTP.
- GPU recomendadas: no especificadas en la informacion disponible; por VRAM, Q4_K_M cabe en GPUs de 24 GB o mas (por ejemplo, RTX 4090 o A6000) y Q8_0 requiere GPUs de 40 GB o mas (A100 40GB, A100 80GB, H100).
- Cabe en GPU de consumo: si, en Q4_K_M con GPUs de 24 GB o superiores.
- Opciones de despliegue: `llama.cpp` (llama-server), Ollama (la version 0.40.25 no acepta `xhigh`), y endpoints compatibles con la API de chat completions.
- Decodificacion especulativa: activable con `--spec-type draft-mtp --spec-draft-n-max 3`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Pine-1 (GGUF) | ~56,4B totales (MoE, nombre 35B-A3B) | 1M | Apache-2.0 | Multimodal, coreano, MTP nativa |
| Qwen4-35B-A3B | No disponible | No disponible | No disponible | Modelo base; mejor en AIME, SuperGPQA, CSAT, MMMU-Pro y AutomationBench |
| Solar Mini 4.5 | No disponible | No disponible | No disponible | Mejor en IFBench, CLIcK y LCB v6 |
| Mi:dm 3.0 | No disponible | No disponible | No disponible | Mejor en MATH-500 y HAE-RAE |
| Kanana-2 Think | No disponible | No disponible | No disponible | Mejor en AIME 26 y MATH-500 |

## Limitaciones y advertencias

- Riesgo de alucinacion no cuantificado en la informacion disponible; HLE de 16,8% indica margen de mejora en razonamiento de alta dificultad.
- Rendimiento inferior a Qwen4-35B-A3B en AIME 2026, SuperGPQA, CSAT, MMMU-Pro y, de forma marcada, AutomationBench (41,7% frente a 46,7% en la version 1.0 y 53,3% frente a 82,2% en la 1.5).
- IFBench de 47,7%, muy por debajo de Solar Mini 4.5 (86,9%) y Mi:dm 3.0 (81,1%): el seguimiento de instrucciones complejas es un punto debil.
- Los benchmarks publicados corresponden a BF16, no a las cuantizaciones GGUF; la precision real de Q4_K_M y Q8_0 se documenta solo mediante KL y acuerdo Top-1.
- La model card advierte de mezcla de idiomas en el modelo base Qwen4-35B-A3B (151 de 200 respuestas con caracteres chinos), aunque Pine-1 reduce ese fenomeno a 0.
- Ollama 0.40.25 no acepta el valor `xhigh` de `reasoning_effort`.
- La ventana de 1M tokens no garantiza calidad uniforme en todo el rango; no se documentan evaluaciones especificas de contexto largo.
- Licencia Apache-2.0: permite uso comercial con atribucion, sin restricciones adicionales conocidas.
- El numero de descargas (10) y likes (0) indica un modelo muy reciente y poco validado por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Pine-1-GGUF
- Modelo base: https://huggingface.co/Xylolabs/Pine-1
- Modelo de origen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Benchmarks completos: https://huggingface.co/Xylolabs/Pine-1/blob/main/BENCHMARKS.md
- Web del autor: https://xylolabs.com/en/
