# Yingbing/FastShortQ-8K-Reuse-NoHistory

## Resumen

FastShortQ-8K-Reuse-NoHistory (renombrado posteriormente a FastShortQ-8K-Reuse-v2) es un modelo experimental desarrollado por Yingbing que extiende el modelo base FastShortQ-8K-noise con una cabeza de prediccion de reutilizacion de cache KV entre peticiones. Su funcion es doble: por un lado devuelve todas las salidas del modelo base sin modificar (asignacion de tier y prioridad de bloques KV de 16 tokens para la peticion actual) y, por otro, anade una prediccion sobre que tier de cache conviene conservar cada bloque para las siguientes peticiones (GPU, CPU, disco o descarte).

La innovacion principal es que la cabeza de reutilizacion es una unica capa de red neuronal de grafos relacional condicionada por la pregunta, con solo 10.086 parametros, que opera sobre las aristas del arbol de prefijos. Esta version "sin historial" no mantiene contadores de uso, marcas de ultimo acceso ni tasas de acceso: solo ve la peticion actual y lo que contiene la cache, lo que elimina la dependencia del orden de llegada de peticiones y simplifica la evaluacion.

El modelo esta pensado para servir como componente en pipelines de Graph RAG con motores de inferencia como vLLM y LMCache, donde la reutilizacion eficiente de bloques KV entre peticiones puede reducir costes de prefill. Se trata de una publicacion de investigacion validada mediante replay de trazas de cache, no integrada aun en ningun motor de serving.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base con codificador tipo transformer (no detallado) mas cabeza GNN relacional de una capa sobre arbol de prefijos |
| Parametros totales | No disponible (la cabeza de reutilizacion anade 10.086 parametros al modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8K (segun el nombre del modelo; no detallado en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Pesos PyTorch (libreria pytorch; no se menciona safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo reutiliza el codificador del modelo base Yingbing/FastShortQ-8K-noise, congelado y sin cambios. El codificador produce, para cada bloque de 16 tokens del prompt, un vector de 256 dimensiones. Sobre esos vectores actua la cabeza de reutilizacion, una capa GNN relacional de 10.086 parametros condicionada por la pregunta, que incorpora como entradas el vector del bloque, el vector de la pregunta, la longitud del prefijo, si el bloque esta en la peticion actual, la similitud bloque-pregunta y las aristas del arbol de prefijos (padre-hijo).

Esta variante "sin historial" fija a cero las variables de uso (contador de usos, tiempo desde el ultimo uso, tasa de acceso decaida y tiempo de inactividad), de modo que la salida no depende del orden ni del momento de llegada de peticiones anteriores. Mantiene ademas un almacen de bloques (`model.store`) con metadatos por bloque cacheado (vector, hash del padre y profundidad), que no es historial de uso sino metadatos de cache. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Prediccion de tier de cache KV (drop, disco, CPU, GPU) para la peticion actual, heredada del modelo base sin modificaciones.
- Prediccion de tier de cache para peticiones futuras (`reuse_tier_logits`): GPU si se reutilizara en 4 peticiones, CPU en 64, disco en 256, descarte en caso contrario.
- Prioridad de conservacion 0-100 (`reuse_priority`), calculada como 100 por la media de P(reutilizacion) en horizontes de 1, 4, 16, 64 y 256 peticiones.
- Probabilidad acumulada de reutilizacion (`reuse_cumulative_probability`) con 5 horizontes temporales.
- Re-puntuacion de bloques ya en cache (`rescore`), seleccionables por el sistema de cache.
- Integracion con pipelines de Graph RAG: consume `retrieved_node_ids`, `retrieval_scores`, `node_repr`, `position_recency`, entre otros.
- Compatibilidad hacia atras mediante `p.as_base_prediction()` para consumidores existentes del modelo base.
- No se mencionan capacidades de generacion de texto libre, tool calling, vision ni audio: el modelo es un componente de prediccion de cache, no un generador.

## Casos de uso

- Gestion de cache KV en motores de serving con vLLM y LMCache: el modelo se invoca una vez por peticion antes del prefill y devuelve la politica de colocacion de bloques de 16 tokens, con la que el motor decide que mantener en GPU, CPU o disco para maximizar hits en peticiones posteriores.
- Pipelines de Graph RAG con prefijos compartidos: al recibir grafos de recuperacion con nodos y puntuaciones de recuperacion, el modelo identifica que bloques del prefijo tienen mayor probabilidad de reutilizacion futura, optimizando la retencion de contexto recuperado entre consultas.
- Reduccion de costes de prefill en cargas multiusuario: los bloques predichos con alta probabilidad de reutilizacion en 1-4 peticiones se colocan en GPU, evitando recalculos costosos cuando varias peticiones comparten fragmentos de prompt.
- Investigacion sobre politicas de cache sin dependencia del orden: al no usar historial de uso, la salida es determinista respecto del contenido de la cache, lo que simplifica experimentos de ablacion y comparaciones entre politicas sin controlar el orden de llegada.
- Evaluacion offline mediante replay de trazas: el modelo puede integrarse en scripts de replay para comparar politicas de eviction (LRU frente a la regla recomendada) con trazas reales de peticiones, como se describe en la evaluacion del autor.
- Escenarios con memoria limitada: en despliegues con GPU de capacidad reducida, la prediccion de tier permite derivar bloques a CPU o disco de forma selectiva, conservando los de mayor prioridad en el tier rapido.
- Sistemas de preguntas frecuentes o atencion al cliente con prompts repetitivos: la re-puntuacion periodica (`rescore`) de una porcion rotativa de la cache permite actualizar las prioridades a medida que cambia el conjunto de consultas dominantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card reporta resultados de evaluacion especificos de reutilizacion de cache:

| Metrica | Resultado |
|---|---|
| Ganancia media en hits totales frente a LRU (con la regla de cache recomendada) | +3.5 puntos |
| Ganancia media en hits GPU + CPU frente a LRU | +3.7 puntos |
| Victorias en replays | Mejor que LRU en los 18 replays |
| Coste anadido de la cabeza de reutilizacion | ~2.4 ms de CPU por peticion |
| Penalizacion frente a la version con historial | 0.6-3.3 puntos de hit rate |
| Prompts completamente cacheados | Inferior a LRU (segun la model card) |

## Requisitos de hardware

- No se detalla el tamano del modelo base ni la VRAM necesaria para inferencia; el tamano del repositorio es 0.0 GB (no se incluyen pesos completos en el repositorio citado).
- La cabeza anadida tiene 10.086 parametros y anade ~2.4 ms de CPU por peticion en el calculo descrito (bloques actuales mas 256 bloques retenidos re-puntuados).
- No se indican GPU recomendadas ni si cabe en GPU de consumo.
- No se listan opciones de despliegue concretas; la model card menciona vLLM y LMCache como motores con los que el modelo esta disenado para integrarse, aunque el autor aclara que no esta integrado en ningun motor de serving.
- No se publican datos de latencia o throughput del modelo base.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de prediccion de reutilizacion de cache KV entre peticiones. Como referencia interna del mismo autor se menciona Yingbing/FastShortQ-8K-Reuse (version con historial), de la que esta variante obtiene 0.6-3.3 puntos menos de hit rate, y el modelo base Yingbing/FastShortQ-8K-noise.

| Modelo | Historial de uso | Hit rate relativo | Parametros de la cabeza | Estado |
|---|---|---|---|---|
| FastShortQ-8K-Reuse-NoHistory (v2) | No | Referencia | 10.086 | Investigacion |
| FastShortQ-8K-Reuse | Si | +0.6 a +3.3 puntos | No disponible | Investigacion |
| FastShortQ-8K-noise | No aplica (modelo base) | No aplica | No disponible | Base |

## Limitaciones y advertencias

- Es una publicacion de investigacion: el modelo ha sido validado en un replay de cache guiado por trazas, pero no esta integrado en ningun motor de serving.
- La regla de cache recomendada (`RunningQuestionCache` en `cache_rule.py`) requiere un identificador de pregunta por peticion y un indicador en la ultima peticion de cada pregunta; sin estos datos debe usarse la regla alternativa "recencia sin preguntas en curso", con resultados inferiores.
- Sin historial de uso rinde peor que la version con historial: entre 0.6 y 3.3 puntos menos de hit rate.
- Con la regla recomendada obtiene menos prompts completamente cacheados que LRU, lo que puede penalizar cargas con prefijos largos compartidos.
- La licencia no esta especificada en la informacion disponible, por lo que no puede confirmarse el uso comercial.
- No se dispone de informacion sobre sesgos, idiomas ni riesgos de alucinacion, aunque al ser un componente de prediccion de cache y no un generador, la alucinacion de texto no aplica; si aplica el riesgo de predicciones de tier erroneas que degraden la tasa de aciertos de la cache.
- El modelo base no esta descrito en detalle en esta ficha (arquitectura, parametros, datos de entrenamiento); su idoneidad depende de las condiciones de uso de Yingbing/FastShortQ-8K-noise.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Yingbing/FastShortQ-8K-Reuse-NoHistory
- Modelo base: https://huggingface.co/Yingbing/FastShortQ-8K-noise
- Version con historial: https://huggingface.co/Yingbing/FastShortQ-8K-Reuse
