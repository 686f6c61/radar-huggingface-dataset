# star-ga/mind-mem-4b

## Resumen

mind-mem-4b es un fine-tune completo del modelo Qwen/Qwen3.5-4B desarrollado por star-ga, disenado como asistente de memoria consciente de gobernanza para el proyecto MIND-Mem, una capa de memoria auditable y tolerante a contradicciones orientada a agentes de programacion compatibles con MCP (Model Context Protocol). El modelo resuelve un problema muy concreto: gestionar conocimiento persistente en agentes de codigo con operaciones de memoria estructuradas (promocion de bloques, grafos de conocimiento, politicas de eviccion, circuit breakers) sin alucinar las APIs del runtime.

Se trata de un modelo denso de 4.205 millones de parametros, con licencia Apache 2.0 y un solo idioma declarado (ingles). Es relevante ahora porque publica resultados de evaluacion propios muy altos (133/133 sondas en los checkpoints v4.1.1) sobre superficies de herramientas MCP, aunque el propio autor advierte que esos resultados corresponden a una instantanea concreta del entrenamiento (83 herramientas registradas frente a las 107 del runtime actual).

El modelo se publica como pesos safetensors y tambien en formato GGUF, con un repositorio de 80,8 GB que incluye multiples revisiones anotadas (v4.1.0, v4.0.0-base, v3.12.0) en ramas de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-4B, tipo `qwen3_5_text`) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (formatos especificos no disponibles) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La arquitectura base es la de Qwen3.5-4B, un transformer denso de 4,2 mil millones de parametros orientado a generacion de texto. El ajuste es un full fine-tune (no LoRA ni QLoRA) realizado por star-ga sobre el corpus propio de MIND-Mem, con tags que indican instruccion-tuning, soporte conversacional y uso de herramientas. No se dispone de informacion publica sobre el numero de tokens de entrenamiento, composicion exacta del dataset, ni si hubo fases de RLHF o DPO.

El elemento diferencial del entrenamiento es la codificacion en los pesos de una "superficie de herramientas" MCP concreta. La model card detalla que los pesos v4.1.1 se entrenaron contra 83 herramientas registradas en una revision congelada, con addendums incrementales: el addendum r3 (CircuitBreaker, set_active_policy, propagate_lineage_staleness, validacion de bloque con parafraseo) y el addendum r4 (anclas del enum KernelKind, con 8 ejemplos de anclaje). El autor documenta explicitamente que el recuento de herramientas se midio con un script AST (`scripts/count_mcp_tools.py`) y que el cardinal de feature flags se corrigio de 35 a 38 tras medirlo, lo que refleja una practica de verificacion inusual y transparente frente a las cifras "afirmadas pero no medidas".

## Capacidades

- Generacion de texto conversacional multi-turno orientada a instrucciones.
- Conocimiento memorizado de la superficie de herramientas MCP de MIND-Mem: 83 herramientas en la revision de entrenamiento v4.1.1, incluyendo 107 en el runtime del paquete mind-mem 5.0.8 (fuera de cobertura de los pesos).
- Dominio de las superficies v4: `tier_memory` (promocion de bloques, semantica CAS con `block_version`, `StaleVersionError`), `cognitive_kernel` (valores del enum `KernelKind`: `SURPRISE_WEIGHTED`, `LINEAGE_FIRST`, `RECENT_FIRST`, `CONTRADICTS_FIRST`, `GRAPH_WALK`, `DEFAULT`), `surprise_retrieval` (rango `[0.0, 1.0]`, variantes de `FallbackPolicy`), grafo de conocimiento (`block_kinds`, `block_metadata`, `kind_summaries`, `embedding_pipeline`, `consolidation_worker`).
- Conocimiento de superficies de resiliencia: `eviction` (politicas `LRU`/`LOW_SURPRISE`/`AGE`/`COMPOSITE`), `federation`, `self_editing` (flujo propose/approve/reject sin mutacion directa), `pq` (codec de cuantizacion de producto con `M=32`, `K=256`), `hnsw_kind_index`, `circuit_breaker` (`CircuitState`: `CLOSED`/`OPEN`/`HALF_OPEN`), `backpressure`, `health` (7 sondas integradas).
- Conocimiento de observabilidad y fundamentos: `observability` (contadores, gauges, histogramas, `MAX_CARDINALITY=10000`, centinela `"__overflow__"`), `logging_context`, `feature_flags` (38 flags en la revision entrenada, `ALL_V4_FLAGS`).
- Tool calling y function calling orientado a las firmas y contratos de las herramientas MCP.
- Capacidad de responder consultas factuales sobre contratos de API con anclaje, incluida la correccion de valores confundidos (`KIND_DECAY['cites'] = 0.8` frente al 0.4 de `refines`).
- Capacidades de agente y razonamiento multi-paso en el dominio de gestion de memoria.
- Sin capacidades de vision, audio ni modo de razonamiento expandido documentadas.

## Casos de uso

- Agente de codigo con memoria auditable: el modelo gestiona la capa MIND-Mem de un asistente de programacion, promocionando bloques entre tiers, registrando metadatos y validando ediciones mediante el flujo propose/approve/reject sin mutacion directa.
- Asistente de consulta de API propietaria: ayuda a desarrolladores a usar correctamente el SDK mind-mem, respondiendo desde los nombres exactos de funciones, firmas y valores de enum memorizados en los pesos.
- Servidor MCP en produccion: se expone via tool calling para que un orquestador delegue operaciones de consolidacion, refresco de resumenes por kind y registro de embeddings.
- Auditoria y trazabilidad de decisiones de memoria: resuelve consultas sobre politicas de eviccion, flags activo e historial de conflictos de federacion mediante los contratos documentados.
- Diagnostico de fallos de memoria: interpreta condiciones de error especificas (`StaleVersionError`, `EmbeddingFailureError`, `FeatureDisabledError`) y propone el flujo de recuperacion segun los contratos aprendidos.
- Migracion de versiones del runtime: asiste en la brecha entre la superficie entrenada (83 herramientas) y la actual (107), aunque el propio autor advierte que no debe tomarse como fuente de verdad para las herramientas nuevas.
- Integracion con knowledge graph local: soporta flujos de etiquetado multietiqueta de bloques (`add_kind_tag`/`get_kind_tags`) y validacion de esquemas de metadatos con TTL.

## Benchmarks y rendimiento

| Evaluacion | v4.1.0 | v4.1.1 |
|---|---|---|
| Superficie de sondas | 131 (109 principales + 22 holdout) | 133 (111 principales + 22 holdout; 2 sondas nuevas de enum `KernelKind`) |
| Resultado | 131/131 | 133/133 |
| Parafraseo de `KernelKind` | Alucinaba valores `REMEMBER/FORGET/PROMOTE` ante consulta directa | Responde correctamente 6 valores del enum |
| Addendum de entrenamiento | r3 (18 addendum x 32 de sobremuestreo) | r4 (26 addendum x 32 de sobremuestreo, 8 ejemplos de anclaje `KernelKind`) |

Nota del autor: el 133/133 es el resultado reportado sobre la evaluacion del checkpoint, no una evaluacion independiente de todas las herramientas del runtime actual. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 8,4 GB de pesos mas las activaciones, en torno a 10-12 GB en configuracion practica.
- VRAM estimada en cuantizaciones GGUF: alrededor de 4-5 GB en Q4_K_M, 3 GB en Q3 y 2,5 GB en Q2, valores orientativos para 4,2 mil millones de parametros.
- GPU recomendadas para produccion: A100 40 GB, H100, L40S; tambien son adecuadas GPUs consumer de 12-16 GB.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) sin problemas en BF16, y en RTX 3060/4060 (12 GB) en cuantizacion Q8 o Q4.
- Opciones de despliegue: transformers (libreria declarada), vLLM, TGI, llama.cpp y Ollama mediante los ficheros GGUF del repositorio.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|---|
| mind-mem-4b (este) | 4,2 B | no disponible | Apache 2.0 | HF, safetensors + GGUF | Especializado en MIND-Mem/MCP; solo ingles |
| Qwen/Qwen3.5-4B (base) | 4,2 B | no disponible | no disponible en la informacion | HF | Modelo base sin especializacion en MIND-Mem |
| Alternativas genericas de 4B para agentes | no disponible | no disponible | no disponible | no disponible | No se han identificado comparables directos en la informacion proporcionada |

## Limitaciones y advertencias

- Cobertura desactualizada de herramientas: los pesos conocen 83 herramientas MCP frente a las 107 del runtime mind-mem 5.0.8; el propio autor aclara que el registro de herramientas en runtime no amplia la cobertura del modelo.
- Flags de feature flags desactualizados: los pesos conocen 38 entradas de `ALL_V4_FLAGS` frente a 52 en el arbol actual.
- Riesgo de alucinacion en contratos de API: aunque el modelo reduce el confabulado respecto a versiones previas, las consultas fuera del corpus entrenado pueden producir firmas o valores de enum inventados.
- Restriccion de idioma: solo declarado en ingles (`en`), sin garantias en castellano ni otras lenguas.
- Longitud de contexto no documentada: no es posible dimensionar ventanas largas sin consultar la configuracion de Qwen3.5-4B subyacente.
- Evaluacion propagandistica: el 133/133 es una cifra reportada por el autor sobre sondas propias (109 principales + 22 holdout), sin evaluacion independiente.
- Sesgos: no se han documentado sesgos especificos ni analisis de seguridad en la informacion disponible.
- Uso comercial: la licencia Apache 2.0 lo permite, pero debe verificarse la licencia del modelo base Qwen3.5-4B antes de desplegarlo en produccion.
- Revisiones multiples: el repositorio apunta `main` a v4.1.1 y fija versiones previas en ramas `v4.1.0`, `v4.0.0-base` y `v3.12.0`; conviene fijar una revision concreta en produccion.
- Tamano del repositorio: 80,8 GB, lo que puede complicar el alojamiento en entornos con cuotas de almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/star-ga/mind-mem-4b
- Repositorio MIND-Mem: https://github.com/star-ga/mind-mem
- Paquete PyPI mind-mem 5.0.8: https://pypi.org/project/mind-mem/5.0.8/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
