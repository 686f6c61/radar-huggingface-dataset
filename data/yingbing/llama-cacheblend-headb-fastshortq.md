# Yingbing/Llama-CacheBlend-HeadB-FastShortQ

## Resumen

Llama-CacheBlend-HeadB-FastShortQ (renombrado posteriormente a Llama-FastShortQ-CacheBlend) es un modelo auxiliar de 35,4 millones de parámetros desarrollado por el usuario Yingbing, pensado para acelerar la inferencia de sistemas RAG que sirven Llama-3.1-8B-Instruct con caches KV reutilizadas. El problema que aborda es concreto: cuando se cosen caches KV de pasajes cacheados por separado (técnica CacheBlend), algunos tokens deben recalcularse para restaurar la atención cruzada entre pasajes; este modelo predice qué bloques de 16 tokens conviene recalcular antes del prefill y antes de cargar cualquier KV.

Se trata de una variante del modelo base FastShortQ-8K sin su cabeza de reutilización de pasajes (eliminada porque no superaba a una política LRU), con un matcher de entidades más rápido. La contribución medida es doble: a un 15 % de recálculo corrige el 28,2 % de la desviación KV frente al 25,7 % de la regla propia de CacheBlend, y empata su calidad recalculando el 13,2 % de los bloques en lugar del 15 %. Además, la selección es más barata: unos 12 ms en CPU frente a los aproximadamente 30 ms en GPU del chequeo de capa 1 de CacheBlend.

Es relevante ahora porque el coste dominante en serving RAG de contexto largo es el prefill y la gestión de memoria KV; sustituir una regla heurística por un predictor ligero que corre en CPU y solo consume IDs de token y features del grafo de conocimiento permite reducir latencia sin tocar el modelo grande.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal auxiliar sobre features de bloques de 16 tokens, con encoder de grafo de conocimiento (GNN) y predicción de scores por bloque; no es un transformer generativo |
| Parametros totales | 35.741.277 (según metadatos del Hub) |
| Parametros activos | No es MoE |
| Longitud de contexto | 8.192 tokens (512 bloques de 16 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (opera sobre IDs de token del tokenizador de Llama-3.1-8B-Instruct) |
| Licencia | Llama 3.1 (campo `license: other`, `license_name: llama3.1`) |
| Formato de pesos | safetensors (tamaño del repo: 0,1 GB) |

## Arquitectura y entrenamiento

El modelo es un módulo PyTorch plano, no un modelo de `transformers`. Recibe exactamente las mismas entradas que su modelo base FastShortQ-8K (IDs de token y máscara, IDs y scores de los 5 pasajes recuperados, metadatos de bloques como `block_source_ids`, `position_recency` y `position_passage_ids`, y representaciones de nodos del grafo calculadas con `encode_graph`). La cabeza Head B lee las salidas congeladas del base como features y añade una única salida nueva: `recompute_scores`, un score por bloque de 16 tokens, con `-inf` en el relleno.

El base FastShortQ-8K (35,05M parámetros) fue destilado de un profesor que lee la atención de Llama-3.1-8B-Instruct y puntúa cada bloque de 16 tokens según su importancia para la pregunta, además de sugerir un nivel de almacenamiento (GPU, CPU, disco o descarte). En inferencia solo requiere IDs de token, los pasajes recuperados y una codificación del grafo de conocimiento, nunca ejecuta el LLM. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Predicción de `recompute_scores` por bloque de 16 tokens para decidir qué recalcular al coser caches KV de pasajes cacheados por separado.
- Selección de bloques antes del prefill y antes de cargar KV, compatible con CacheBlend y LMCache.
- Codificación de grafos de conocimiento mediante GNN (`encode_graph` con embeddings de `all-mpnet-base-v2` de 768 dimensiones y aristas de LinearRAG).
- Conservación intacta de todas las salidas del modelo base: `tier_logits` (4 niveles: drop, disk, CPU, GPU), `rank_scores`, `priority`, `representations` y `contextual_representations`.
- Procesamiento en CPU con un coste medido de aproximadamente 12 ms dado el pase del modelo base.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso.

## Casos de uso

- Serving RAG con CacheBlend a gran escala: el modelo decide qué bloques de 16 tokens recalcular al coser pasajes cacheados en lugar de aplicar la regla de capa 1 sobre GPU; se integra en el pipeline antes del prefill, reduciendo la carga en GPU.
- Reducción de latencia p95 en asistentes de preguntas y respuestas sobre documentación: al recortar el porcentaje de bloques recalculados (13,2 % en lugar de 15 % manteniendo calidad), baja el tiempo de prefill por petición.
- Enrutado de almacenamiento KV: las salidas `tier_logits` y `priority` del base permiten colocar los bloques de contexto en GPU, CPU, disco o descartar según la petición actual.
- Sistemas de preguntas multi-hop sobre grafos de conocimiento (por ejemplo 2WikiMultihopQA con LinearRAG): el encoder de grafo aporta contexto estructural para puntuar pasajes recuperados.
- Planificación de memoria en nodos con GPU limitada: el coste de selección corre en CPU (12 ms), liberando la GPU para el modelo de 8B que sirve la inferencia.
- Integración en LMCache para caches compartidas entre réplicas: cada réplica puede decidir localmente qué bloques recomputar antes de materializar la cache, usando los mismos IDs de pasaje y scores del retriever.
- Evaluación comparativa de políticas de recálculo: servir como línea base aprendida frente a heurísticas fijas al medir calidad de atención tras el stitching de KV.

## Benchmarks y rendimiento

Los únicos datos cuantitativos disponibles en la model card son internos de selección:

| Metrica | CacheBlend (regla, capa 1 + top 15%) | CacheBlend-HeadB-FastShortQ |
|---|---|---|
| Desviación KV corregida a 15% de recálculo | 25,7% | 28,2% |
| Bloques recalculados para igualar calidad | 15% | 13,2% |
| Coste de selección | ~30 ms (GPU) | ~12 ms (CPU, dado el pase del base) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; no aplican al tratarse de un modelo auxiliar no generativo.

## Requisitos de hardware

- VRAM para inferencia del modelo auxiliar: 35,4M de parámetros en fp32 ocupan aproximadamente 143 MB; en fp16 unos 71 MB.
- Ejecución principal en CPU; la model card indica explícitamente que es un módulo PyTorch que corre en CPU.
- Requiere una GPU y una instancia de Llama-3.1-8B-Instruct infraestructura adyacente para el sistema completo, pero este módulo no consume VRAM de la GPU.
- Opciones de despliegue: carga directa con `snapshot_download` de Hugging Face y `CacheBlendHeadBModel.from_pretrained(path)`; no es compatible con vLLM, llama.cpp, Ollama ni TGI al no ser un modelo de `transformers`.
- También requiere el tokenizador de `meta-llama/Llama-3.1-8B-Instruct` (gated) y los artefactos de LinearRAG para el grafo de conocimiento (no incluidos en el repositorio).
- Latencia de selección medida: ~12 ms en CPU con el pase del modelo base ya realizado.
- Throughput estimado: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-CacheBlend-HeadB-FastShortQ | 35,4M | 8.192 tokens (512 bloques) | Selección de bloques a recalcular en CacheBlend | Llama 3.1 | Hugging Face (repo de 0,1 GB) |
| FastShortQ-8K (modelo base) | 35,05M | 8.192 tokens | Puntuación de importancia y tier de bloques KV | No disponible en la informacion | Base de este modelo |
| Llama-CacheBlend-V3-FastShortQ | No disponible | No disponible | Igual que este modelo, con cabeza de reutilización de pasajes | No disponible en la informacion | Hugging Face |
| Regla original de CacheBlend (capa 1 + top 15%) | 0 (heuristica) | No aplica | Selección de bloques a recalcular | Segun implementacion de CacheBlend | Codigo open source |

Comparativa frente a modelos de la misma categoría: no disponible más allá de los modelos de la misma familia del autor. Las cifras de rendimiento comparan únicamente con la regla original de CacheBlend (ver tabla de benchmarks).

## Limitaciones y advertencias

- No es un modelo generativo: solo puntúa bloques; no puede usarse como LLM.
- Depende del tokenizador de Llama-3.1-8B-Instruct (repositorio con control de acceso) y de los artefactos de LinearRAG para el grafo de conocimiento; el grafo no está incluido en el repositorio y sin él no se puede construir `node_repr`.
- Requiere entradas exactas: la documentación advierte de que cualquier entrada faltante o extra lanza `ValueError`.
- La numeración de pasajes está fijada en 5 pasajes recuperados por prompt; cambiar esa configuración requiere otro modelo.
- La cabeza de reutilización de pasajes de la versión V3 fue eliminada porque no superaba a LRU; no cabe esperar mejoras en esa dimensión.
- Licencia: se rige por la Llama 3.1, con obligaciones de atribución ("Built with Llama") y condiciones de uso comercial de Meta; conviene revisar los términos de la licencia de Llama 3.1 antes de producción.
- Los datos de mejora (28,2 % frente a 25,7 %) son mediciones del autor en 2WikiMultihopQA y un nodo concreto; no se especifican ni la varianza ni los tamaños de muestra.
- Riesgo de alucinación no aplicable en sentido estricto, pero un mal ranking de bloques degrada la calidad de atención tras el stitching y puede reducir la exactitud de las respuestas del LLM que consume la cache.
- Idiomas soportados no especificados; el modelo opera sobre IDs de token, por lo que la cobertura depende del tokenizador de Llama 3.1.
- Descargas muy bajas (25) y un solo like en el Hub: comunidad mínima, sin garante de mantenimiento a largo plazo.
- No se detallan cuantizaciones disponibles; los pesos safetensors de 0,1 GB están pensados para CPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yingbing/Llama-CacheBlend-HeadB-FastShortQ
- Versión anterior con cabeza de reutilización: https://huggingface.co/Yingbing/Llama-CacheBlend-V3-FastShortQ
- Tokenizador requerido: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- LinearRAG (artefactos del grafo, no incluidos): no disponible en la informacion
- Paper de CacheBlend: no disponible en la informacion
- Repositorio de LMCache: no disponible en la informacion
