# Yingbing/Llama-FastShortQ-CacheBlend

## Resumen

Llama-FastShortQ-CacheBlend es un modelo auxiliar de 35,4 millones de parametros (35.741.277 segun los metadatos del Hub) desarrollado por el usuario Yingbing, pensado para servir como selector de recomputacion en pipelines de RAG que reutilizan la cache KV de Llama-3.1-8B-Instruct. Su proposito es decidir, a partir de los identificadores de tokens, los pasajes recuperados y una codificacion de grafo de conocimiento, que bloques de 16 tokens deben recomputarse al coser la cache KV de pasajes almacenados por separado (tecnica CacheBlend). Sustituye la regla nativa de CacheBlend, que recomputa la capa 1 de todos los tokens y conserva el 15% superior segun la desviacion de K, por una prediccion aprendida con la misma entrada que el modelo base FastShortQ-8K, del que hereda los pesos congelados.

La relevancia del modelo radica en que mejora la seleccion y reduce el coste: con un 15% de recomputacion corrige el 28,2% de la desviacion de la cache KV frente al 25,7% de la regla original, mantiene la calidad con un 12,2% de bloques recomputados en lugar de un 15% y ejecuta la seleccion en unos 12 ms en CPU frente a los alrededores de 30 ms en GPU de CacheBlend. Es una pieza muy especializada, no un LLM generativo: no produce texto, solo puntuaciones de recomputacion y las salidas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal ligera sobre representaciones por bloque de 16 tokens, con codificador de grafo; pesos derivados de FastShortQ-8K (destilado de la atencion de Llama-3.1-8B-Instruct) |
| Parametros totales | 35.741.277 (35,4 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 8.192 tokens por prompt (512 bloques de 16 tokens); top-5 pasajes recuperados |
| Tipos de cuantizacion | No disponible (se distribuye en float32; el modelo es de 0,1 GB) |
| Idiomas soportados | No disponible explicitamente; depende del tokenizador Llama-3.1-8B-Instruct y del idioma del corpus retribuido |
| Licencia | Llama 3.1 (tag del Hub: license:other, license_name: llama3.1) |
| Formato de pesos | safetensors + config.json, cargable sin pickle como modulo PyTorch plano |

## Arquitectura y entrenamiento

El modelo no es un transformer generativo clasico. Su base es FastShortQ-8K, un modelo de 35,05 M de parametros destilado de un teacher que lee las atenciones de Llama-3.1-8B-Instruct, que puntua cada bloque de 16 tokens de un prompt RAG (hasta 8.192 tokens) en funcion de su importancia para la pregunta y sugiere un nivel de almacenamiento (GPU, CPU, disco o descarte). Este modelo añade la cabeza Head B, que reutiliza las representaciones por bloque del base (vectores de 256 dimensiones) como caracteristicas para emitir `recompute_scores`, una puntuacion por bloque que indica que bloque recomputar primero al coser caches.

Las entradas son las mismas del base: `token_ids` y `token_mask` con forma [B, 8192], `retrieved_node_ids` y `retrieval_scores` [B, 5], `block_source_ids`, `position_recency` y `position_passage_ids` [B, 512], y una representacion de grafo `node_repr` [V, 256] obtenida con `encode_graph` a partir de un grafo LinearRAG (para 2WikiMultihopQA, 40.429 nodos de pasajes y entidades). No se incluye el grafo. El modelo base esta congelado y sus salidas pasan sin cambios (de ahi que el paquete sin la cabeza de reutilizacion de pasajes haya dado los mismos pesos y puntuaciones que Llama-CacheBlend-V3-FastShortQ). No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Seleccion de bloques de 16 tokens a recomputar para CacheBlend, antes del prefill y de cargar cualquier KV, con un máximo de 512 bloques a 8.192 tokens.
- Salida adicional `recompute_scores` [B, blocks] con `-inf` en el padding y salidas heredadas del base: `tier_logits` [B, blocks, 4] sobre drop/disk/CPU/GPU, `rank_scores` y `priority` (0–100), `representations` y `contextual_representations` [B, blocks, 256], `valid`, `token_ids` y `token_mask`.
- Codificacion de grafo de conocimiento con `encode_graph` (node_features [V, 768], edge_index [2, E], edge_weight [E]) una vez por version del grafo.
- Emparejador de entidades mas rapido que en Llama-CacheBlend-V3-FastShortQ y llamada que reutiliza una prediccion del modelo base que ya tengas.
- Validacion estricta de entradas: cualquier campo ausente o sobrante lanza `ValueError`.
- No realiza generacion de texto, razonamiento, codigo ni vision; no dispone de tool calling ni modo de pensamiento (etiquetas think).

## Casos de uso

- Servicio RAG con cache KV compartida: en un backend que almacena las caches de pasajes recuperados por separado y las cose con CacheBlend, el modelo decide que bloques recomputar antes de cargar nada, reduciendo el trafico GPU y las copias de metadata.
- Reduccion de latencia de prefill en produccion: al elegir el 12,2% de bloques (frente al 15% de la regla) mantiene la calidad y minimiza el trabajo de atencion adicional; los ~12 ms de seleccion en CPU frente a los ~30 ms en GPU de la regla layer-1 mejoran el presupuesto ampliamente, especialmente con muchas consultas concurrentes.
- Planificador de niveles de memoria KV: `tier_logits` permite decidir por peticion que bloques dejar en GPU, CPU o disco, util con el 15% de recomputacion sobre corpus de preguntas multi-salto como 2WikiMultihopQA (40.429 nodos de grafo).
- Ruteo en sistemas con marcos de conocimiento: si la consulta involucra entidades del grafo LinearRAG, `node_repr` y `retrieved_node_ids` permiten al modelo ponderar los bloques de los pasajes relacionados con las entidades de la pregunta.
- Seleccion de bloques para mantener consistencia entre pasajes: en preguntas multi-salto, los bloques situados a caballos entre dos pasajes son los que rompen la atencion cruzada; la puntuacion Head B identifica esos bloques y evita recomputar los irrelevantes.
- Evaluacion y experimentacion de CacheBlend: como modelo de solo 0,1 GB y CPU, sirve para comparar politicas de recomputacion (regla layer-1 vs Head B) en pipelines de LMCache o CacheBlend sin agotar presupuesto GPU.

## Benchmarks y rendimiento

| Metrica | Llama-FastShortQ-CacheBlend | Regla CacheBlend (layer-1, top 15%) |
|---|---|---|
| Desviacion de KV corregida al 15% de recomputacion | 28,2% | 25,7% |
| Recomputacion necesaria para igualar calidad | 12,2% de bloques | 15% de bloques |
| Coste de seleccion | ~12 ms en CPU | ~30 ms en GPU |

No se han publicado resultados de benchmarks en la informacion disponible para metricas estandar como MMLU, HumanEval o GSM8K (el modelo no es generativo).

## Requisitos de hardware

- Inferencia en CPU: es la configuracion prevista. El checkpoint pesa 0,1 GB y el ejemplo oficial corre en CPU. Memoria necesaria del orden de unas pocas centenas de MB para el modelo, mas `node_repr` ([40.429, 256] en float32, ~41 MB para 2WikiMultihopQA) y tensores de entrada [B, 8192].
- GPU: no es necesaria para este modelo en si; en el nodo donde se midieron los 12 ms el modelo corre en CPU mientras CacheBlend usa GPU (~30 ms) para su comprobacion de capa 1.
- Cabida en GPU de consumo: si, cualquier GPU consumer puede alojarlo; un formato cuantizado a int8 ocuparia decenas de MB, aunque la cuantizacion no viene incluida (weights en float32 y safetensors).
- Despliegue: modulo PyTorch plano cargado desde el snapshot (`CacheBlendHeadBModel.from_pretrained(path)`), sin `transformers`; no se detecta soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: seleccion en ~12 ms en CPU condicionada a tener ya la pasada del modelo base; no se indica throughput por segundo en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-FastShortQ-CacheBlend | 35,4 M | 8.192 tokens (512 bloques) | Seleccion de bloques a recomputar en CacheBlend + salidas base | Llama 3.1 | Repo Hugging Face de Yingbing |
| Llama-CacheBlend-V3-FastShortQ | 35 M | 8.192 tokens | Lo mismo mas cabeza de reutilizacion de pasajes (Retirada) | Llama 3.1 | mismo autor; pesos y puntuaciones iguales |
| FastShortQ-8K (modelo base, congelado aqui) | 35,05 M | 8.192 tokens | Puntua importancia de bloques + tier_logits | Llama 3.1 (por herencia de pesos; no confirmado) | mismo autor |
| Regla CacheBlend nativa | - | - | Recomputa capa 1 y conserva top 15% por desviacion de K | - | en CacheBlend |

## Limitaciones y advertencias

- Es un modelo auxiliar especializado: no genera texto ni responde preguntas; si se usa sin un pipeline CacheBlend + Llama-3.1-8B-Instruct no sirve para nada.
- Entradas rigurosas: cualquier campo ausente o sobrante lanza `ValueError`; la forma `block_source_ids` debe tener 512 posiciones con 0–4 para pasajes y 5 para la pregunta.
- Requiere artefactos externos: el grafo LinearRAG 2WikiMultihopQA no se incluye (40.429 nodos) y el tokenizador `meta-llama/Llama-3.1-8B-Instruct` es de acceso restringido y subject a la licencia de Meta.
- La licencia es Llama 3.1: puede imponer condiciones en despliegues comerciales y exige que el nombre empiece por "Llama"; revisar los terminos de Meta antes de uso en produccion.
- El modelo base esta congelado y sus salidas se pasan sin cambios; cualquier limitacion o sesgo de FastShortQ-8K se hereda, y no hay informacion sobre datos de entrenamiento ni sesgos conocidos.
- Las metricas (28,2% de correccion KV, 12,2% de recomputacion, 12 ms en CPU) se midieron en un nodo concreto; no se describe la distribucion de consultas ni el conjunto de test.
- No se dispone de informacion sobre idiomas, cuantizaciones, throughput ni soporte en motores de inferencia de alto rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Yingbing/Llama-FastShortQ-CacheBlend
- Modelo base (referencia): https://huggingface.co/Yingbing/Llama-CacheBlend-V3-FastShortQ
- Tokenizador requerido: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Repositorio de referencia de LMCache/CacheBlend: no disponible en la informacion proporcionada.
- Paper de CacheBlend: no disponible en la informacion proporcionada.
