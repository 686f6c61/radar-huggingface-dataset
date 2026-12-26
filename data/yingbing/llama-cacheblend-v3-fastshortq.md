# Yingbing/Llama-CacheBlend-V3-FastShortQ

## Resumen

CacheBlend V3 FastShortQ es un modelo auxiliar de pequeno tamano (36,4 millones de parametros) disenado para servir sistemas RAG basados en Llama-3.1-8B-Instruct. Lo desarrolla el usuario Yingbing y se publica en Hugging Face con licencia llama3.1. No es un modelo generativo: es un modulo PyTorch que, antes del prefill, decide tres cosas sobre el KV cache del LLM que se sirve, la importancia de cada bloque de 16 tokens del prompt, que bloques recomputar cuando se cosen caches de pasajes calculados por separado (CacheBlend) y si merece la pena guardar el KV de cada pasaje recuperado para peticiones futuras y en que nivel de memoria.

El modelo se construye sobre FastShortQ-8K V18, un predictor que se destilo a partir de las atenciones de Llama-3.1-8B-Instruct y que se mantiene congelado aqui. Sobre esa base se anaden dos cabezas nuevas: una que sustituye la heuristica clasica de CacheBlend (recomputar el 15 % superior de tokens por desviacion de K en la capa 1) por una puntuacion aprendida, y otra que estima la reutilizacion futura de cada pasaje recuperado.

Su relevancia es operativa: procesa el prompt y los cinco pasajes recuperados solo con token IDs y el grafo de conocimiento, sin ejecutar el LLM, en unos 37 ms por prompt en CPU a batch 1 con prompts de 5,7k tokens. Eso permite planificar el KV cache antes del prefill y reducir coste de GPU y latencia en despliegues RAG de Llama-3.1-8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embedding de tokens + encoder de grafo sobre el grafo de recuperacion, con cabezas por bloque; V18 congelado + Head A y Head B |
| Parametros totales | 36.447.651 (metadatos del Hub); 35,6 M en la model card; V18 aporta 35,05 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Hasta 8.192 tokens de prompt (512 bloques de 16 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 (license: other, license_name: llama3.1) |
| Formato de pesos | safetensors + config.json (sin pickle); modulo PyTorch propio, no compatible con `transformers` AutoModel |

## Arquitectura y entrenamiento

El modulo combina tres partes: `model.v18` (token embeddings sobre el vocabulario de 128.256 tokens del tokenizer de Llama-3.1-8B, encoder de grafo sobre el grafo de conocimiento de LinearRAG y cabezas por bloque), `model.head_b` (puntuacion de recomputacion por bloque para el blender de CacheBlend) y `model.head_a` (logits de reutilizacion por pasaje y nivel de cache). V18 fue destilado de un profesor que lee las atenciones de Llama-3.1-8B-Instruct; en inferencia solo necesita token IDs, los pasajes recuperados y la codificacion del grafo, nunca ejecuta el LLM (`llm_required_at_inference: false`). Las dos cabezas nuevas leen las representaciones de V18 como caracteristicas, y V18 se mantiene congelado con salidas bit a bit identicas.

Entradas: `token_ids` y `token_mask` del tokenizer de Llama-3.1-8B con padding a la derecha (maximo 8.192 tokens); `retrieved_node_ids` y `retrieval_scores` del retriever (top-5 pasajes); `block_source_ids`, `position_recency` y `position_passage_ids` generados por `passage_boundaries.encode_prompt_with_boundaries`; y `node_repr`, la codificacion del grafo via `model.encode_graph`. Cualquier entrada ausente o sobrante lanza `ValueError`. Las etiquetas de entrenamiento se calcularon offline con Llama-3.1-8B-Instruct. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

Salidas: `tier_logits` [B, blokes, 4] (0 descartar, 1 disco, 2 CPU, 3 GPU) y `rank_scores`/`priority` [B, blokes] de V18; `representations` y `contextual_representations` [B, blokes, 256]; `recompute_scores` [B, blokes] de Head B; `reuse_logits` [B, 5, 3] (reutilizacion en 8, 64 o 512 peticiones) y `cache_tier` [B, 5] (3 GPU si se reutiliza en 8 peticiones, 2 CPU en 64, 1 disco en 512, 0 no guardar) de Head A. Conviene distinguir los dos niveles: `tier_logits` es por bloque y responde a la pregunta actual; `cache_tier` es por pasaje y responde a peticiones futuras.

## Capacidades

- Prediccion de importancia por bloque de 16 tokens en prompts RAG de hasta 8.192 tokens.
- Seleccion de bloques a recomputar en CacheBlend, sustituyendo la heuristica de desviacion de K en la capa 1 por una puntuacion aprendida.
- Prediccion de reutilizacion por pasaje recuperado a horizontes de 8, 64 y 512 peticiones.
- Asignacion de nivel de almacenamiento del KV (GPU, CPU, disco o descarte) tanto para la peticion actual como para peticiones futuras.
- Codificacion de grafos de conocimiento de LinearRAG mediante `encode_graph` (2WikiMultihopQA tiene 40.429 nodos entre pasajes y entidades).
- Ejecucion en CPU sin GPU, sin tokenizer ni grafo para la prueba sintetica `example.py`.
- No realiza generacion de texto, razonamiento, codigo ni vision: es un modelo de planificacion de KV cache.

## Casos de uso

- Servicio RAG sobre Llama-3.1-8B-Instruct con top-5 de recuperacion: el modelo decide antes del prefill que bloques recomputar y donde guardar el KV de cada pasaje, reduciendo el trabajo de GPU en cada peticion.
- Planificacion en pipelines de LMCache/CacheBlend: `cache_tier` y `reuse_logits` alimentan la politica de colocacion de KV en GPU, CPU y disco sin necesidad de un heuristica manual de LRU.
- Despliegues en CPU o con GPU limitada: al costar unos 37 ms por prompt en CPU a batch 1 (16 ms solo V18), puede colocarse en el camino de control sin competir por VRAM con el LLM servido.
- Ajuste de politicas de eviction y almacenamiento: la prediccion de reutilizacion a 8, 64 y 512 peticiones permite dimensionar tiers de memoria segun la tasa de reutilizacion observada en el trafico.
- Evaluacion offline de configuraciones de CacheBlend: `recompute_scores` permite simular el coste de recomputacion frente a la calidad antes de desplegar cambios en produccion.
- Sistemas multi-tenant con conocimiento compartido: al predecir la reutilizacion de pasajes, se puede priorizar el cache de documentos consultados por muchos usuarios y descartar los de cola larga.
- Investigacion en destilacion de politicas de KV cache: las representaciones por bloque de 256 dimensiones y las dos cabezas permiten analizar que bloques del prompt dominan la atencion en tareas multi-hop.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una exactitud de 0,83 en la prediccion de nivel de V18 (macro F1 0,78) y tiempos de ejecucion en CPU de aproximadamente 37 ms por prompt a batch 1 con prompts de 5,7k tokens (16 ms para V18 solo).

## Requisitos de hardware

- Inferencia en CPU: el modelo esta disenado para ejecutarse en CPU; el repo ocupa 0,1 GB y los pesos son 36,4 M de parametros.
- Inferencia en GPU: opcional, `CacheBlendV3Model.from_pretrained(path, device="cuda")`; la VRAM necesaria con pesos en fp32 es del orden de 150 MB, aunque no se publica una cifra oficial.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) y en CPU sin acelerador.
- Despliegue: modulo PyTorch propio con `safetensors` y `config.json`; no es compatible con vLLM, llama.cpp, Ollama ni TGI como modelo de generacion. En una arquitectura RAG se integra como servicio auxiliar junto al servidor que sirve Llama-3.1-8B-Instruct.
- Latencia: unos 37 ms por prompt en CPU a batch 1 con 5,7k tokens; el throughput en GPU o con batch mayor no se ha publicado.
- Memoria: el grafo de conocimiento (40.429 nodos en 2WikiMultihopQA) se codifica una vez por version de grafo, no por peticion.

## Comparativa con modelos similares

No hay datos publicados en la informacion disponible para comparar con alternativas de la misma categoria (predictores auxiliares de CacheBlend o de gestion de KV cache). Se pueden senalar las heuristicas que sustituye: CacheBlend clasico, que recomputa el 15 % superior de tokens por desviacion de K en la capa 1, y politicas de cache tipo LRU en LMCache.

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CacheBlend V3 FastShortQ | 36,4 M | 8.192 tokens de prompt | Importancia, recomputacion y reutilizacion de KV | llama3.1 | Hugging Face, 38 descargas |
| V18 (FastShortQ-8K) | 35,05 M | 8.192 tokens de prompt | Importancia y nivel de KV por bloque | llama3.1 (heredada) | integrado en este repo, congelado |
| Heuristica CacheBlend | no aplica | no aplica | Recomputar top 15 % por desviacion de K (capa 1) | no aplica | incluida en CacheBlend |
| LRU de LMCache | no aplica | no aplica | Eviction por antiguedad | no aplica | incluida en LMCache |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde preguntas; solo produce puntuaciones y niveles de cache.
- Depende del tokenizer de Llama-3.1-8B-Instruct (128.256 tokens) y de un prompt con exactamente 5 pasajes recuperados; un top-k distinto o entradas extra lanzan `ValueError`.
- Ventana maxima de 8.192 tokens; los prompts mas largos no estan soportados.
- La licencia llama3.1 incorpora las restricciones de la Llama 3.1 Community License; conviene revisar sus condiciones para uso comercial y la licencia de la cabecera `license: other`.
- Riesgo de alucinacion en el sentido clasico no aplica (no genera texto), pero si hay riesgo de politicas de cache erroneas: una prediccion de importancia o reutilizacion fallida puede degradar la calidad de las respuestas de Llama-3.1-8B o desperdiciar memoria.
- Los 37 ms de latencia se midieron en CPU, batch 1 y prompts de 5,7k tokens; el comportamiento con prompts mas largos o batch mayor no esta documentado.
- El repo tiene una adopcion muy baja (38 descargas, 0 likes) y se creo el 23 de diciembre de 2026, por lo que su validacion en produccion es limitada.
- No hay informacion sobre cuantizacion, idiomas soportados ni composicion del dataset de entrenamiento.
- El codigo debe anadirse al `sys.path` (`snapshot_download` + `sys.path.insert`), ya que `AutoModel` de `transformers` no lo carga.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Yingbing/Llama-CacheBlend-V3-FastShortQ
- Modelo base citado (FastShortQ-8K V18): no disponible, se describe en la model card sin enlace
- Paper de CacheBlend: no disponible en la informacion proporcionada
- Repositorio de LMCache: no disponible en la informacion proporcionada
- Herramientas mencionadas en la model card: `example.py` y `passage_boundaries.encode_prompt_with_boundaries` incluidos en el propio snapshot del repositorio
