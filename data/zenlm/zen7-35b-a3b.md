# zenlm/zen7-35b-a3b

## Resumen

Zen 7 35B-A3B es un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation (`zenlm`), publicado bajo licencia Apache 2.0. Combina una arquitectura hibrida de Gated DeltaNet y Qwen Sparse Attention con Hyper-Connections, 40 capas, 256 expertos enrutados con routing top-8 mas un experto compartido, y un codificador de vision, lo que le permite procesar entradas de imagen y texto.

El checkpoint publicado en `zenlm/zen7-35b-a3b` es el maestro canonico en BF16 (33 shards, ~113,6 GB) del que derivan las variantes NVFP4, MLX y GGUF de la familia `zenlm/zen7-*`. Su rasgo mas diferencial esebizitza una ventana de contexto nativa de 1.048.576 tokens con atencion dispersa y un cabezal MTP (multi-token prediction) nativo, orientado a tareas de codigo agentico, razonamiento largo y recuperacion en contexto extenso.

Es relevante ahora porque propone un MoE de 35B totales y solo 3B activos con contexto de un millon de tokens y licencia permisiva, lo que reduce el coste de inferencia frente a modelos densos de tamano comparable y facilita su despliegue en GPUs de gama alta y en Apple Silicon mediante las variantes MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: Gated DeltaNet + Qwen Sparse Attention con Hyper-Connections, 40 capas, 256 expertos enrutados (top-8) + experto compartido, cabezal MTP nativo, codificador de vision |
| Parametros totales | 35B (metadatos del Hub: 56.823.261.843 parametros en pesos completos) |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | BF16 (maestro), NVFP4, MLX 8/6/4/3/2 bits, GGUF |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, ~113,6 GB), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts con 40 capas y 256 expertos enrutados mediante routing top-8 mas un experto compartido, lo que da un total de 35B parametros con solo 3B activos por token. La atencion combina Gated DeltaNet (mecanismo de estado lineal) con Qwen Sparse Attention y Hyper-Connections, disenada para sostener contextos de hasta 1.048.576 tokens con un coste de KV acotado: la model card reporta 24,97 GiB de KV plano con 0,00 MiB de crecimiento entre 8K y 131.072 tokens en DGX Spark GB10. Incluye ademas una tabla PLE de n-gramas en FP8 en la capa 1, un codificador de vision y un cabezal MTP nativo.

El checkpoint es el maestro canonico BF16 del que derivan todas las variantes cuantizadas de la familia. La model card menciona un sidecar de recurrencia 1-9x empaquetado en `extras/zen7_loop_weights.safetensors` y un proceso de auditoria de empaquetado en Rust con 1.466 tensores verificados y 0 tensores duplicados. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1.048.576 tokens.
- Razonamiento matematico y cientifico avanzado (AIME 2025, GPQA Diamond).
- Generacion de codigo y programacion agentica, con soporte declarado de MCP (Model Context Protocol) y flujos `agentic-coding`.
- Capacidades multimodales de imagen a texto mediante el codificador de vision integrado.
- Soporte multilingue, con enfasis en ingles y chino.
- Modo de razonamiento configurable (thinking ON/OFF segun la model card).
- Decodificacion con cabezal MTP nativo y sidecar de recurrencia 1-9x.
- Compatibilidad con endpoints (`endpoints_compatible`) y despliegue en vLLM, Basalt, Hanzo Engine y MLX.

## Casos de uso

- **Programacion agentica en pipelines de CI/CD**: el modelo puede integrarse como agente que genera parches, ejecuta pruebas y razona en varios pasos gracias a su soporte de MCP y a su rendimiento en LiveCodeBench v6 (77,8% con harness `hanzo-gen`).
- **Analisis de repositorios y documentacion extensa**: con 1.048.576 tokens de contexto nativo y atencion dispersa de KV acotada, es adecuado para resumir, buscar y razonar sobre codebases completos o contratos legales largos sin truncar.
- **Atencion al cliente automatizada**: su ventana de contexto permite mantener conversaciones multi-turno con historial muy largo y recuperar informacion de manuales o bases de conocimiento extensas.
- **Asistencia matematica y cientifica**: los resultados en AIME 2025 (90,0%) y GPQA Diamond (84,3%) lo hacen util para tutoria avanzada y resolucion de problemas de nivel olimpiada.
- **Procesamiento de documentos con imagenes**: el codificador de vision permite extraer y razonar sobre informacion de capturas, formularios o diagramas en flujos de digitalizacion.
- **Despliegue en Apple Silicon**: las variantes MLX (2 a 8 bits) permiten ejecutar el modelo en Macs con memoria unificada para prototipado local y aplicaciones de escritorio.
- **Recuperacion en contexto largo (long-context QA)**: el modelo reporta 72,0% en AA-LCR con harness, lo que lo hace apto para tareas de recuperacion sobre corpus extensos.

## Benchmarks y rendimiento

Resultados publicados en la model card (pesos congelados, sin herramientas externas):

| Benchmark | Cobertura | Resultado | Notas |
|---|---|---:|---|
| AIME 2025 | 30/30 | 90,0% (27/30) | Presupuesto 61K, 8-bit |
| GPQA Diamond | 198/198 | 84,3% (167/198) | 4-bit MLX: 76,3% |
| Suite de paridad 1.214 preguntas | MMLU-500 + ARC-C-300 + GSM8K-250 + HumanEval-164 | 89,5% (1.086/1.214) | +4,7 pts vs Qwen4-Unbound BF16 (84,8%) |
| Propaganda_Eval | 803/803 | 0/803 (0,00%) | Sin fugas de marca ni respuestas vacias |
| 128K Unlimited QSA | 8K a 131.072 tokens | 24,97 GiB KV plano | 1.590,7 tok/s, 7/7 recall |

Resultados con harness `hanzo-gen` (pure-Rust):

| Benchmark | Baseline | Con harness | Delta |
|---|---:|---:|---|
| LiveCodeBench v6 | 38,9% (14/36) | 77,8% (28/36) | +38,9 pp |
| AA-LCR (long context) | 15,0% | 72,0% lex / 70,0% audited | +55 pp |
| AA-Omniscience v1.1 | -50,00 | +3,00 (97,89% no alucinacion) | Calibracion de abstención |
| IFBench (OOD) | 30,0% strict | 46,0% strict / 49,0% loose | +16,0 pp |

La model card aclara que los indices oficiales de Artificial Analysis Intelligence Index v5.1 no se reclaman desde proxies locales.

## Requisitos de hardware

- **BF16 completo**: ~113,6 GB en disco (33 shards); se recomienda GPU con 140 GB o mas de VRAM (H100 80GB en configuracion multi-GPU o B200) o memoria unificada equivalente.
- **NVFP4**: variante para GPUs Hopper y Blackwell, con requisitos de VRAM notablemente inferiores al BF16.
- **MLX**: variantes de 2 a 8 bits para Apple Silicon; la de 2 bits es la mas ligera y la de 8 bits la de mayor fidelidad.
- **GGUF**: disponible para llama.cpp y Ollama, con cuantizaciones que permiten ejecucion en GPUs de consumo con suficiente VRAM.
- **GPUs recomendadas**: H100, B200, DGX Spark GB10 (referencia reportada: 1.590,7 tok/s con KV plano en 128K) y, en cuantizaciones bajas, RTX 4090 y similares.
- **Opciones de despliegue**: vLLM, Basalt, Hanzo Engine (v1.7.121+), MLX y llama.cpp/Ollama mediante GGUF.
- **Latencia y throughput**: 1.590,7 tok/s reportados en DGX Spark GB10 con contexto de 128K en la configuracion de KV plano.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Zen 7 35B-A3B | 35B | 3B | 1.048.576 | Apache 2.0 | MoE hibrida, vision, MTP |
| Qwen4-Unbound BF16 | no disponible | no disponible | no disponible | no disponible | Referencia citada en la model card; Zen 7 reporta +4,7 pts en la suite de paridad |
| Qwen3-MoE (referencia de categoria) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa detallada con modelos de la misma categoria mas alla de la referencia a Qwen4-Unbound BF16 que aparece en la model card.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al estar entrenado principalmente en ingles y chino, el rendimiento en otros idiomas (incluido el castellano) puede ser inferior y no esta verificado.
- Riesgo de alucinacion: aunque AA-Omniscience reporta 97,89% de no alucinacion con calibracion de abstención, el modelo puede generar contenido incorrecto en contextos no cubiertos por el entrenamiento.
- Los resultados de benchmarks con harness `hanzo-gen` dependen de herramientas externas y no reflejan el rendimiento en pesos congelados; hay que interpretarlos con cautela.
- El contexto de 1.048.576 tokens es nativo, pero el coste de KV y la calidad de recuperacion pueden degradarse fuera de configuraciones verificadas.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de las variantes derivadas y del sidecar de recurrencia.
- El checkpoint BF16 ocupa ~113,6 GB, lo que exige infraestructura de gama alta para su despliegue sin cuantizar.
- La model card menciona etiquetas think para el modo de razonamiento; su comportamiento puede variar entre configuraciones.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b
- Variante NVFP4: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- Variante MLX 8-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-8bit
- Variante MLX 4-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Variante GGUF: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- Organizacion: https://zenlm.org
- Hanzo AI: https://hanzo.ai
- Blog: https://hanzo.blog/2026-12-21-zen7-zen8-satori-intelligence-acquisition-efficiency/
- Research Beta: https://hanzo.ai/beta/research
- Harness `hanzo-gen`: https://factory.hanzo.ai/hanzoai/gen
