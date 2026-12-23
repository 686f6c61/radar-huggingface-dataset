# Yingbing/Llama-CacheBlend-V3-FastShortQ

## Resumen

CacheBlend V3 on FastShortQ V18 es un modelo auxiliar de 35,6 millones de parámetros desarrollado por el usuario Yingbing, empaquetado en un único fichero `model.safetensors` de 141 MB. No es un modelo generativo: es un cabezal de predicción que se ejecuta antes del prefill y antes de cargar cualquier KV cache, y que sirve para tres tareas dentro de un pipeline de RAG con reutilización de caché KV al estilo CacheBlend: estimar la importancia de bloques de 16 tokens, seleccionar qué bloques deben recalcularse al ensamblar cachés de pasajes calculados por separado, y predecir la probabilidad de reutilización futura de cada pasaje recuperado junto con su nivel de caché (GPU, CPU, disco o descarte).

El modelo integra el estudiante FastShortQ V18 (35,05 M de parámetros, congelado) y le añade dos cabezales nuevos: Head B (316 k parámetros), orientado a la selección de bloques a recalcular mediante ListNet sobre la desviación de KV medida en Llama-3.1-8B-Instruct, y Head A (232 k parámetros), un GraphSAGE de dos capas sobre el grafo de pasajes del corpus para predecir reutilización a horizontes de 8, 64 y 512 peticiones. La entrada son únicamente IDs de token (tokenizador de Llama-3.1-8B-Instruct, hasta 8192 tokens) y los pasajes recuperados; no requiere texto en tiempo de servicio.

Su relevancia radica en que sustituye la regla heurística de CacheBlend (recalcular el 15 % de tokens con mayor desviación en la capa 1) por una selección aprendida que, según los resultados publicados por el autor, iguala la calidad de la regla recalculando un 13,2 % de bloques, y reduce el coste frente a un prefill completo de 0,233 a 0,187 en simulación offline. Es un componente de investigación, no integrado todavía en vLLM ni en LMCache.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo auxiliar de predicción: estudiante FastShortQ V18 congelado + Head B (message passing sobre bloques y cross-attention) + Head A (GraphSAGE de 2 capas) + tabla de entidades |
| Parametros totales | 35,6 M (36.447.651 según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens de entrada (prompt con relleno a la derecha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el tokenizador es el de Llama-3.1-8B-Instruct) |
| Licencia | Llama 3.1 Community License (campo `license: other`, `license_name: llama3.1`) |
| Formato de pesos | safetensors (`model.safetensors` + `config.json`, sin pickle) |

## Arquitectura y entrenamiento

El modelo recibe exactamente las ocho entradas de FastShortQ V18 (`token_ids`, `token_mask`, `retrieved_node_ids`, `retrieval_scores`, `block_source_ids`, `position_recency`, `position_passage_ids` y `node_repr`) y devuelve las salidas de V18 sin cambios (bit-idénticas) más tres salidas nuevas: `recompute_scores` con forma [B, blocks], `reuse_logits` con forma [B, 5, 3] y `cache_tier` con forma [B, 5]. Cualquier entrada ausente o extra lanza `ValueError`.

Head B combina características de bloque de V18 con dos rondas de paso de mensajes sobre aristas de entidad (bloques de pasajes anteriores que mencionan la misma entidad, ponderadas por IDF) y atención cruzada hacia bloques de pasajes anteriores. Se entrenó con ListNet sobre la desviación de KV por bloque, definida como ‖KV_full − KV_chunk‖ / ‖KV_full‖, medida en Llama-3.1-8B-Instruct. Head A aplica un GraphSAGE de dos capas sobre el grafo de pasajes del corpus (entidades compartidas) junto con salidas agregadas de V18, y se entrenó para predecir reutilización en ventanas de 8, 64 o 512 peticiones. El modelo incluye además una tabla de entidades en forma de tensores con unas 38 000 entidades extraídas con LinearRAG NER sobre los pasajes de 2WikiMultihopQA, junto con sus patrones de tokens de Llama; las menciones se localizan directamente en `token_ids` mediante un emparejador vectorizado.

El coste de inferencia es de unos 37 ms por prompt en CPU con batch 1 y prompts de 5,7 k tokens, frente a los 16 ms de V18 por separado. No se especifica el número de tokens de entrenamiento ni la composición completa del dataset más allá de 2WikiMultihopQA (1000 preguntas, 3507 prompts multi-hop, partición 70/10/20 a nivel de pregunta, 715 prompts de test).

## Capacidades

- Predicción de importancia de bloques de 16 tokens y asignación de niveles (salidas de V18, idénticas bit a bit a las del modelo original).
- Selección de bloques a recalcular al ensamblar cachés KV de pasajes calculados por separado (CacheBlend), sustituyendo la comprobación heurística de "recalcular el 15 % superior de tokens por desviación de K en la capa 1".
- Predicción de probabilidad de reutilización de cada pasaje recuperado a horizontes de 8, 64 y 512 peticiones.
- Asignación de nivel de caché por pasaje: 3 GPU, 2 CPU, 1 disco, 0 descarte, según el horizonte más cercano en el que la reutilización es más probable que no.
- Codificación del grafo de pasajes mediante `encode_graph(node_features, edge_index, edge_weight)`, ejecutable una vez por versión del grafo.
- Emparejamiento vectorizado de menciones de entidades sobre IDs de token, sin necesidad de texto en tiempo de servicio.
- No es un modelo de generación de texto: no produce respuestas, código, razonamiento ni visión.

## Casos de uso

- Servicio RAG con caché KV entre peticiones: el modelo se ejecuta antes del prefill para decidir qué bloques de 16 tokens de los pasajes recuperados deben recalcularse al ensamblar cachés calculadas por separado, reduciendo el coste de prefill sin degradar la calidad de la respuesta.
- Enrutamiento de caché por niveles (GPU/CPU/disco/descarte): `cache_tier` indica el horizonte más cercano en el que un pasaje tiene más probabilidad de reutilizarse que de no hacerlo, lo que permite decidir si un pasaje se mantiene en GPU, se degrada a CPU o se descarta.
- Planificación de capacidad en clústeres de inferencia: con `reuse_logits` a horizontes de 8, 64 y 512 peticiones se puede estimar la tasa de reutilización esperada de un corpus y dimensionar la memoria de CPU necesaria (en el benchmark del autor, 91 GiB de KV de corpus caben en memoria de CPU).
- Investigación en reutilización de caché KV: el modelo sirve como referencia reproducible para comparar políticas de selección de bloques a recalcular frente a las reglas de LMCache y del artículo de CacheBlend.
- Evaluación de pipelines de recuperación multi-hop: las salidas de V18 permiten analizar la importancia de bloques y pasajes en preguntas que requieren encadenar varios saltos de recuperación, como en 2WikiMultihopQA.
- Prototipado de políticas de caché alternativas a LRU: aunque Head A no supera a LRU en tasa de aciertos en el benchmark publicado, sus predicciones calibradas por horizonte son un punto de partida para diseñar políticas híbridas en cargas con orden de llegada no aleatorio.

## Benchmarks y rendimiento

Datos de 2WikiMultihopQA: 1000 preguntas, 3507 prompts multi-hop, partición 70/10/20 a nivel de pregunta, 715 prompts de test. Las variantes aprendidas se promedian sobre 3 semillas.

Selección de bloques a recalcular (proporción de desviación de KV corregida al recalcular el top r de bloques):

| Selector | r = 10 % | r = 15 % | r = 20 % |
|---|---|---|---|
| Regla LMCache CacheBlend (diff de K en capa 1) | 0,189 | 0,257 | 0,317 |
| Regla del artículo CacheBlend (diff de KV en capa 1) | 0,192 | 0,261 | 0,319 |
| Este modelo (Head B) | 0,211 | 0,282 | 0,343 |
| Oráculo | 0,220 | 0,294 | 0,358 |

- Este modelo frente a la regla de LMCache al 15 %: +2,45 pp (IC 95 % de +2,36 a +2,54).
- Para igualar la calidad de la regla de LMCache recalcula el 13,2 % de bloques en lugar del 15 %.
- Sobre el objetivo de impacto en la respuesta (desviación × atención de la pregunta) al 15 %: 0,544 frente a 0,468.

Extremo a extremo (repetición de caché por niveles a nivel de pasaje sobre el periodo de test, con la calidad fijada al nivel de la regla de LMCache; el KV del corpus ocupa 91 GiB y cabe en memoria de CPU):

| Configuración | Reutilización realizada | Coste frente a prefill completo |
|---|---|---|
| Prefix caching (por defecto en vLLM), techo de reutilización | 0,41 | – |
| LRU + regla LMCache CacheBlend | 0,876 | 0,233 |
| LRU + este modelo | 0,891 | 0,187 |

Predicción de reutilización y nivel (Head A):

- AUC de 0,70 en h = 8, 0,66 en h = 64 y 0,61 en h = 512; precisión de nivel de 0,51.
- Como política de caché no supera a LRU: dentro de ±0,5 pp de la tasa de aciertos de LRU con capacidades del 5 % al 40 %.
- En este benchmark las preguntas llegan en orden aleatorio; la reutilización predecible (pasajes de un salto reutilizados en el prompt final) ya queda capturada por la recencia de LRU.

La predicción de niveles de V18 se mantiene sin cambios: precisión 0,83, F1 macro 0,78.

## Requisitos de hardware

- VRAM para inferencia: el fichero de pesos ocupa 141 MB (35,6 M de parámetros), por lo que el modelo cabe holgadamente en cualquier GPU consumer; el cuello de botella es la memoria del corpus KV que gestiona el pipeline, no el modelo.
- GPU recomendadas: no se especifican en la información disponible; el autor reporta tiempos de ejecución en CPU (37 ms por prompt con batch 1 y 5,7 k tokens), lo que sugiere que la inferencia del modelo no requiere GPU.
- Cabe en GPU consumer: sí, con cualquier GPU con más de ~0,5 GB de VRAM libre; también se ejecuta en CPU.
- Opciones de despliegue: carga directa con `CacheBlendV3Model.from_pretrained(".")` desde `model.safetensors` + `config.json` (sin pickle). No hay integración publicada con vLLM, LMCache, llama.cpp, Ollama ni TGI.
- Latencia estimada: ~37 ms por prompt en CPU a batch 1 con prompts de 5,7 k tokens (16 ms para V18 solo). No se publica throughput.

## Comparativa con modelos similares

No se dispone de modelos comparables publicados con la misma función (selección aprendida de bloques a recalcular y predicción de reutilización de caché KV). La comparación disponible en la información es frente a reglas heurísticas, no frente a otros modelos:

| Alternativa | Tipo | Resultado al 15 % de recálculo | Coste frente a prefill completo |
|---|---|---|---|
| Regla LMCache CacheBlend | Heurística (diff de K en capa 1) | 0,257 | 0,233 (con LRU) |
| Regla del artículo CacheBlend | Heurística (diff de KV en capa 1) | 0,261 | No disponible |
| Este modelo (Head B) | Modelo aprendido | 0,282 | 0,187 (con LRU) |
| Oráculo | Límite superior teórico | 0,294 | No disponible |

## Limitaciones y advertencias

- Todos los resultados provienen de simulación offline; el modelo no está integrado en vLLM ni en LMCache.
- Las etiquetas de desviación de KV asumen que cada pasaje se cacheó en la misma posición absoluta en la que se usa; no se modelan los efectos de rotación RoPE.
- El grafo de pasajes de Head A y la tabla de entidades están construidos para el corpus de 2WikiMultihopQA (658 pasajes); usar otro corpus exige reconstruirlos y reentrenar Head A.
- Evaluado en un único dataset (2WikiMultihopQA) y un único LLM (Llama-3.1-8B-Instruct).
- Head A no supera a LRU como política de caché en el benchmark publicado (dentro de ±0,5 pp en tasas de aciertos del 5 % al 40 % de capacidad); la precisión de nivel es de 0,51.
- Riesgo de alucinación: no aplica directamente al ser un modelo auxiliar que no genera texto, pero sus predicciones erróneas pueden degradar la calidad del pipeline RAG si se recalcula demasiado poco.
- Licencia: Llama 3.1 Community License, con las restricciones de uso comercial y atribución de dicha licencia; los pasajes y entidades provienen de 2WikiMultihopQA, cuyo texto es de Wikipedia bajo CC BY-SA 4.0.
- El modelo no incluye cuantizaciones publicadas ni idiomas declarados en los metadatos del Hub.

## Enlaces

- Hugging Face: https://huggingface.co/Yingbing/Llama-CacheBlend-V3-FastShortQ
- Licencia Llama 3.1 Community License: https://www.llama.com/llama3_1/license/
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios ni demos adicionales.
