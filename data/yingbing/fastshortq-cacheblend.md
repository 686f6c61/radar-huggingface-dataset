# Yingbing/FastShortQ-CacheBlend

## Resumen

FastShortQ-CacheBlend (publicado inicialmente como `Yingbing/Llama-CacheBlend-HeadB-FastShortQ` y renombrado despues como `Yingbing/Llama-FastShortQ-CacheBlend`) es un modelo auxiliar de 35,4 millones de parametros desarrollado por Yingbing para servir cargas RAG con Llama-3.1-8B-Instruct. Su funcion concreta es decidir que bloques de 16 tokens deben recalcularse cuando se cosen (stitch) las KV caches de pasajes cacheados por separado con la tecnica CacheBlend, restableciendo la atencion cruzada entre pasajes antes del prefill y antes de cargar ninguna KV.

Es la variante sin cabeza de reutilizacion de pasajes de `Llama-CacheBlend-V3-FastShortQ`, con el mismo juego de pesos y las mismas puntuaciones de recalculo, pero con un emparejador de entidades mas rapido y una llamada que reutiliza la prediccion del modelo base. Sobre el base `FastShortQ-8K` (35,05 M de parametros, destilado de un profesor que lee la atencion de Llama-3.1-8B-Instruct) anade una unica salida nueva: `recompute_scores`, una puntuacion por bloque de 16 tokens.

Su relevancia practica es de infraestructura: sustituye la regla de seleccion propia de CacheBlend (recalcular la capa 1 de todos los tokens y conservar el 15 % con mayor desviacion de K) por una seleccion aprendida que cuesta unos 12 ms en CPU, frente a unos 30 ms en GPU de la comprobacion de capa 1 de CacheBlend medida en el mismo nodo. A esa velocidad, la seleccion deja de ser cuello de botella en el pipeline de servido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal en grafo mas codificador de bloques (tag `graph-neural-network`, `built-with-llama`); modulo PyTorch plano, no modelo de `transformers` |
| Parametros totales | 35.741.277 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 8.192 tokens de prompt RAG (512 bloques de 16 tokens) |
| Tipos de cuantizacion | No disponible (pesos en `safetensors`, ejecucion en CPU en punto flotante) |
| Idiomas soportados | No disponible (operan sobre token IDs de Llama-3.1-8B-Instruct) |
| Licencia | `other`, con `license_name: llama3.1` (Llama 3.1 Community License) |
| Formato de pesos | `safetensors` mas `config.json`, sin pickle; tamano del repo 0,1 GB |

## Arquitectura y entrenamiento

El modelo base es FastShortQ-8K, de 35,05 millones de parametros, que puntua cada bloque de 16 tokens de un prompt RAG (hasta 8.192 tokens) segun su importancia para la pregunta y sugiere un nivel de almacenamiento (GPU / CPU / disco / descarte) para la KV del bloque en esa peticion. Fue destilado de un profesor que lee la atencion de Llama-3.1-8B-Instruct; en inferencia solo necesita token IDs, los pasajes recuperados y una codificacion de grafo de conocimiento, y nunca ejecuta el LLM. En esta variante el base queda congelado y sus salidas pasan sin cambios bit a bit.

La cabeza B (Head B) lee las salidas del base como caracteristicas y anade `recompute_scores`. La seleccion propuesta fija el 28,2 % de la desviacion de KV con un 15 % de recalculo, frente al 25,7 % de la regla de CacheBlend; iguala la calidad de esa regla recalculando un 13,2 % de los bloques en lugar del 15 %. El conjunto de datos de entrenamiento, el numero de tokens y si se empleo RLHF o DPO no estan disponibles en la informacion proporcionada.

## Capacidades

- Puntuacion de bloques de 16 tokens: devuelve `recompute_scores` con un valor por bloque (hasta 512 bloques por prompt) e `-inf` en el relleno.
- Salidas del modelo base passthrough: `tier_logits` (drop / disco / CPU / GPU), `rank_scores`, `priority` (0-100), `representations` y `contextual_representations` (vectores de 256 dimensiones por bloque).
- Codificacion de grafo de conocimiento: `model.encode_graph(node_features, edge_index, edge_weight)` produce `node_repr` de forma `[V, 256]`, calculada una vez por version de grafo; en 2WikiMultihopQA el grafo LinearRAG tiene 40.429 nodos.
- Seleccion de recalculo previa al prefill, antes de cargar ninguna KV cache.
- Integracion con CacheBlend y LMCache para cosido de KV caches de pasajes cacheados por separado.
- Sin modo pensamiento, sin capacidades de vision ni audio y sin generacion de texto: no es un modelo generativo.
- Soporte de tool calling y de agentes: no disponible (no aplica a un selector de KV).

## Casos de uso

- Servido RAG multi-pasaje con Llama-3.1-8B-Instruct: el modelo decide, antes del prefill, que bloques de los pasajes cosidos hay que recalcular para restaurar la atencion cruzada; reduce el recalculo del 15 % al 13,2 % de bloques manteniendo la calidad.
- Reduccion de coste de GPU en el pipeline de servido: la seleccion se ejecuta en CPU en unos 12 ms (dada la pasada del modelo base), frente a unos 30 ms de GPU de la comprobacion de capa 1 de CacheBlend en el mismo nodo, lo que libera tiempo de GPU para prefill real.
- Planificacion de niveles de KV cache: aprovechando `tier_logits`, `rank_scores` y `priority`, se decide por peticion que bloques residen en GPU, CPU, disco o se descartan, algo util en LMCache con presupuesto de memoria ajustado.
- Precalentado de cache offline: se puntuan y ordenan bloques de una base documental para decidir que KV de pasajes frecuentes merece conservarse y cual se evacua, sustituyendo politicas como LRU (precisamente la cabeza de reutilizacion de pasajes que se elimino en esta variante).
- Consultas de multiples saltos sobre grafo: con `encode_graph` sobre el grafo LinearRAG de 2WikiMultihopQA, el selector incorpora contexto de entidades y pasajes para priorizar bloques de evidencia en preguntas multihop.
- Investigacion sobre atencion entre pasajes: sirve como banco de pruebas reproducible para comparar estrategias de seleccion de recalculo (regla de CacheBlend frente a puntuador aprendido) midiendo desviacion de KV y tasa de bloques recalculados.
- Router de peticiones con presupuesto variable: con `priority` de 0 a 100 se pueden aplicar umbrales distintos segun el SLA de la peticion, recalculando mas bloques en peticiones de alta prioridad.

## Benchmarks y rendimiento

Metricas publicadas por el autor en la model card (no son benchmarks academicos de generacion):

| Metrica | FastShortQ-CacheBlend | Regla de CacheBlend |
|---|---|---|
| Desviacion de KV corregida con 15 % de recalculo | 28,2 % | 25,7 % |
| Tasa de bloques recalculada para igualar calidad | 13,2 % | 15 % |
| Coste de seleccion | ~12 ms en CPU (dada la pasada del base) | ~30 ms en GPU (comprobacion de capa 1) |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible; el modelo no genera texto y no aplica.

## Requisitos de hardware

- Inferencia: 35,74 M de parametros (unos 143 MB en float32), pensado para ejecutarse en CPU; no requiere GPU, con latencia declarada de unos 12 ms por peticion en CPU dada la pasada del modelo base.
- GPU recomendadas: no disponibles; el autor solo reporta la medicion comparativa en GPU de la alternativa (~30 ms) en el mismo nodo, sin especificar el modelo de GPU.
- Cabe con holgura en cualquier GPU de consumo y en CPU; no compite por VRAM con Llama-3.1-8B-Instruct, que es el modelo que realmente consume memoria.
- Opciones de despliegue: carga directa como modulo PyTorch (`snapshot_download` y `CacheBlendHeadBModel.from_pretrained`); vLLM, llama.cpp, Ollama o TGI no son soportes aplicables, salvo la integracion con LMCache/CacheBlend en el servidor de servido.
- Dependencias externas: tokenizer de `meta-llama/Llama-3.1-8B-Instruct` (con acceso aprobado), `passage_boundaries.encode_prompt_with_boundaries`, y, para el grafo, los artefactos de LinearRAG sobre 2WikiMultihopQA (no incluidos en el repo).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Naturaleza | Funcion | Licencia | Estado |
|---|---|---|---|---|---|
| FastShortQ-CacheBlend (este) | 35,74 M | PyTorch plano, GNN + bloques | Seleccion de bloques a recalcular en KV cosida | llama3.1 | Publico en Hugging Face |
| Llama-CacheBlend-V3-FastShortQ | Base 35,05 M + cabeza de reutilizacion | Mismo base con cabeza extra | Incluye prediccion de reutilizacion de pasajes (no supero a LRU) | llama3.1 | Publico en Hugging Face |
| Regla de CacheBlend (capa 1) | No aplica | Heuristica sobre el LLM | Top 15 % por desviacion de K | Segun CacheBlend | Implementado en el pipeline CacheBlend/LMCache |

No hay modelos comparables de terceros con datos disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: solo puntua bloques; no genera texto y no puede usarse sin un Llama-3.1-8B-Instruct y un retriever que construyan las entradas.
- Depende del tokenizer de `meta-llama/Llama-3.1-8B-Instruct`, cuyo acceso es restringido y exige aceptar la licencia de Meta.
- Requiere el grafo LinearRAG de 2WikiMultihopQA, que no se distribuye en el repo; sin el, `node_repr` no se puede calcular y no hay predictivo fiable.
- Las entradas deben coincidir exactamente con el esquema del base (prompt de hasta 8.192 tokens, top-5 pasajes, bloques de 16 tokens); cualquier entrada faltante o sobrante lanza `ValueError`.
- El numero de pasajes recuperados esta fijo en 5; no es configurable sin cambiar el modelo.
- Licencia `other` con `license_name: llama3.1`: el uso comercial queda sujeto a la Llama 3.1 Community License, y el nombre del repo debe empezar por "Llama" segun esa licencia.
- Modelo poco validado por la comunidad: 25 descargas y 1 like en el momento de la consulta; las cifras de calidad reportadas (28,2 % frente a 25,7 %) provienen del autor y estan medidas en su nodo y su configuracion.
- La evaluacion publicada se limita a la metrica de desviacion de KV y a la tasa de bloques recalculados; no hay evaluacion end-to-end de calidad de respuesta ni de rendimiento multilingue.
- No se especifican sesgos, idiomas ni comportamiento fuera del dominio de RAG en ingles del dataset 2WikiMultihopQA; tratese como no validado en otros idiomas y dominios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yingbing/FastShortQ-CacheBlend
- Nombre actual del repo: https://huggingface.co/Yingbing/Llama-FastShortQ-CacheBlend
- Modelo base con cabeza de reutilizacion de pasajes: https://huggingface.co/Yingbing/Llama-CacheBlend-V3-FastShortQ
- Tokenizer requerido: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Paper y repositorio de CacheBlend: no disponibles en la informacion proporcionada
- LinearRAG (artefactos de grafo 2WikiMultihopQA): no disponibles en la informacion proporcionada
- LMCache: no disponible enlace en la informacion proporcionada
