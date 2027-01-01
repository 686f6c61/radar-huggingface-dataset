# Rumilhz0/Chime-G-0.6B

## Resumen
Chime-G-0.6B es un modelo de reranking de 0,6 mil millones de parametros desarrollado por Rumilhz0 como parte de la serie Chime. Se presenta como una "puerta de memoria" (memory gate) ligera para el sistema Chimera Memory, orientada a puntuar y filtrar fragmentos recuperados antes de que lleguen al modelo generativo principal. La arquitectura declarada en la metadata del Hub es qwen3, mientras que la model card describe "Unified Qwen3 Architecture L2 Memory Gate", con la cabeza de salida (`lm_head`) eliminada y pesos fusionados en BF16, lo que lo deja listo para usar como reordenador.

El modelo es un fine-tune del reranker Yuanbao-Search/Yuanbao-Reranker-0.6B de Tencent, disponible bajo licencia Apache 2.0, con soporte de chino e ingles. Su relevancia actual radica en que ocupa un nicho muy concreto: routers y gates de memoria para agentes que corren en GPUs de gama baja (entrada) o Apple Silicon, con latencias declaradas de 454 ms en una RTX 3060 para 28 documentos.

Pese a ser un modelo de reranker, la metadata del Hub indica un total de 595.776.512 parametros y un pipeline de text-ranking. No se detallan en la informacion disponible datos sobre el proceso de entrenamiento ni sobre el contexto maximo de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (unified Qwen3-0.6B arch, `lm_head` stripped) |
| Parametros totales | 595.776.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16; NF4 (opcional, via bitsandbytes >=0.45.0) |
| Idiomas soportados | zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (UTF-8 merged BF16) |

## Arquitectura y entrenamiento
Segun la model card, Chime-G-0.6B emplea una arquitectura Qwen3 unificada orientada a L2 Memory Gate, derivada del reranker Yuanbao-Search/Yuanbao-Reranker-0.6B de Tencent. Los pesos se distribuyen como `.safetensors` fusionados en BF16, con la `lm_head` eliminada, lo que convierte el modelo directamente en un reordenador de texto sin capacidad de generacion libre. La model card menciona dos niveles (L1 y L2) en la serie Chime, con Chime-G en el papel de "gate" y un modelo complementario Chime-S-0.3B para el enrutado spinal.

No se han publicado en la informacion disponible detalles sobre el corpus de entrenamiento (numero de tokens, composicion del dataset, tecnicas de alineacion como RLHF o DPO), tematica del dataset de fine-tuning ni sobre el proceso exacto de destilacion o ajuste respecto al modelo base. La model card indica cumplimiento de "clean .safetensors weights with zero private logs or proprietary datasets", pero no ofrece cifras.

## Capacidades
- Reranking de texto: puntuacion de relevancia de fragmentos y documentos frente a una consulta.
- Filtrado de memoria para agentes: emision de decisiones de compuerta (gate) sobre recuperaciones en pipelines de memoria de agente (agent-memory).
- Operacion por segmentos: soporta inferencia multi-segmento sin timeout segun la model card (15 segmentos en p95 < 8 s).
- Idiomas: chino (zh) e ingles (en).
- Integracion con el stack Chime: lanzamiento mediante `chime-server` junto con Chime-S-0.3B para enrutado spinal.
- No dispone de generacion libre de texto, tool calling, vision, audio ni modo thinking.

## Casos de uso
- Reranking de resultados de un RAG en produccion: el modelo puntua los fragmentos recuperados por un retriever vectorial antes de pasarlos al LLM generativo, reduciendo el contexto consumido y mejorando la precision; su tamano de 0,6B y su licencia Apache-2.0 facilitan el despliegue en infraestructura propia.
- Puerta de memoria en agentes de largo plazo: integrado en Chimera Memory como gate L2, filtra recuerdos candidatos en funcion de la consulta actual. Es adecuado porque el modelo fue disenado especificamente para este rol y ofrece metricas de ROC-AUC elevadas (0,9005 en blind benchmark).
- Atencion al cliente con memoria persistente: el modelo decide que entradas de la memoria del cliente son relevantes en cada turno. Su soporte zh/en cubre mercados hispanohablantes y chinos.
- Enrutado de segmentos en pipelines multi-agente: usado junto a Chime-S-0.3B para decidir que segmento de memoria o que cadena de herramientas activar. Su latencia p95 declarada (< 8 s para 15 segmentos) lo hace apto para orquestacion en linea.
- Despliegue en equipos de desarrollo y estaciones de trabajo: con 1,29 GB en BF16 o mediante cuantizacion NF4 cabe en GPUs consumer de 6-8 GB, permitiendo pruebas locales del pipeline completo sin depender de un reranker alojado.
- Filtrado previo en sistemas de busqueda empresarial: reordena documentos candidatos en un buscador interno antes de mostrarlos en la interfaz, reduciendo falsos positivos con una latencia p50 declarada de 454 ms en RTX 3060 para 28 documentos.
- Deteccion de cambios de tema: la model card reporta 0,9936 en task "Topic-Switch", lo que sugiere su uso para decidir si una nueva consulta pertenece al mismo hilo conversacional.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye metricas especificas del dominio de memory gating y reranking:

| Metrica | Valor |
|---|---|
| Blind ROC-AUC | 0,9005 |
| Blind ROC-AUC (1P) | 0,8992 |
| Hard split @Rec80% FP | 132 |
| Topic-Switch | 0,9936 |
| Latencia p50 (28 docs) | 454 ms (RTX 3060 6 GB) |
| Latencia p95 (15 segmentos) | 5,00 s |
| Latencia CPU (Ryzen 7 5800H) | 9,6 s / 10 docs · 21,8 s / 28 docs |
| Memoria en pesos | 1,29 GB (BF16) |

Los valores de comparativa frente a otros rerankers no estan disponibles en la model card.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1,29 GB en BF16 para los pesos; en la practica, y segun la model card, es viable en GPUs de 6 GB (RTX 3060). La cuantizacion NF4 con bitsandbytes puede reducir aun mas el consumo, orientada a GPUs de 6-8 GB.
- GPU recomendadas: RTX 3060 6 GB como minimo; RTX 3090 / RTX 4090, A100 y H100 sobran en capacidad y proporcionarian menor latencia.
- Cabe en GPU consumer: si, en cualquier GPU con 6 GB o mas; en Apple Silicon tambien esta soportado.
- CPU: viable pero no recomendada para uso interactivo; la model card reporta 9,6 s (10 docs) y 21,8 s (28 docs) en Ryzen 7 5800H.
- Opciones de despliegue: `chime-server` del repositorio chime-models; en teoria compatible con stacks estandar para transformers/Qwen3 por la arquitectura unificada, pero la model card solo documenta la ruta de `chime-server`. El uso con vLLM, llama.cpp o Ollama no se detalla en la informacion disponible.
- Throughput y latencia: p50 de 454 ms para 28 documentos en RTX 3060 6 GB; p95 de 5,00 s para 15 segmentos; en CPU, 9,6-21,8 s segun numero de documentos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chime-G-0.6B | 0,6 B | no disponible | Blind ROC-AUC 0,9005; latencia p50 454 ms (RTX 3060) | Apache-2.0 | Hugging Face (Rumilhz0) |
| Yuanbao-Search/Yuanbao-Reranker-0.6B | ~0,6 B (base) | no disponible | No publicado en la informacion disponible | Apache-2.0 | Hugging Face |
| Chime-S-0.3B | 0,3 B | no disponible | No especificado (companero de enrutado) | Apache-2.0 (coherente con la serie, por confirmar) | Hugging Face (Rumilhz0) |
| Otros rerankers 0,3-1B (bge-reranker, mxbai-rerank, etc.) | 0,3-1 B | no disponible | No comparado en la model card | Variable | Hugging Face |

La model card no ofrece una comparativa cara a cara con rerankers generalistas.

## Limitaciones y advertencias
- Modelo especializado: no es un LLM generativo. Su utilidad se limita a tareas de scoring, gate y reranking; no puede usarse para generacion de texto, herramientas ni razonamiento abierto.
- Cobertura linguistica reducida: solo chino e ingles. Su comportamiento en castellano no esta validado y no se recomienda su uso en produccion sin evaluacion previa.
- Sesgos y alucinaciones: no hay informacion sobre evaluaciones de sesgo o robustez frente a distribuciones fuera del dominio de memoria de agente y reranking.
- Longitud de contexto no declarada: la model card no indica el limite maximo de tokens por documento ni el contexto combinado consulta + documento, por lo que debe validarse en el caso de uso antes de confiar en entradas largas.
- Rendimiento en CPU: la model card desaconseja su uso en CPU x86 para aplicaciones interactivas; en produccion es necesario contar con GPU.
- Licencia Apache-2.0: permisiva para uso comercial, pero el modelo es un derivado comunitario de Yuanbao-Reranker de Tencent, sin afiliacion oficial con Tencent; conviene revisar NOTICE y LICENSE por requisitos de atribucion.
- Ecosistema y soporte: el modelo tiene 0 descargas y 1 like en el momento de redactar esta ficha; la madurez, trayectoria de mantenimiento y comunidad son minimas. Conviene probar el modelo en produccion con una evaluacion propia antes de depender de el.
- Dependencias especificas: la integracion declarada es a traves de `chime-server` y del stack Chimera Memory; fuera de ese ecosistema puede requerir adaptadores adicionales.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Rumilhz0/Chime-G-0.6B
- Coleccion Chime Series en Hugging Face: https://huggingface.co/collections/Rumilhz0/chime-series-chime-g-and-chime-s-6b3726754f7d48cd927f26da
- Repositorio de modelos Chime: https://github.com/rumilhz/chime-models
- Repositorio de Chimera Memory: https://github.com/rumilhz/chimera-memory
- Modelo base upstream (Tencent): https://huggingface.co/Yuanbao-Search/Yuanbao-Reranker-0.6B
