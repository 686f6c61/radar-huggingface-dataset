# tenet-lab/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4 es una compilacion GGUF derivada de Qwen/Qwen3.6-35B-A3B, un modelo de lenguaje multimodal con arquitectura Mixture-of-Experts (MoE) desarrollado por el equipo de Qwen (Alibaba). El autor de esta variante es tenet-lab, que aplica un proceso propio de compactacion de expertos denominado Streaming REAP/HOPE para reducir el numero de parametros totales de 35,95B a 15,30B (una reduccion del 57,44%) manteniendo los 8 expertos activos por token y, por tanto, un coste de computo por token de aproximadamente 3B de parametros activos.

El modelo base combina atencion clasica (self_attn), capas GatedDeltaNet (linear_attn) y un bloque MoE con 256 expertos enrutados por capa, ademas de un modulo NextN MTP para decodificacion especulativa. La variante de tenet-lab reduce los expertos enrutados de 256 a 96 en las 40 capas del backbone y en el drafter MTP, conservando intactos los pesos de shared_expert, atencion y vision. El resultado es un modelo que cabe en GPUs de consumo de 12-16 GB y en Macs de 16 GB de memoria unificada sin offload por PCIe.

La relevancia actual de esta ficha es doble: por un lado, documenta una tecnica de compactacion de MoE (REAP con penalizacion de diversidad HOPE) que permite desplegar modelos de gran tamano en hardware asequible; por otro, el modelo incluye un proyector de vision multimodal, capacidades de tool calling y un modo de razonamiento conciso ("terse"), lo que lo hace candidato para pipelines de codigo, auditoria de seguridad de aplicaciones (AppSec) y asistentes locales con privacidad de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con MoE y GatedDeltaNet (linear_attn), mas bloque NextN MTP para decodificacion especulativa; vision tower multimodal |
| Parametros totales | 15,30B (14.855.840.896 segun safetensors del repo); el modelo base tiene 35,95B |
| Parametros activos | Aproximadamente 3B por token (top-8 expertos enrutados de 96 por capa) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de llama-server usa `-c 16384`) |
| Tipos de cuantizacion | CKA-Q4_K_M (9,20 GB / 8,57 GiB) y CKA-IQ3_M (6,86 GB / 6,38 GiB); proyector de vision en F16 (0,90 GB); expertos compartidos fijados en Q8_0; routers en F32; imatrix incluida |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer MoE que intercala capas de atencion estandar con capas GatedDeltaNet (atencion lineal) y un bloque MoE de 256 expertos enrutados con top-8 activo por token, ademas de expertos compartidos. Incorpora un modulo NextN MTP (multi-token prediction) que actua como drafter para decodificacion especulativa, y un proyector de vision para entrada image-text-to-text. Sobre esta base, tenet-lab aplica su pipeline `tenet compact` (v0.3.6+): puntua cada experto por capa con Router-Weighted Expert Activation Norm (REAP) y regulariza la seleccion con una penalizacion de diversidad coseno por pares (HOPE, lambda = 0,15) para evitar elegir expertos redundantes o clones. La compactacion reduce de 256 a 96 expertos enrutados en 41 bloques MoE (40 capas del backbone mas `mtp.0`), preservando shared_expert, self_attn, linear_attn y los pesos visuales.

La etapa 1 del proceso es una cirugia denominada Tri-Anchor Phase-Segmented Lancet, orientada a concision en las etiquetas think y a eliminar texto de relleno moralizante. La verificacion de ortogonalidad de subespacio reporta un `max_releakage` de 4,22e-09, por debajo del umbral de 1e-5. La calibracion de cuantizacion usa una importance matrix especifica para AppSec, AST de Python y diffs unificados. No se especifican en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original; la model card solo menciona DPO, Dr. GRPO/GSPO y LoRA Soup para el adaptador AppSec-Pro v4 separado.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo conciso: la variante Terse-Unslop v4 reduce la verbosidad de las etiquetas think y elimina texto de relleno.
- Generacion y edicion de codigo, con calibracion especifica para Python AST y diffs unificados.
- Vision multimodal (image-text-to-text) mediante el proyector `mmproj-model-f16.gguf`: lectura de capturas de pantalla y diagramas de arquitectura.
- Decodificacion especulativa con el drafter NextN MTP integrado, soportada por llama.cpp.
- Soporte de tool calling y function calling segun los tags del modelo (`endpoints_compatible`).
- Capacidades orientadas a agentes y razonamiento multi-paso, con un flujo de auditoria determinista de 2 turnos verificado en sandbox.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Adaptador opcional AppSec-Pro v4 (LoRA hot-swap) para triaje de seguridad, supresion de falsos positivos y generacion de parches no destructivos.

## Casos de uso

- Asistente de codigo en local: el modelo puede ejecutarse en una RTX 4090 o en un Mac de 16 GB con la cuantizacion Q4_K_M y generar o revisar codigo Python sin enviar el codigo a la nube, lo que encaja en entornos con requisitos de privacidad.
- Auditoria de seguridad de aplicaciones (AppSec): combinado con el adaptador AppSec-Pro v4 y la CLI `tenet audit`, permite triaje determinista de 2 turnos con verificacion en sandbox y generacion de parches; la model card reporta 4 avisos de seguridad de GitHub verificados en servidores MCP/RAG de codigo abierto.
- Revision de pull requests y diffs: la imatrix calibrada con diffs unificados y AST de Python mejora la calidad en tareas de analisis de cambios de codigo y deteccion de regresiones.
- Analisis de capturas y diagramas: con el proyector de vision se pueden pasar capturas de pantalla o diagramas de arquitectura para explicar errores, documentar sistemas o extraer informacion estructurada.
- Despliegue en edge y portatiles: la variante IQ3_M (6,38 GiB) cabe en GPUs de 8-12 GB y permite asistentes locales en portatiles sin conexion.
- Reproduccion de investigacion en compactacion de MoE: el repo publica `compact_report.json` con `keep_indices`, `reap_scores` y `router_mass` por capa, util para validar o replicar la tecnica REAP/HOPE.
- Servicio de inferencia compatible con OpenAI: al ejecutarse con `llama-server` expone un endpoint `/v1` compatible con clientes OpenAI, lo que facilita integrarlo en pipelines existentes.
- Decodificacion especulativa de bajo coste: el drafter MTP integrado acelera la generacion en llama.cpp sin necesidad de un modelo draft separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas del proceso de compactacion, no de calidad downstream:

| Metrica | Valor |
|---|---|
| Parametros totales (base a compactado) | 35,95B a 15,30B (-57,44%) |
| Expertos enrutados por capa | 256 a 96 (top-8 activo preservado) |
| Bloques MoE compactados | 41 (40 capas + mtp.0) |
| Releakage maximo de subespacio | 4,22e-09 (umbral < 1e-5) |
| Tamano Q4_K_M | 9,20 GB (8,57 GiB) |
| Tamano IQ3_M | 6,86 GB (6,38 GiB) |

## Requisitos de hardware

- VRAM estimada: 8,57 GiB para Q4_K_M y 6,38 GiB para IQ3_M en pesos; anadir aproximadamente 0,86 GiB si se usa el proyector de vision F16 y el espacio de cache KV segun contexto.
- GPU recomendadas: RTX 4090, RTX 4080, RTX 3090 y GPUs de 12-16 GB para Q4_K_M; GPUs de 8-12 GB para IQ3_M.
- Cabe en GPU de consumo: si, en tarjetas de 12-16 GB (Q4_K_M) y 8-12 GB (IQ3_M); tambien en Apple Silicon de 16 GB con memoria unificada, sin offload por PCIe.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama, LM Studio y endpoints compatibles con la API de OpenAI. No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La decodificacion especulativa con NextN MTP deberia reducir la latencia frente a generacion autoregresiva pura, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Qwen3.6-16B-A3B-Compact (este) | 15,30B / ~3B | no disponible | Apache 2.0 | GGUF | Compactacion REAP/HOPE del Qwen3.6-35B-A3B; vision y MTP incluidos |
| Qwen/Qwen3.6-35B-A3B (base) | 35,95B / ~3B | no disponible | Apache 2.0 | safetensors (y GGUF derivados) | Requiere ~22 GiB incluso en 4 bits segun la model card; sin compactar |
| Tenet-Qwen3.5-4B-Terse-Unslop-v4-LoRA | 4B | no disponible | no disponible | LoRA | Companion ligero del mismo autor, orientado a razonamiento conciso; no es multimodal segun la informacion disponible |

No se dispone de datos de benchmarks que permitan comparar la calidad de estos modelos entre si.

## Limitaciones y advertencias

- La compactacion de expertos es una modificacion estructural: puede degradar capacidades del modelo base en dominios poco representados en la calibracion (AppSec, Python, diffs). No hay evaluacion publicada de la perdida de calidad.
- La imatrix esta calibrada para tareas de codigo y seguridad; el rendimiento en otros dominios (redaccion general, matematicas, idiomas distintos del ingles) no esta documentado.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento adecuado en castellano sin evaluacion previa.
- Riesgo de alucinacion inherente a los modelos de lenguaje; en contextos de seguridad, las conclusiones del modelo deben verificarse en sandbox, como hace la propia CLI `tenet audit`.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y el autor es un proyecto pequeno: no hay validacion independiente de la tecnica ni de los resultados reportados.
- La fecha de creacion del repo (2026-12-06) y la referencia a Qwen3.6 deben tratarse con cautela; verificar la procedencia antes de usarlo en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y sus derivados pueden tener condiciones adicionales; conviene revisar la licencia de Qwen/Qwen3.6-35B-A3B.
- Los resultados de seguridad reportados (4 GHSA verificados) proceden del autor y no han sido replicados de forma independiente.
- El contexto maximo real no esta documentado; el ejemplo oficial usa 16.384 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tenet-lab/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Companion 4B: https://huggingface.co/tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-LoRA
- Repositorio Tenet Lab: https://github.com/mrAndreyIsachenko/tenet-lab
- DOI Zenodo: https://doi.org/10.5281/zenodo.24845085
