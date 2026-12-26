# zhiwuyazhe-fjr/dual-head-multihop-rag

## Resumen

Dual-Head Multi-Hop RAG Selector es un modelo de clasificación de texto basado en ModernBERT, desarrollado por el usuario zhiwuyazhe-fjr a partir del backbone Alibaba-NLP/gte-reranker-modernbert-base (149M de parámetros). Su función es actuar como cabecera de decisión en pipelines de generación aumentada por recuperación (RAG) multi-salto: dado un historial de pasajes ya seleccionados y un pasaje candidato, predice simultáneamente la probabilidad de ganancia marginal y la de suficiencia de evidencia, permitiendo decidir si conviene seguir recuperando o detener la cadena.

El problema que resuelve es el de la parada temprana inadecuada en RAG multi-hop, donde los ránkeres convencionales evalúan pasajes de forma aislada sin considerar la evidencia acumulada. El modelo se entrenó sobre 2.000 preguntas de HotpotQA y MuSiQue (21.040 ejemplos estructurados, 2.630 pasos de optimizador) en una única NVIDIA RTX 4090. El repositorio incluye cinco checkpoints con distintos regímenes de calibración y un ranker independiente para poda de candidatos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) con cabeza de clasificación dual |
| Parámetros totales | 149.606.402 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (max_length de entrenamiento e inferencia) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea como backbone gte-reranker-modernbert-base de Alibaba-NLP, un encoder ModernBERT orientado a reranking con pooling de tipo `classifier_pooling="mean"`. Sobre este backbone se añade una cabeza de clasificación con dos salidas (`[gain, suff]`) para la variante por defecto y cuatro variantes duales del experimento `exp-v3`; el quinto checkpoint (`ft_indep_s42`) mantiene una única salida de relevancia para poda de candidatos.

El entrenamiento se realizó sobre 2.000 preguntas de HotpotQA y MuSiQue, generando 21.040 ejemplos estructurados y ejecutando 2.630 pasos de optimizador en una sola RTX 4090 con semilla 42. El empaquetado de entrada es de tipo "candidate-protected": se reserva al menos la mitad del presupuesto restante al pasaje candidato, evitando que prefijos largos trunquen la candidata. Las variantes incorporan configuraciones específicas (`errpref`, `perm`) que ajustan la calibración de error y la suma de probabilidades. No consta uso de RLHF ni DPO en la información disponible.

## Capacidades

- Clasificación dual: probabilidad de ganancia marginal (`gain`) y de suficiencia de evidencia (`suff`) para un pasaje candidato condicionado a una pregunta y a un conjunto de pasajes ya seleccionados.
- Decisión de parada adaptativa en RAG multi-salto mediante reglas de umbrales calibrados (`suff_stop`, `joint_conflict_stop`).
- Reranking independiente de pasajes para poda de candidatos en primera pasada (variante `ft_indep_s42`), con reducción reportada del 38,7 % de llamadas en MuSiQue.
- Manejo de hasta 5 saltos de recuperación (`K_max=5`) en el esquema de parada conjunto.
- Soporte de entradas largas hasta 1.024 tokens con formato `[1] ... [2] ...` para el prefijo.
- No dispone de capacidades de generación de texto, visión, audio ni tool calling: es un modelo puramente clasificador.

## Casos de uso

- Parada temprana en pipelines RAG multi-salto: integrar el selector como módulo de decisión tras cada recuperación; si `suff_prob ≥ τ` se detiene la cadena y se entrega la evidencia al generador, reduciendo llamadas innecesarias al retriever.
- Poda de candidatos en primera pasada: emplear `ft_indep_s42` para filtrar los Top-8 candidatos antes de ejecutar el selector dual, con ahorro reportado del 38,7 % de llamadas en MuSiQue.
- Sistemas de QA multi-hop sobre HotpotQA y MuSiQue: el modelo está ajustado a la distribución de ambos benchmarks, por lo que es directamente aplicable a pipelines de evaluación o producción sobre dominios similares.
- Detección de preguntas sin respuesta: la variante `cond_dual_errpref_s42` reporta un 70,3 % de rechazo de preguntas sin respuesta (unanswerable rejection), útil para sistemas que deben abstenerse.
- Reranking condicional en motores de búsqueda aumentada: usar `gain_prob` como señal de ordenación de pasajes candidatos en re-ranking iterativo dentro de un agente de recuperación.
- Control de calidad en pipelines de datos: clasificar si un conjunto de pasajes satisface una consulta de forma suficiente antes de encolar inferencia costosa en modelos generativos grandes.
- Análisis de calibración en investigación RAG: las variantes con `errpref` y `perm` ofrecen diferentes compromisos de ECE y flips, permitiendo estudiar sensibilidad de políticas de parada.

## Benchmarks y rendimiento

No se han publicado resultados numéricos completos de benchmarks en la información disponible. La model card menciona métricas agregadas parciales (F1 en HotpotQA/MuSiQue, tasa de rechazo de unanswerable del 70,3 %, reducción del 38,7 % de llamadas en MuSiQue con la variante `ft_indep_s42`) y hace referencia a una evaluación de 3 semillas de `exp-v3` que no se detalla en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 2,4 GB (4 bytes × 149M parámetros más overhead).
- VRAM estimada en fp16/bf16: aproximadamente 1,2 GB; en int8, alrededor de 0,6 GB (estimaciones orientativas no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM en fp16; una RTX 4090 es suficiente y fue la GPU usada para el entrenamiento completo.
- Cabe en GPU de consumo: sí, desde RTX 3060/4060 en adelante.
- Opciones de despliegue: `transformers`, `text-embeddings-inference` (tag `text-embeddings-inference` y `endpoints_compatible` en el Hub), compatible con endpoints gestionados.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dual-Head Multi-Hop RAG Selector | 149M | 1.024 | Selección dual (gain/suff) para RAG multi-hop | Apache 2.0 | Hugging Face |
| Alibaba-NLP/gte-reranker-modernbert-base | ~149M | no disponible | Reranking de pasajes | Apache 2.0 | Hugging Face |
| Rerankers clásicos tipo BGE-reranker | 100M-560M | 512-8.192 | Reranking punto a punto | MIT / Apache | Hugging Face |
| Modelos de evaluación de suficiencia (claim verification) | no disponible | no disponible | Verificación de evidencia | variable | Hugging Face |

No se dispone de cifras de rendimiento comparativas publicadas en la información disponible para esta ficha.

## Limitaciones y advertencias

- El modelo solo soporta inglés; cualquier uso en castellano requeriría reentrenamiento o fine-tuning.
- No genera texto: cualquier uso en pipelines requiere un modelo generativo adicional.
- Entrenado exclusivamente sobre HotpotQA y MuSiQue (2.000 preguntas); su generalización a otros dominios o idiomas no está validada en la información disponible.
- Umbrales de parada (`suff_stop`, `joint_conflict_stop`) calibrados en dev interno (n=600) con restricción de tasa de parada prematura ≤ 0,15; reutilizarlos fuera de esa distribución puede degradar la precisión de la decisión.
- Riesgo de falsos positivos de suficiencia: el modelo puede declarar suficiencia cuando el contexto acumulado es insuficiente, lo cual propaga errores al generador.
- Licencia Apache 2.0: permite uso comercial con atribución; no hay restricciones conocidas adicionales.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: community support limitado y validación externa escasa.
- Variantes con sufijo `errpref`/`perm` cambian el comportamiento de calibración; es necesario seleccionar la variante y el umbral adecuados al caso de uso en lugar de asumir el checkpoint raíz.

## Enlaces

- Hugging Face: https://huggingface.co/zhiwuyazhe-fjr/dual-head-multihop-rag
- Repositorio GitHub con código, tests y configuración: https://github.com/zhiwuyazhe-fjr/dual-head-multihop-rag
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-reranker-modernbert-base
