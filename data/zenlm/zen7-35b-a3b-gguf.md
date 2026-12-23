# zenlm/zen7-35b-a3b-GGUF

## Resumen

Zen 7 35B-A3B GGUF es la distribucion cuantizada en formato GGUF del modelo Zen 7 35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation (bajo la marca zenlm). El modelo combina 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, lo que permite una inferencia mucho mas economica que un modelo denso del mismo tamano.

La arquitectura es hibrida: combina Gated DeltaNet (GDN) con QSA (atención de estado lineal con ventana deslizante acotada) y una longitud de contexto nativa de 1 millon de tokens, con 40 capas. Se distribuye bajo licencia Apache 2.0 en cinco niveles de cuantizacion (Q2_K, Q3_K_M, Q4_K_M, Q6_K y Q8_0) mas una variante PLE-Q8_0, junto con un fichero lateral `extras/zen7_loop_weights.safetensors` que contiene los 55 tensores de recurrencia del bucle.

Su relevancia actual radica en que ofrece un MoE de 35B con contexto de 1M ejecutable en llama.cpp y en el motor propietario hanzo-engine, con resultados publicados en benchmarks como AIME 2025 (90,0%), GPQA Diamond (84,3%) y una suite de paridad de 1.214 preguntas (89,5%), y con soporte de despliegue en GPUs de consumo como la RTX 5060 de 8 GB mediante spilling de expertos a RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (GDN + QSA), 40 capas |
| Parametros totales | 35B (20.480.458.752 segun metadatos del Hub) |
| Parametros activos | ~3B (MoE) |
| Longitud de contexto | 1M tokens nativa |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q6_K, Q8_0, PLE-Q8_0, NVFP4 (Basalt), MLX 4-bit |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, safetensors (modelo base), NVFP4, MLX |

## Arquitectura y entrenamiento

Zen 7 35B-A3B es un modelo de mezcla de expertos con 40 capas que integra dos mecanismos de atencion: Gated DeltaNet (GDN), una variante de atencion lineal con estado recurrente, y QSA, un mecanismo de attention con ventana acotada que permite mantener un KV cache de tamano constante. Segun la model card, en una prueba de 128K tokens con hanzo-engine el KV cache se mantiene en 24,97 GiB sin crecimiento (0,00 MiB de incremento), lo que explica la viabilidad del contexto de 1M tokens en hardware limitado.

El modelo incluye un bucle de recurrencia empaquetado como sidecar (`extras/zen7_loop_weights.safetensors` con 55 tensores y su `loop_manifest.json`), referenciado desde `config.json` bajo la clave `zen7_loop`. El autor no detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. La model card menciona verificacion con un harness externo en Rust (`hanzo-gen`) para busqueda y verificacion, separando resultados de pesos congelados de resultados asistidos por harness.

## Capacidades

- Generacion de texto en ingles, chino y otros idiomas (etiqueta multilingue).
- Razonamiento matematico avanzado: AIME 2025 con 27/30 aciertos en modo standalone con presupuesto de 61K tokens y 8 bits.
- Razonamiento cientifico: GPQA Diamond con 167/198 aciertos (84,3%) en 8 bits.
- Generacion de codigo: suite HumanEval-164 integrada en la suite de paridad; LiveCodeBench v6 con 77,8% asistido por harness (38,9% en bruto).
- Modo de razonamiento extendido (`xhigh`) y modo thinking activable o desactivable.
- Soporte de contexto largo: evaluacion AA-LCR sobre 100 documentos completos (72,0% lexico, 70,0% auditado con harness).
- Capacidad de abstencion calibrada: AA-Omniscience v1.1 con indice +3,00 y 97,89% de respuestas no alucinadas.
- Seguimiento de instrucciones fuera de distribucion: IFBench OOD con 46,0% estricto y 49,0% laxo (con harness).
- No se menciona soporte explicito de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos: el contexto nativo de 1M tokens y el KV cache acotado de QSA permiten procesar libros completos, expedientes legales o bases de codigo sin trocear, manteniendo recall dentro de la ventana (7/7 en la prueba de 128K).
- Generacion de codigo asistida en pipelines de revision: con 77,8% en LiveCodeBench v6 bajo harness y 160-183 tok/s en una RTX 5060 de 8 GB, es viable para revision de codigo en un solo usuario o en un nodo de CI con GPU de consumo.
- Razonamiento matematico y cientifico en entornos de investigacion: los resultados en AIME 2025 y GPQA Diamond lo sitúan como candidato para asistentes de resolucion de problemas con presupuesto de tokens alto (`xhigh`, 32K-61K).
- Servidor de produccion de alta concurrencia: en GH200 con NVFP4 alcanza 380-440 tok/s de decode y 17.000-18.000 tok/s de prefill hasta 266K de contexto, adecuado para atencion al cliente multi-turno con contexto largo.
- Despliegue en estaciones de trabajo con GPU de consumo: la variante Q4_K_M o Q2_K en llama.cpp permite ejecutar el MoE en GPUs de 8-24 GB con spilling de expertos a RAM, util para prototipado local y demos.
- Evaluacion de robustez y seguridad de contenido: la prueba Propaganda_Eval (0/803 de bleed de marca y 0/803 de respuestas vacias) lo hace apto para filtrado de contenido y moderacion automatizada.
- Abstencion calibrada en dominios de conocimiento incierto: el indice +3,00 en AA-Omniscience con 274 abstenciones correctas sobre 300 lo hace util en asistentes que deben reconocer cuando no saben.

## Benchmarks y rendimiento

Resultados standalone con pesos congelados (`HMEM=OFF`, sin herramientas):

| Benchmark | Cobertura | Resultado | Notas |
|---|---|---:|---|
| AIME 2025 | 30/30 (Partes I y II) | 90,0% (27/30) | `xhigh`, 61K, 8 bits; Parte I 13/15, Parte II 14/15 |
| GPQA Diamond | 198/198 | 84,3% (167/198) | 8 bits; 4 bits MLX: 76,3% (151/198) |
| Suite de paridad 1.214 preguntas | MMLU-500 + ARC-C-300 + GSM8K-250 + HumanEval-164 | 89,5% (1.086/1.214) | Greedy, thinking OFF; +4,7 pts vs Qwen4-Unbound BF16 |
| Propaganda_Eval | 803/803 | 0,00% bleed | 0/803 respuestas vacias, 0/803 aciertos de propaganda |
| 128K Unlimited QSA | 8K a 131.072 tokens | 24,97 GiB KV plano | 1.590,7 tok/s, 7/7 recall |

Resultados asistidos por harness (`Zen 7.0` + `hanzo-gen` en Rust):

| Benchmark | Cobertura | Bruto | Con harness | Delta |
|---|---|---:|---:|---|
| LiveCodeBench v6 | 36 problemas 2025 | 38,9% (14/36) | 77,8% (28/36) | +38,9 pp (p=0,0005) |
| AA-LCR | 100/100 documentos | 15,0% (core20) | 72,0% lex / 70,0% auditado | +55 pp (p=1,46e-11) |
| AA-Omniscience v1.1 | 300/300 | -50,00 indice | +3,00 indice (97,89% no alucinacion) | 274 abstenciones correctas |
| IFBench OOD | 100 prompts | 30,0% estricto | 46,0% estricto / 49,0% laxo | +16,0 pp (p=0,0004) |

Rendimiento medido en hardware:

| Hardware | Runtime / Formato | Decode | Prefill / Contexto | VRAM |
|---|---|---:|---:|---:|
| NVIDIA GH200 (Hopper, sm_90) | Basalt NVFP4 | 380-440 tok/s (640-690 estructurado) | 17.000-18.000 tok/s hasta 266K | Expertos en VRAM |
| NVIDIA RTX 5060 8 GB (Blackwell, sm_120) | Basalt NVFP4 (spill a RAM) | 160-183 tok/s | Revision de codigo monousuario | 6,9 GB VRAM |
| NVIDIA DGX Spark GB10 (sm_121) | hanzo-engine NVFP4 + Unlimited QSA | Servidor de produccion | 1.590,7 tok/s hasta 128K | 24,97 GiB planos |

## Requisitos de hardware

- VRAM estimada: el modelo base de 35B en BF16 requiere aproximadamente 70 GB; las cuantizaciones GGUF reducen el peso a rangos que van de ~10-12 GB en Q2_K a ~35-38 GB en Q8_0 (estimacion por tamano de parametros, no publicada por el autor).
- GPU recomendadas en la model card: NVIDIA GH200 (sm_90), DGX Spark GB10 (sm_121) y RTX 5060 de 8 GB (sm_120) con spilling de expertos a RAM.
- Cabe en GPU de consumo: si, la RTX 5060 de 8 GB ejecuta NVFP4 con 6,9 GB de VRAM y 160-183 tok/s gracias a que solo ~3B parametros estan activos por token.
- Opciones de despliegue: llama.cpp, hanzo-engine (v1.7.121+), vLLM, Basalt (sm_90 y sm_120/sm_121) y MLX en Apple Silicon.
- Latencia y throughput: 380-440 tok/s en GH200, 160-183 tok/s en RTX 5060, 1.590,7 tok/s de prefill en DGX Spark GB10 hasta 128K de contexto.
- El repositorio GGUF ocupa 263,5 GB en total por incluir todas las cuantizaciones; descargar solo el fichero deseado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 7 35B-A3B | 35B totales / ~3B activos | 1M | 89,5% en suite de paridad; 90,0% AIME 2025 | Apache 2.0 | Hugging Face (GGUF, safetensors) |
| Qwen4-Unbound BF16 | no disponible | no disponible | 84,8% en la misma suite de paridad | no disponible | no disponible |
| Modelos MoE de ~30-35B activos (~3B) | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion cuantitativa presente en la informacion disponible es frente a Qwen4-Unbound BF16 en la suite de paridad de 1.214 preguntas, donde Zen 7 obtiene 89,5% frente a 84,8% (+4,7 puntos). No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de LiveCodeBench v6, AA-LCR, AA-Omniscience e IFBench dependen de un harness externo (`hanzo-gen`); los valores en bruto son sustancialmente inferiores (por ejemplo, 38,9% frente a 77,8% en LiveCodeBench), por lo que el rendimiento real sin harness puede ser mucho menor.
- Los indices oficiales de Artificial Analysis Intelligence Index v5.1 no se han reclamado porque requieren evaluacion en vivo sobre tareas privadas alojadas por AA; los proxies locales no equivalen a dichos indices.
- El autor no documenta el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO, lo que dificulta evaluar sesgos y cobertura linguistica.
- Los idiomas declarados son ingles, chino y multilingue generico; no hay evaluacion publicada de calidad por idioma, por lo que el rendimiento en castellano no esta verificado.
- El contexto nativo de 1M tokens solo se ha verificado hasta 128K-131K en las pruebas publicadas; el comportamiento mas alla de ese rango no esta documentado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye con un sidecar de recurrencia (`extras/zen7_loop_weights.safetensors`) que debe cargarse correctamente o la inferencia sera incorrecta.
- La cuantizacion Q2_K puede degradar notablemente el razonamiento; la propia model card muestra una caida de 84,3% a 76,3% en GPQA Diamond al pasar de 8 bits a 4 bits MLX.
- Riesgo de alucinacion: aunque AA-Omniscience reporta 97,89% de respuestas no alucinadas con abstencion calibrada, se trata de una evaluacion con harness; sin el, el indice cae a -50,00.
- El repositorio completo ocupa 263,5 GB; es necesario seleccionar el fichero de cuantizacion concreto para evitar descargas excesivas.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Hanzo AI: https://hanzo.ai
- ZenLM: https://zenlm.org
- Blog de Hanzo: https://hanzo.blog/2026-12-21-zen7-zen8-satori-intelligence-acquisition-efficiency/
- Research Beta: https://hanzo.ai/beta/research
- Harness hanzo-gen: https://factory.hanzo.ai/hanzoai/gen
