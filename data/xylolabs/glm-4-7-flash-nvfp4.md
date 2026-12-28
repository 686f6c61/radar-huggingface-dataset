# Xylolabs/GLM-4.7-Flash-NVFP4

## Resumen

GLM-4.7-Flash-NVFP4 es una cuantizacion en formato NVFP4 (4 bits en pesos, W4A16) del modelo GLM-4.7-Flash de Zhipu AI / zai-org, publicada por Xylolabs. El modelo base es un MoE de 30B parametros totales con 3B activos (30B-A3B), pensado para despliegue ligero con un equilibrio entre rendimiento y eficiencia. La cuantizacion reduce el peso en disco de 62,44 GB (BF16) a 21,79 GB, lo que permite servirlo en una GPU de 32 GB.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo de la clase 30B con capacidades agenticas y de razonamiento en hardware de consumo o estaciones de trabajo modestas, manteniendo una divergencia KL media de 0,055 frente al BF16 y un 91,13% de acuerdo top-1. Las capas MLP densas y de expertos estan cuantizadas, mientras que la atencion, los routers, los embeddings, `lm_head` y la capa de prediccion extra (MTP) permanecen en BF16.

El modelo esta orientado a generacion de texto conversacional en ingles y chino, con soporte para vLLM mediante el backend `modelopt_fp4` y una ventana de contexto configurable de hasta 32.768 tokens en la configuracion recomendada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (glm4_moe_lite) con capa de prediccion extra (MTP) |
| Parametros totales | 30B (modelo base GLM-4.7-Flash, 30B-A3B) |
| Parametros activos | 3B (aproximado, segun nomenclatura 30B-A3B) |
| Longitud de contexto | 32.768 tokens en la configuracion recomendada de vLLM (`--max-model-len 32768`); el modelo base soporta hasta 131.072 tokens de generacion segun parametros de evaluacion |
| Tipos de cuantizacion | NVFP4 (W4A16, pesos en 4 bits, activaciones en 16 bits); cuantizacion de capas MLP densas y de expertos; atencion, routers, embeddings, `lm_head` y MTP en BF16 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 21,8 GB) |

## Arquitectura y entrenamiento

El modelo base GLM-4.7-Flash es un transformer de tipo Mixture-of-Experts (MoE) con 30B parametros totales y 3B activos, identificado en los tags como `glm4_moe_lite`. Incluye una capa adicional de prediccion (MTP, multi-token prediction) que permanece en BF16 tras la cuantizacion. La cuantizacion NVFP4 aplicada por Xylolabs utiliza el formato de 4 bits en pesos con activaciones en 16 bits (W4A16), cuantizando las capas MLP densas y de expertos, pero dejando en BF16 la atencion, los routers, los embeddings, `lm_head` y la capa MTP. El proceso de cuantizacion se realiza con ModelOpt y esta pensado para el backend `modelopt_fp4` de vLLM.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. El informe tecnico referenciado (arxiv:2508.06471) corresponde a GLM-4.5, no especificamente a GLM-4.7-Flash, por lo que los detalles de entrenamiento de esta version concreta no estan disponibles. La innovacion destacable de esta publicacion es la cuantizacion NVFP4 con evaluacion de divergencia KL y perplejidad frente al BF16, asi como la inclusion de una capa MTP en precision completa para preservar la decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento avanzado y resolucion de problemas matematicos (AIME 25, GPQA).
- Generacion y edicion de codigo, con resultados destacados en SWE-bench Verified (59,2) y LiveCodeBench v6 (64,0).
- Soporte de tool calling y function calling, con rendimiento alto en τ²-Bench (79,5).
- Capacidades agenticas multi-paso, incluyendo navegacion web (BrowseComp, 42,8) y tareas de terminal.
- Modo de pensamiento preservado (Preserved Thinking) para tareas agenticas multi-turno.
- Decodificacion especulativa mediante la capa MTP mantenida en BF16.
- Capacidades multilingues limitadas a ingles y chino.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en ingles y chino gracias a su ventana de contexto de hasta 32.768 tokens en la configuracion recomendada, con un rendimiento solido en τ²-Bench (79,5) que indica buena capacidad para interacciones dialogicas complejas.
- Generacion de codigo en produccion: con SWE-bench Verified de 59,2 y LiveCodeBench v6 de 64,0, el modelo es adecuado para tareas de resolucion de issues en repositorios y generacion de parches, integrándose en pipelines de CI/CD mediante tool calling.
- Agentes autonomos de navegacion web: BrowseComp de 42,8 lo posiciona como opcion para agentes que deben buscar y sintetizar informacion en la web, con soporte de modo de pensamiento preservado para tareas multi-paso.
- Despliegue local en estaciones de trabajo: al ocupar 21,8 GB en pesos, cabe en una GPU de 32 GB (por ejemplo, NVIDIA DGX Spark o RTX 5090), permitiendo ejecutar un modelo de clase 30B en hardware no empresarial.
- Asistentes de razonamiento matematico: AIME 25 de 91,6 y GPQA de 75,2 lo hacen util para tutoria y resolucion de problemas cientificos en entornos educativos o de investigacion.
- Automatizacion de tareas de terminal: Terminal Bench 2 y SWE-bench Verified lo habilitan para agentes que operan entornos de linea de comandos y reparan codigo en produccion.
- Servicio de inferencia de alto rendimiento con vLLM: en una DGX Spark genera 43,4 tokens/s para una peticion y 272 tokens/s para 16 concurrentes, adecuado para despliegues con requisitos moderados de throughput.

## Benchmarks y rendimiento

Resultados del modelo base GLM-4.7-Flash (BF16) comparados con modelos de la misma clase:

| Benchmark | GLM-4.7-Flash | Qwen3-30B-A3B-Thinking-2507 | GPT-OSS-20B |
|---|---|---|---|
| AIME 25 | 91,6 | 85,0 | 91,7 |
| GPQA | 75,2 | 73,4 | 71,5 |
| LCB v6 | 64,0 | 66,0 | 61,0 |
| HLE | 14,4 | 9,8 | 10,9 |
| SWE-bench Verified | 59,2 | 22,0 | 34,0 |
| τ²-Bench | 79,5 | 49,0 | 47,7 |
| BrowseComp | 42,8 | 2,29 | 28,3 |

Metricas de fidelidad de la cuantizacion NVFP4 frente al BF16 (80 ventanas WikiText-2, 39 de chat y 40 held-out de 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 21,79 GB | 0,04279 | 0,07851 | 0,04364 | 0,05498 | 91,13% |

Perplejidad servida en vLLM en NVIDIA DGX Spark:

| Configuracion | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4 | solo pesos | 13,8 | 8,1 |
| BF16 | - | 13,3 | 8,0 |

Con activaciones tambien en 4 bits, la perplejidad en DGX Spark fue de 14,1 y 8,3 en lugar de 13,8 y 8,1. El throughput en DGX Spark fue de 43,4 tokens/s para una peticion y 272 tokens/s para 16 concurrentes (1.024 tokens de entrada y 256 de salida por peticion); con activaciones en 4 bits, 43,5 y 276 tokens/s respectivamente.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 21,8 GB y la cache para un contexto de 32K anade 3,4 GB; con los buffers de vLLM se recomienda planificar una GPU de 32 GB.
- GPU recomendadas: NVIDIA DGX Spark (validada por el autor), GPUs de 32 GB o superiores como RTX 5090 o A100 40GB; en GPUs con memoria dedicada se puede omitir `--gpu-memory-utilization 0.8`.
- Cabe en GPU de consumo: si, en GPUs de 32 GB o mas; no cabe en GPUs de 24 GB con contexto de 32K completo.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (probado en vLLM 0.35.0rc1.dev1031); no se mencionan otras opciones como llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: 43,4 tokens/s para una peticion y 272 tokens/s para 16 concurrentes en DGX Spark con 1.024 tokens de entrada y 256 de salida por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.7-Flash-NVFP4 (esta ficha) | 30B totales / 3B activos (MoE) | 32K configurado (hasta 131K en base) | SWE-bench Verified 59,2; τ²-Bench 79,5; AIME 25 91,6 | MIT | Hugging Face, vLLM |
| Qwen3-30B-A3B-Thinking-2507 | 30B totales / 3B activos (MoE) | no disponible en la informacion | AIME 25 85,0; GPQA 73,4; SWE-bench Verified 22,0 | no disponible en la informacion | no disponible en la informacion |
| GPT-OSS-20B | 20B (no se especifica si MoE) | no disponible en la informacion | AIME 25 91,7; GPQA 71,5; SWE-bench Verified 34,0 | no disponible en la informacion | no disponible en la informacion |

GLM-4.7-Flash supera a Qwen3-30B-A3B-Thinking-2507 en seis de los siete benchmarks comparados (todas excepto LCB v6) y a GPT-OSS-20B en GPQA, LCB v6, HLE, SWE-bench Verified, τ²-Bench y BrowseComp, con AIME 25 practicamente empatado (91,6 frente a 91,7). La ventaja mas pronunciada se da en tareas agenticas (τ²-Bench y BrowseComp) y en SWE-bench Verified.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; no se declara soporte para castellano ni otros idiomas.
- La cuantizacion NVFP4 introduce una divergencia KL media de 0,055 y un acuerdo top-1 del 91,13% frente al BF16, lo que puede degradar tareas sensibles a la precision numerica.
- El modelo base es un MoE con 3B parametros activos; el rendimiento por token es menor que el de un modelo denso de 30B en tareas que requieren conocimiento enciclopedico amplio.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mecanismos especificos de mitigacion en la informacion disponible.
- La licencia MIT permite uso comercial, pero se debe consultar el archivo NOTICE del repositorio para avisos adicionales.
- El despliegue requiere vLLM con soporte de `modelopt_fp4` (probado en 0.35.0rc1.dev1031); versiones anteriores pueden no reconocer el formato.
- La evaluacion de τ²-Bench requirio prompts adicionales y correcciones de dominio en el conjunto de evaluacion, por lo que los resultados pueden no ser directamente comparables con evaluaciones estandar.
- La cache de contexto de 32K anade 3,4 GB sobre los 21,8 GB de pesos, lo que deja poco margen en GPUs de 24 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-NVFP4
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/glm-4.7-flash-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Blog tecnico de GLM-4.7: https://z.ai/blog/glm-4.7
- Informe tecnico GLM-4.5 (arxiv): https://arxiv.org/abs/2508.06471
- Documentacion de la API de Z.ai: https://docs.z.ai/guides/llm/glm-4.7
- Documentacion del modo de pensamiento: https://docs.z.ai/guides/capabilities/thinking-mode
- Chat de GLM-4.7: https://chat.z.ai
- Repositorio de cuantizacion (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/GLM-4.7-Flash-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv (referenciado en la model card): https://huggingface.co/Xylolabs/GLM-4.7-Flash-NVFP4/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/GLM-4.7-Flash-NVFP4/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/GLM-4.7-Flash-NVFP4/blob/main/NOTICE
- Discord de la comunidad GLM: https://discord.gg/QR7SARHRxK
