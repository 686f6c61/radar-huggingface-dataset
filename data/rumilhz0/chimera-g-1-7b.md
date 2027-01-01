# Rumilhz0/Chimera-G-1.7B

## Resumen

Chimera-G-1.7B es un modelo de reranking listwise de 1.700 millones de parametros desarrollado por Rumilhz0, derivado mediante ajuste fino de Qwen/Qwen3-1.7B. Forma parte de la serie Chimera-G, orientada a actuar como juez de memoria local y modelo de enrutamiento para pipelines RAG de agentes de IA y para el sistema Chimera Memory. Su tarea principal es puntuar y reordenar listas de documentos candidatos en el contexto de la memoria de un agente, no generar texto libre.

Es relevante porque esta disenado para ejecutarse en hardware de consumo: el paquete se distribuye como LoRA BF16 compacto de 219 MB con una cabeza Set-Transformer propia denominada Chimera-LBNL-v2, y con cuantizacion NF4 fusionada ocupa unos 1,85 GB de VRAM, lo que permite desplegarlo en GPUs de portatil de 6 GB. La licencia Apache 2.0, heredada del modelo base, facilita su uso comercial y su integracion en entornos locales.

La model card reporta un ROC-AUC ciego de 0,9162, un rendimiento de 0,9935 en el escenario de cambio de tema y 0,9190 en correferencia, metricas orientadas especificamente a la seleccion de fragmentos de memoria relevantes en conversaciones multi-turno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-1.7B con cabeza Set-Transformer Chimera-LBNL-v2 para reranking listwise |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (LoRA fusionado) y 4-bit NF4 (via bitsandbytes >= 0.45.0) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (paquete de 219 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer denso de 1.700 millones de parametros, y anade una cabeza de reranking listwise basada en Set-Transformer llamada Chimera-LBNL-v2. Esta cabeza procesa conjuntamente el conjunto de documentos candidatos, lo que permite puntuar una lista completa en una sola pasada en lugar de evaluar cada par consulta-documento de forma independiente, una caracteristica propia del reranking listwise.

El paquete distribuido contiene un adaptador LoRA en BF16 mas la cabeza mencionada, con un total de 219 MB en safetensors, y la documentacion indica que soporta una fusion local de flujos ("stream-merge") en 12 segundos, ademas de un comando de fusion (`chimera_g.merge`) para generar pesos combinados. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se emplearon tecnicas de RLHF o DPO. La model card indica que solo se distribuyen pesos y configuracion, sin registros privados de usuarios ni datasets propietarios.

## Capacidades

- Reranking listwise: puntua y reordena listas de documentos candidatos en una unica pasada, no solo pares individuales.
- Juez de memoria para agentes: evalua la relevancia de fragmentos de memoria de agente y decide que recuperar en cada paso.
- Enrutamiento: la serie se describe como modelos de routing para pipelines de RAG.
- Manejo de cambio de tema en conversaciones: la metrica de Topic-Switch (0,9935) indica buen comportamiento cuando la conversacion cambia de asunto y la memoria antigua deja de ser relevante.
- Resolucion de correferencia: metrica de correferencia de 0,9190, util para enlazar menciones a entidades previas en el historial.
- Procesamiento por segmentos: los datos de latencia mencionan hasta 15 segmentos y 28 documentos, lo que indica soporte de listas de documentos y contextos segmentados.
- Multilingue limitado: chino e ingles.
- Servidor local compatible con endpoints `/v1/rerank` y `/v1/spinal`.

## Casos de uso

- Memoria de agente en produccion: el modelo actua como juez que decide que fragmentos del historial o de la base de conocimiento son relevantes para el turno actual; su ROC-AUC de 0,9162 lo hace adecuado para filtrar ruido antes de pasar contexto al modelo generador.
- Reduccion de contexto en RAG: dado un conjunto de 20-30 documentos recuperados por un retriever vectorial, el modelo los reordena y permite quedarse con el top-k, reduciendo tokens enviados al LLM y el coste por consulta.
- Asistentes conversacionales multi-turno: su rendimiento en Topic-Switch (0,9935) y correferencia (0,9190) permite mantener la memoria coherente cuando el usuario vuelve a un tema anterior o referencia entidades mencionadas antes.
- Despliegue en portatil o estacion de trabajo sin GPU de datacenter: con 1,85 GB en NF4 y latencias p50 de 749-827 ms en una RTX 3060 Laptop de 6 GB, es viable para desarrollo local y prototipado de agentes en entornos sin servidor.
- Reranking en pipelines de busqueda empresarial en chino e ingles: puede colocarse como segunda etapa tras un retriever BM25 o denso para mejorar la precision en corpus bilingues.
- Evaluacion offline de memorias de agente: la cabeza listwise permite puntuar conjuntos de recuerdos generados por distintos disenos y comparar politicas de memoria con una metrica uniforme.
- Servidor local con API compatible: con `chimera_g.server` expuesto en el puerto 18474, puede integrarse como microservicio detras de un orquestador de agentes sin dependencias de nube.

## Benchmarks y rendimiento

Datos publicados en la model card:

| Metrica | Resultado |
|---|---|
| Blind ROC-AUC | 0,9162 |
| Blind ROC-AUC 1P | 0,9140 |
| Hard-split @Rec80% FP | 136 |
| Topic-Switch | 0,9935 |
| Coref | 0,9190 |
| Latencia p50 (RTX 3060 Laptop 6 GB, 28 docs) | 749-827 ms |
| Latencia p95 (15 segmentos) | 9,36 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MTEB) en la informacion disponible. Las metricas anteriores son propias del autor y no se comparan en la model card con modelos externos.

## Requisitos de hardware

- VRAM estimada: 1,85 GB con cuantizacion 4-bit NF4 fusionada; en BF16 el peso del modelo base de 1,7B ocupa aproximadamente 3,4 GB mas la cabeza.
- Tier recomendado por el autor: Tier 2, GPU de portatil de 6 GB como uso diario.
- GPU recomendadas: RTX 3060 Laptop 6 GB (medicion oficial); cabe tambien en GPUs consumer de 8-12 GB (RTX 3060 Ti/4060/4070) y en GPUs de datacenter (A100, H100, L40S) sin necesidad de cuantizacion.
- Cabe en consumer GPU: si, desde 4 GB segun la matriz de tiers del proyecto, y recomendado a partir de 6 GB.
- Opciones de despliegue: servidor propio `chimera_g.server` con endpoints `/v1/rerank` y `/v1/spinal`; cuantizacion NF4 con bitsandbytes >= 0.45.0; fusion previa de LoRA con `chimera_g.merge`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: p50 de 749-827 ms con 28 documentos y p95 de 9,36 s con 15 segmentos en RTX 3060 Laptop 6 GB; tiempo de fusion local de 12 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chimera-G-1.7B | 1,7B | No disponible | Reranking listwise / juez de memoria | Apache 2.0 | Hugging Face y GitHub del autor |
| Qwen3-1.7B (base) | 1,7B | No disponible | Generacion de texto | Apache 2.0 | Hugging Face |
| Alternativas de reranking especificas | No disponible | No disponible | Reranking | No disponible | No disponible |

No se han proporcionado datos de modelos comparables de la misma categoria en la informacion disponible; la model card no incluye comparativa frente a otros rerankers.

## Limitaciones y advertencias

- Solo cubre chino e ingles; no hay soporte declarado para castellano ni otros idiomas.
- Es un modelo de reranking, no de generacion: no debe usarse como LLM conversacional.
- Las metricas de rendimiento son autoinformadas por el autor y no se acompanan de comparativa independiente ni de evaluacion en benchmarks publicos estandar.
- Al ser un ajuste fino comunitario, no esta afiliado ni respaldado oficialmente por Qwen Team ni Alibaba Cloud.
- Riesgo de alucinacion en las puntuaciones: al ser un juez de memoria, una ordenacion incorrecta puede degradar la calidad del contexto entregado al modelo generador; conviene validar con datos propios.
- La longitud de contexto no se publica, por lo que no se puede garantizar el comportamiento con listas de documentos o segmentos muy largos; los datos de latencia solo llegan a 15 segmentos.
- No se documenta el proceso de entrenamiento ni la composicion de datos, lo que dificulta evaluar sesgos.
- El endpoint `/v1/spinal` y la cabeza Chimera-LBNL-v2 son especificos de este proyecto y requieren su servidor; no hay integracion declarada con herramientas estandar de serving.
- Uso comercial permitido por Apache 2.0, con obligacion de conservar avisos de licencia y NOTICE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rumilhz0/Chimera-G-1.7B
- Repositorio del proyecto Chimera-G: https://github.com/rumilhz/chimera-g
- Repositorio de Chimera Memory: https://github.com/rumilhz/chimera-memory
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Matriz de tiers de hardware y documentacion: https://github.com/rumilhz/chimera-g#readme
