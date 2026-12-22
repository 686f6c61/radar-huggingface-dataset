# Xylolabs/GLM-4.7-Flash-NVFP4

## Resumen

GLM-4.7-Flash-NVFP4 es una cuantizacion en NVFP4 (formato de 4 bits de NVIDIA) del modelo zai-org/GLM-4.7-Flash, publicada por Xylolabs. El modelo base es un MoE de 30B parametros totales con 3B activos (30B-A3B), disenado para despliegue ligero equilibrando rendimiento y eficiencia. Esta version reduce el peso de 62,44 GB en BF16 a 21,79 GB, manteniendo en BF16 las capas de atencion, routers, embeddings, `lm_head` y la capa extra de prediccion (MTP), y cuantizando solo las capas MLP densas y de expertos.

La relevancia de esta ficha radica en que permite ejecutar un modelo de la clase 30B en hardware de consumo o en un unico nodo compacto como el NVIDIA DGX Spark, con una perdida de precision medida (KL media de 0,055 y 91,13% de acuerdo top-1 frente a BF16). El modelo base destaca en tareas agenticas y de razonamiento, con resultados notables en SWE-bench Verified (59,2) y τ²-Bench (79,5).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (glm4_moe_lite) |
| Parametros totales | 30B (clase 30B-A3B, segun model card del base) |
| Parametros activos | 3B |
| Longitud de contexto | 131072 tokens (max new tokens por defecto); vLLM con `--max-model-len 32768` en el ejemplo |
| Tipos de cuantizacion | NVFP4 (W4A16, pesos en 4 bits, activaciones en 16 bits); tambien disponible variante con activaciones en 4 bits |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 21,8 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 30B parametros totales y 3B activos por token, identificado en la libreria de transformers como `glm4_moe_lite`. La cuantizacion NVFP4 de Xylolabs aplica 4 bits a las capas MLP densas y de expertos, mientras que atencion, routers, embeddings, `lm_head` y la capa MTP permanecen en BF16. Esta estrategia de cuantizacion selectiva busca minimizar la degradacion de precision en las componentes mas sensibles.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base. La model card del base referencia el informe tecnico de GLM-4.5 (arXiv:2508.06471) y el blog tecnico de GLM-4.7. La cuantizacion se realizo con modelopt (NVIDIA Model Optimizer) y se valido con vLLM 0.35.0rc1.dev1031 sobre un NVIDIA DGX Spark.

## Capacidades

- Generacion de texto y razonamiento avanzado, con modo de pensamiento (thinking mode) y modo "Preserved Thinking" para tareas agenticas multi-turno.
- Codigo y matematicas: resultados destacados en AIME 25 (91,6), GPQA (75,2) y LiveCodeBench v6 (64,0).
- Tool calling y function calling, con soporte para agentes y razonamiento multi-paso (τ²-Bench 79,5, SWE-bench Verified 59,2).
- Navegacion web agentica (BrowseComp 42,8).
- Capacidades multilingues limitadas a ingles y chino.
- Capa extra de prediccion (MTP) para decodificacion especulativa.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 131072 tokens, adecuado para historiales largos de cliente y consultas con documentacion extensa.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests y resolucion de issues, respaldado por SWE-bench Verified de 59,2.
- Agentes autonomos de navegacion web: con BrowseComp de 42,8, es adecuado para tareas de extraccion y sintesis de informacion en entornos web.
- Razonamiento matematico y cientifico: AIME 25 de 91,6 y GPQA de 75,2 lo hacen util para asistencia en problemas cuantitativos y de dominio cientifico.
- Despliegue en hardware compacto: la cuantizacion NVFP4 de 21,79 GB permite ejecutar el modelo en un NVIDIA DGX Spark con 43,4 tokens/s por peticion y 272 tokens/s con 16 peticiones concurrentes.
- Evaluacion de agentes en entornos simulados: τ²-Bench de 79,5 lo posiciona para benchmarking de agentes en dominios de retail, telecomunicaciones y aerolineas.
- Servicio de inferencia con vLLM: compatible con `vllm serve` usando `--quantization modelopt_fp4`, adecuado para despliegues en produccion con endpoints compatibles.

## Benchmarks y rendimiento

Resultados del modelo base GLM-4.7-Flash frente a alternativas de la misma clase:

| Benchmark | GLM-4.7-Flash | Qwen3-30B-A3B-Thinking-2507 | GPT-OSS-20B |
|---|---:|---:|---:|
| AIME 25 | 91,6 | 85,0 | 91,7 |
| GPQA | 75,2 | 73,4 | 71,5 |
| LCB v6 | 64,0 | 66,0 | 61,0 |
| HLE | 14,4 | 9,8 | 10,9 |
| SWE-bench Verified | 59,2 | 22,0 | 34,0 |
| τ²-Bench | 79,5 | 49,0 | 47,7 |
| BrowseComp | 42,8 | 2,29 | 28,3 |

Metricas de fidelidad de la cuantizacion NVFP4 frente a BF16 (80 ventanas WikiText-2, 39 de chat y 40 held-out de 512 tokens):

| Metrica | Valor |
|---|---:|
| WikiText-2 KL | 0,04279 |
| Chat KL | 0,07851 |
| Held-out KL | 0,04364 |
| KL media | 0,05498 |
| Acuerdo top-1 | 91,13% |
| Respuestas correctas | 6/7 |

Perplejidad servida en vLLM sobre NVIDIA DGX Spark:

| Version | WikiText-2 perplexity | Held-out perplexity |
|---|---:|---:|
| Xylolabs NVFP4 (solo pesos redondeados) | 13,8 | 8,1 |
| BF16 | 13,3 | 8,0 |

Rendimiento en DGX Spark (1024 tokens de entrada y 256 de salida por peticion): 43,4 tokens/s con una peticion y 272 tokens/s con 16 peticiones concurrentes.

## Requisitos de hardware

- VRAM estimada: el repo pesa 21,8 GB, por lo que se necesita al menos ~24 GB de VRAM para cargar los pesos, mas margen para KV cache y activaciones.
- GPU recomendadas: NVIDIA DGX Spark (validado, 43,4 tokens/s por peticion), GPUs con soporte NVFP4 como Blackwell (B200/GB200) y, en general, GPUs con al menos 24 GB.
- Cabe en GPU de consumo: si, en GPUs con 24 GB o mas (por ejemplo RTX 4090) siempre que el runtime soporte NVFP4; el ejemplo de la model card usa DGX Spark.
- Opciones de despliegue: vLLM (recomendado, con `--quantization modelopt_fp4`), SGLang (el modelo base lo soporta; la compatibilidad NVFP4 no esta confirmada en la informacion disponible). llama.cpp y Ollama no aparecen como soportados para NVFP4.
- Latencia y throughput: 43,4 tokens/s (1 peticion) y 272 tokens/s (16 peticiones) en DGX Spark; con activaciones en 4 bits, 43,5 y 276 tokens/s respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.7-Flash-NVFP4 (esta ficha) | 30B totales / 3B activos | 131072 | SWE-bench 59,2; τ²-Bench 79,5 | MIT | Hugging Face, 21,79 GB |
| Qwen3-30B-A3B-Thinking-2507 | 30B / 3B activos | no disponible | SWE-bench 22,0; τ²-Bench 49,0 | no disponible | no disponible |
| GPT-OSS-20B | 20B | no disponible | SWE-bench 34,0; τ²-Bench 47,7 | no disponible | no disponible |

El modelo base supera a ambas alternativas en SWE-bench Verified, τ²-Bench y BrowseComp, mientras que Qwen3-30B-A3B-Thinking-2507 es ligeramente superior en LCB v6 (66,0 frente a 64,0) y GPT-OSS-20B en AIME 25 (91,7 frente a 91,6).

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- La cuantizacion NVFP4 introduce una degradacion medible: KL media de 0,055 y 91,13% de acuerdo top-1 frente a BF16; la perplejidad en WikiText-2 sube de 13,3 a 13,8.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se han publicado evaluaciones especificas de tasas de alucinacion en la informacion disponible.
- Requiere hardware con soporte NVFP4 (Blackwell o DGX Spark) y versiones especificas de vLLM (0.35.0rc1.dev1031) y transformers; el modelo base solo funciona en ramas main de vLLM y SGLang.
- La licencia MIT permite uso comercial, pero se recomienda revisar el archivo NOTICE del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.
- No se dispone de informacion sobre sesgos conocidos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-NVFP4
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Informe tecnico GLM-4.5: https://arxiv.org/abs/2508.06471
- Blog tecnico GLM-4.7: https://z.ai/blog/glm-4.7
- Repositorio GitHub GLM-4.5: https://github.com/zai-org/GLM-4.5
- Documentacion API Z.ai: https://docs.z.ai/guides/llm/glm-4.7
- Documentacion thinking mode: https://docs.z.ai/guides/capabilities/thinking-mode
- Chat GLM-4.7: https://chat.z.ai
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/GLM-4.7-Flash-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/GLM-4.7-Flash-NVFP4/blob/main/accuracy-by-size.csv
