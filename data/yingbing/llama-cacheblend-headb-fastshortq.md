# Yingbing/Llama-CacheBlend-HeadB-FastShortQ

## Resumen

Llama-CacheBlend-HeadB-FastShortQ es un modelo auxiliar de 35,7 millones de parametros desarrollado por Yingbing, disenado para servir como selector aprendido de bloques a recomputar en pipelines de RAG que utilizan CacheBlend con Llama-3.1-8B-Instruct. Cuando las caches KV de pasajes almacenados por separado se cosen para formar un prompt de RAG, es necesario recomputar ciertos tokens para restaurar la atencion cruzada entre pasajes; este modelo decide que bloques de 16 tokens deben recomputarse antes del prefill y antes de cargar cualquier KV.

El modelo es una evolucion de Yingbing/Llama-CacheBlend-V3-FastShortQ sin su cabeza de reutilizacion de pasajes (que no superaba a LRU), con un emparejador de entidades mas rapido y una interfaz que reutiliza la prediccion del modelo base. Se apoya en FastShortQ-8K, un modelo de 35,05M parametros destilado de un teacher que lee la atencion de Llama-3.1-8B-Instruct y que puntua cada bloque de 16 tokens de un prompt de RAG de hasta 8.192 tokens.

Su relevancia radica en que sustituye la regla de seleccion propia de CacheBlend (recomputar la capa 1 de todos los tokens y conservar el 15% superior por desviacion de K) por una seleccion aprendida mas barata: aproximadamente 12 ms en CPU frente a unos 30 ms de GPU, y con mejor calidad a igual presupuesto de recomputacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modulo PyTorch sobre FastShortQ-8K (modelo destilado con atencion a Llama-3.1-8B-Instruct y codificador GNN de grafo de conocimiento) |
| Parametros totales | 35.741.277 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (512 bloques de 16 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (heredados del tokenizador de Llama-3.1-8B-Instruct) |
| Licencia | llama3.1 (license: other, license_name: llama3.1) |
| Formato de pesos | safetensors + config.json (sin pickle) |

## Arquitectura y entrenamiento

El modelo es un modulo PyTorch plano (no un modelo de `transformers`) que envuelve a FastShortQ-8K congelado y anade una cabeza de seleccion de recomputacion. FastShortQ-8K fue destilado de un teacher que lee la atencion de Llama-3.1-8B-Instruct; en inferencia solo necesita token IDs, los pasajes recuperados y una codificacion de grafo de conocimiento, sin ejecutar nunca el LLM. Head B lee las salidas del modelo base como caracteristicas y produce `recompute_scores`, una puntuacion por bloque de 16 tokens.

Las entradas son identicas a las del modelo base: `token_ids` y `token_mask` de forma [B, 8192], `retrieved_node_ids` y `retrieval_scores` de forma [B, 5], `block_source_ids`, `position_recency` y `position_passage_ids` de forma [B, 512], y `node_repr` de forma [V, 256] obtenida con `model.encode_graph(...)` una vez por version del grafo. Cualquier entrada faltante o extra lanza `ValueError`. La salida anade `recompute_scores` de forma [B, blocks] (con `-inf` en el padding) a todas las salidas del modelo base (`tier_logits`, `rank_scores`, `priority`, `representations`, `contextual_representations`, `valid`, `token_ids`, `token_mask`), que se devuelven sin cambios.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se empleo RLHF o DPO.

## Capacidades

- Seleccion aprendida de bloques de 16 tokens a recomputar en caches KV cosidas de CacheBlend, con una puntuacion por bloque.
- Mejora sobre la regla de CacheBlend: al 15% de recomputacion corrige el 28,2% de la desviacion de KV frente al 25,7% de la regla; iguala la calidad de la regla recomputando el 13,2% de los bloques en lugar del 15%.
- Coste de seleccion reducido: unos 12 ms en CPU (dada la pasada del modelo base) frente a unos 30 ms de GPU para la comprobacion de capa 1 de CacheBlend, medidos en el mismo nodo.
- Hereda del modelo base la puntuacion de importancia por bloque, la prioridad de colocacion 0-100, los logits de nivel de almacenamiento (drop, disk, CPU, GPU) y las representaciones por bloque.
- Codificacion de grafo de conocimiento mediante `encode_graph` con caracteristicas de nodo de 768 dimensiones (all-mpnet-base-v2) y aristas de LinearRAG.
- Emparejador de entidades mas rapido que la version V3.
- Reutilizacion de una prediccion del modelo base ya calculada para evitar una segunda pasada.
- No incluye generacion de texto, tool calling, agentes ni capacidades multimodales: es un componente de infraestructura de serving.

## Casos de uso

- Serving de RAG multi-pasaje con CacheBlend: el modelo decide que bloques recomputar antes del prefill, reduciendo el coste de restauracion de atencion cruzada entre pasajes cosidos.
- Optimizacion de latencia en nodos con GPU limitada: al trasladar la seleccion a CPU (unos 12 ms) se libera tiempo de GPU frente a la comprobacion de capa 1 de CacheBlend (unos 30 ms).
- Gestion de niveles de cache KV: los `tier_logits` del modelo base permiten decidir por solicitud si el KV de cada bloque va a GPU, CPU, disco o se descarta.
- Planificacion de memoria en clusters de inferencia: la prioridad 0-100 por bloque sirve para ordenar la colocacion de KV entre solicitudes concurrentes.
- Pipelines de evaluacion de recuperadores: las puntuaciones de importancia por bloque permiten analizar que pasajes recuperados contribuyen realmente a la respuesta.
- Integracion en un servidor LMCache/CacheBlend existente: al devolver todas las salidas del modelo base sin cambios, se puede sustituir solo el paso de seleccion sin alterar el resto del pipeline.
- Reutilizacion de computo en produccion: si ya se ejecuto el modelo base para obtener la prioridad, la llamada a Head B reaprovecha esa prediccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento proporcionados son de seleccion y coste: al 15% de recomputacion, Head B corrige el 28,2% de la desviacion de KV frente al 25,7% de la regla de CacheBlend, y alcanza la calidad de la regla recomputando el 13,2% de los bloques en lugar del 15%. En coste, unos 12 ms en CPU frente a unos 30 ms de GPU para la comprobacion de capa 1 de CacheBlend, medidos en el mismo nodo.

## Requisitos de hardware

- Inferencia en CPU: el modelo esta disenado para ejecutarse en CPU (aproximadamente 12 ms de seleccion dada la pasada del modelo base).
- VRAM: no disponible de forma explicita; con 35,7M de parametros en fp32 el peso ocupa aproximadamente 143 MB, por lo que cabe en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el modulo es compatible con PyTorch en CPU y GPU.
- Cabe en GPU consumer: si, por el tamano del modelo, aunque el consumo dominante del sistema lo marca Llama-3.1-8B-Instruct.
- Opciones de despliegue: modulo PyTorch cargado con `snapshot_download` y `CacheBlendHeadBModel.from_pretrained`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 12 ms por solicitud en CPU para la seleccion (con la pasada del modelo base ya hecha); throughput no disponible.
- Requiere como dependencias externas el tokenizador de meta-llama/Llama-3.1-8B-Instruct (gated), el modulo `passage_boundaries` y los artefactos de LinearRAG para 2WikiMultihopQA, que no se incluyen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-CacheBlend-HeadB-FastShortQ | 35,7M | 8.192 tokens | Seleccion de bloques a recomputar en CacheBlend | llama3.1 | Hugging Face (Yingbing) |
| Llama-CacheBlend-V3-FastShortQ | No disponible | 8.192 tokens (heredado) | Igual mas cabeza de reutilizacion de pasajes (no superaba a LRU) | llama3.1 | Hugging Face (Yingbing) |
| FastShortQ-8K | 35,05M | 8.192 tokens | Puntuacion de importancia y nivel de almacenamiento por bloque | No disponible | Incluido como base congelada |
| Regla de seleccion de CacheBlend | No aplica | No aplica | Recomputar capa 1 y conservar el 15% superior por desviacion de K | No disponible | Integrada en CacheBlend |

## Limitaciones y advertencias

- Es un componente auxiliar, no un modelo de lenguaje: no genera texto ni responde preguntas por si mismo.
- No se incluye el grafo de conocimiento; es necesario disponer de los artefactos de LinearRAG para 2WikiMultihopQA (40.429 nodos en ese grafo).
- Requiere el tokenizador de meta-llama/Llama-3.1-8B-Instruct, que esta sujeto a licencia gated de Meta.
- La licencia llama3.1 impone restricciones de uso comercial y obligaciones de atribucion ("Built with Llama"); revisar los terminos antes de desplegar en produccion.
- El modelo esta disenado y validado para prompts de hasta 8.192 tokens con 5 pasajes recuperados; cualquier entrada faltante o extra lanza `ValueError`.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion porque el modelo no genera texto.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K); las unicas metricas disponibles son las de seleccion y coste descritas por el autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-30, por lo que no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Yingbing/Llama-CacheBlend-HeadB-FastShortQ
- Modelo base relacionado: https://huggingface.co/Yingbing/Llama-CacheBlend-V3-FastShortQ
- Tokenizador requerido: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
