# wesjos/hs-rerank-1-openvino-fp16

## Resumen
hs-rerank-1-openvino-fp16 es una conversión no oficial a OpenVINO en precisión FP16 del modelo de reranking hindsight-ai/hs-rerank-1, un cross-encoder basado en ModernBERT desarrollado por Hindsight. Su función es puntuar pares consulta-documento para reordenar resultados de recuperación en arquitecturas RAG y sistemas de memoria, escenario en el que aplica alternativamente los ochenta cuarenta. No se ha publicado información sobre el número exacto de parámetros, aunque se infiere un tamaño del orden de 0,15 mil millones.

La relevancia de esta variante radica en la optimización para CPU Intel mediante OpenVINO: el autor reporta una reducción de 4,33 s a 1,69 s en una solicitud individual y de 25,8 s a 5,52 s con cuatro solicitudes concurrentes en un Intel Xeon Platinum 8275CL, midiendo la latencia de recuperación de Hindsight con presupuesto medio.

El modelo conserva el pipeline text-ranking del original y se distribuye con un servidor compatible con la API de Text Embeddings Inference que agrupa candidatos por longitud para reducir el padding y limita los streams por petición para mantener el servicio bajo carga.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cross-encoder ModernBERT (conversión a OpenVINO) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1.024 tokens por par por defecto en el servidor (límite máximo del modelo base no indicado) |
| Tipos de cuantización | FP16 (esta versión); no se documentan otras |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (repositorio de 0,3 GB en total) |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura ModernBERT configurada como cross-encoder: una codificación bidireccional conjunta de la consulta y el documento que produce una puntuación de relevancia por par. No dispone de tokens de ChatML ni generación de texto; su salida en el servidor es un logit bruto, y el extremo POST /rerank devuelve los puntajes ordenados de forma descendente.

Esta variante es una conversión de pesos a grafos OpenVINO en FP16 realizada por wesjos sobre hindsight-ai/hs-rerank-1. No se documentan detalles del entrenamiento original (número de tokens, composición del dataset, uso de RLHF/DPO o destilación). El autor reporta que la diferencia absoluta máxima de logit frente a la versión PyTorch FP32 es de 0,0027 y que el ordenamiento producido coincide (Spearman 1,0) en el conjunto de evaluación utilizado.

## Capacidades
- Reranking de pasajes o documentos para una consulta dada, mediante puntuación de pares texto-texto.
- Optimización para CPU Intel mediante OpenVINO, con modos de throughput y agrupación por longitud.
- Servidor HTTP compatible con la API de Text Embeddings Inference (POST /rerank) con puntajes de logit en orden descendente.
- Integración con Hindsight como proveedor de reranker mediante variables de entorno (HINDSIGHT_API_RERANKER_PROVIDER=tei y HINDSIGHT_API_RERANKER_TEI_URL).
- Control de concurrencia de peticiones y de streams por petición (RERANK_POOL_SIZE, RERANK_PARALLEL_BUCKETS, RERANK_PARALLEL_MAX).
- Recorte de pares a 1.024 tokens por defecto.
- Soporte multilingüe limitado a inglés y chino.

## Casos de uso
- Búsqueda y RAG en producción sobre CPU: sustituir un reranker PyTorch FP32 por esta versión OpenVINO FP16 reduce la latencia de 3,83 s a 1,08–1,26 s por petición con 56 candidatos en un Xeon de 16 hilos lógicos, lo que permite reordenar resultados de recuperación en servicios sin GPU.
- Memoria vectorial y agentes con Hindsight: configurando el proveedor TEI de Hindsight hacia el servidor incluido, se acelera el recall de la fase de recuperación (2,6 veces en una sola petición y 4,7 veces con cuatro concurrentes en el Xeon Platinum 8275CL), escenario típico de asistentes con memoria persistente.
- Servidores multi-usuario en CPU compartida: el servidor agrupa candidatos por longitud y acota los streams por petición (hasta 6 de 8 slots en CPU de 16 hilos), lo que permite atender consultas de varios usuarios simultáneamente sin saturar los hilos.
- Despliegue edge o on-premise sin GPU: con un artefacto de 0,3 GB en OpenVINO IR, el modelo puede ejecutarse en nodos CPU dentro de clústeres de búsqueda empresarial, cumpliendo requisitos de infraestructura sin aceleradores dedicados.
- Reordenación de resultados de búsqueda web o documental en inglés o chino: para consultas y documentos en esos dos idiomas, el cross-encoder puntúa relevancia con precisión superior a un embedding de primer nivel, ideal para reordenar top-k antes de entregar resultados.
- Evaluación offline de calidad de recuperación: el servidor expone los logits brutos, lo que permite alinear rankings y comparar entre configuraciones (PyTorch FP32 frente a OpenVINO) en una validación continua de pipelines de búsqueda.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publicamediatureas de latencia para tareas de reranking:

| Configuración (Xeon Platinum 8275CL, 16 hilos lógicos, 56 pares por petición) | Tiempo por petición |
|---|---:|
| PyTorch FP32, 8 hilos | 3,83 s |
| OpenVINO FP16, 8 hilos, padding completo | 5,4 s |
| OpenVINO FP16, 8 hilos, ordenado y recortado | 1,77–1,95 s |
| OpenVINO throughput, 6 streams, buckets por longitud | 1,08–1,26 s |
| 4 peticiones concurrentes | Mediana 2,74 s, máximo 3,96–4,41 s |
| 6 peticiones concurrentes | Mediana 3,23 s, máximo 5,39–5,53 s |

Hindsight recall con budget=mid:

| Carga | Sin OpenVINO | Con OpenVINO | Aceleración |
|---|---:|---:|---:|
| Una petición | 4,33 s | 1,69 s | 2,6× |
| 4 peticiones concurrentes | 25,8 s | 5,52 s | 4,7× |

Diferencia máxima absoluta de logit respecto a PyTorch FP32: 0,0027; Spearman 1,0 en el conjunto evaluado. Los pares consulta-documento del benchmark tienen una mediana de 123 tokens y un máximo de 603.

## Requisitos de hardware
- No necesita GPU: el formato OpenVINO está diseñado para CPU Intel y también admite iGPU/GPU Intel mediante el runtime de OpenVINO, aunque el autor solo reporta mediciones en CPU.
- CPU de referencia: Intel Xeon Platinum 8275CL con 16 hilos lógicos; la latencia escalada con el número de hilos se indica en los benchmarks (8 hilos, 6 streams).
- VRAM/RAM estimada: no disponible con exactitud; el repositorio ocupa 0,3 GB, por lo que el modelo cabe en cualquier equipo convencional.
- No hay evidencia de despliegue en GPUs NVIDIA (A100, H100, RTX 4090), que no son el objetivo de esta conversión.
- Opciones de despliegue: servidor propio basado en openvino + fastapi + uvicorn + tokenizers + numpy, compatible con la API de Text Embeddings Inference; el autor no documenta contenedores o imagen Docker.
- Latencia y throughput publicados: ver la tabla de benchmarks anterior (1,08–1,26 s por petición con throughput mode; 2,74 s de mediana con 4 concurrentes).
- Variables de despliegue relevantes: RERANK_POOL_SIZE=8, RERANK_PARALLEL_BUCKETS=1, RERANK_PARALLEL_MAX=6.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Rendimiento reportado |
|---|---|---|---|---|---|
| hindsight-ai/hs-rerank-1 (original) | No disponible | No disponible | en, zh | MIT | Base de esta conversión; en el benchmark del autor, PyTorch FP32 tarda 3,83 s por petición |
| wesjos/hs-rerank-1-openvino-fp16 | No disponible | 1.024 tokens/petición por defecto en el servidor | en, zh | MIT | 1,08–1,26 s por petición con throughput mode; 4,7× de aceleración con 4 concurrentes |
| Alternativas de reranking cross-encoder (p. ej. familia BGE-reranker) | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos directos con otros rerankers en la información proporcionada.

## Limitaciones y advertencias
- Es una conversión no oficial realizada por un tercero (wesjos), no por el autor original del modelo; su validación se limita al conjunto de evaluación del autor.
- Solo cubre inglés y chino; no hay soporte documentado para castellano ni otros idiomas.
- La ventana del servidor se recorta a 1.024 tokens por par por defecto; los documentos más largos se truncan, lo que puede degradar la relevancia.
- La diferencia de logit de 0,0027 frente a FP32 puede inducir cambios de orden en empates muy ajustados, aunque el ranking coincidió en la prueba publicada.
- No se han publicado benchmarks estándar de calidad de recuperación (nDCG, MRR, MAP), por lo que la calidad frente a otros rerankers no es verificable con los datos disponibles.
- Solo hay mediciones en un único modelo de CPU (Intel Xeon Platinum 8275CL); el rendimiento en otras CPUs o en GPUs no está documentado.
- Requiere instalar el servicio manualmente (openvino, fastapi, uvicorn, tokenizers, numpy) y no se publica imagen Docker ni empaquetado listo para producción.
- El modelo devuelve logits brutos, no puntuaciones normalizadas en [0,1]; quien lo integre debe aplicar su propia transformación (sigmoide, escala, umbralización).
- Sesgo de dominios y distribución de entrenamiento: no disponible; no hay información sobre sesgos conocidos del modelo original.
- Licencia MIT: permite uso comercial, pero conviene conservar los avisos de copyright de Hindsight y de la conversión.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/wesjos/hs-rerank-1-openvino-fp16
- Modelo base original: https://huggingface.co/hindsight-ai/hs-rerank-1
- Proyecto Hindsight: no disponible (el README referencia Hindsight sin enlace directo)
- Paper o publicación de benchmarks: no disponible
- Demos o repositorios adicionales: no disponible
