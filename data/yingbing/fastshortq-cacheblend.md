# Yingbing/FastShortQ-CacheBlend

## Resumen

FastShortQ-CacheBlend es un modelo auxiliar de 35,7 millones de parametros (35,05 M en su modelo base) desarrollado por Yingbing para servir cargas RAG con Llama-3.1-8B-Instruct. Su funcion concreta es decidir que bloques de 16 tokens deben recalcularse al recomponer (stitching) cachés KV de pasajes cacheados por separado mediante la tecnica CacheBlend, restaurando la atencion cruzada entre pasajes sin recalcular el prompt completo.

El modelo sustituye el paso de seleccion propio de CacheBlend, que recalcula la capa 1 para todos los tokens y conserva el 15 % superior segun la desviacion de K. Frente a esa regla, con un 15 % de recálculo corrige el 28,2 % de la desviacion KV (frente al 25,7 %), y mantiene la misma calidad recalculando el 13,2 % de los bloques en lugar del 15 %. Ademas, la seleccion cuesta unos 12 ms en CPU frente a unos 30 ms en GPU de la comprobacion de capa 1 de CacheBlend, medida en el mismo nodo.

El modelo es una variante de Llama-CacheBlend-V3-FastShortQ sin su cabecera de reutilizacion de pasajes (que no superaba a LRU), con un emparejador de entidades mas rapido y una llamada que reaprovecha una prediccion del modelo base ya calculada. Se distribuye bajo licencia Llama 3.1 y esta pensado para desplegarse en CPU junto a un servidor de inferencia que ya ejecute Llama-3.1-8B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal especifica para puntuar bloques de 16 tokens (cabecera CacheBlend HeadB sobre FastShortQ-8K), con codificador de grafo de conocimiento incluido; no es un transformer autoregresivo |
| Parametros totales | 35.741.277 (35,05 M en el modelo base FastShortQ-8K) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 8.192 tokens de prompt (512 bloques de 16 tokens) |
| Tipos de cuantizacion | No disponible (solo se documentan pesos safetensors en precision nativa para CPU) |
| Idiomas soportados | No disponible |
| Licencia | Llama 3.1 (etiquetada como `other` con `license_name: llama3.1` en la model card) |
| Formato de pesos | safetensors + config.json (sin pickle); modulo PyTorch plano, no compatible con `transformers` |

## Arquitectura y entrenamiento

El modelo se compone de un modelo base congelado, FastShortQ-8K (35,05 M de parametros), y una cabecera adicional denominada Head B que lee las salidas del base como caracteristicas y produce una nueva salida `recompute_scores` (una puntuacion por bloque, con `-inf` en el padding). El base fue destilado de un modelo profesor que lee la atencion de Llama-3.1-8B-Instruct; en inferencia solo necesita IDs de token, los pasajes recuperados y una codificacion de grafo de conocimiento, y nunca ejecuta el LLM. Las salidas del base pasan sin modificar (identicas bit a bit) a traves de Head B.

Las entradas son exactamente las del modelo base: `token_ids` y `token_mask` de forma [B, 8192]; `retrieved_node_ids` y `retrieval_scores` de forma [B, 5] (top-5 pasajes del retriever); `block_source_ids`, `position_recency` y `position_passage_ids` de forma [B, 512]; y `node_repr` de forma [V, 256], calculada una vez por version del grafo mediante `model.encode_graph` sobre el grafo LinearRAG (40.429 nodos para 2WikiMultihopQA, con embeddings `all-mpnet-base-v2` de dimension 768 como caracteristicas de nodo). Cualquier entrada ausente o sobrante lanza `ValueError`. La model card no detalla numero de tokens de entrenamiento, composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Seleccion de bloques a recalcular en la recomposicion de cachés KV de pasajes cacheados por separado, antes del prefill y sin cargar ningun KV.
- Puntuacion de importancia de cada bloque de 16 tokens respecto a la pregunta del usuario (`rank_scores` y `priority` en rango 0-100, heredados del modelo base).
- Sugerencia de nivel de almacenamiento del KV por bloque (`tier_logits` sobre drop, disk, CPU y GPU) para la peticion en curso.
- Codificacion de grafo de conocimiento mediante red neuronal de grafos (`encode_graph`), calculada una vez por version del grafo.
- Reutilizacion de la prediccion del modelo base (`model.base(**inputs)`) para evitar un segundo pase cuando ya se ha ejecutado por otro motivo.
- Todas las salidas del modelo base se devuelven sin cambios junto a la nueva salida `recompute_scores`.
- No es un modelo de generacion de texto: no produce respuestas, codigo ni razonamiento; su unico proposito es la gestion de cachés KV para inferencia RAG.

## Casos de uso

- Servidor RAG con Llama-3.1-8B-Instruct y CacheBlend: el modelo decide que bloques de 16 tokens recalcular al recomponer cachés de pasajes y reduce el porcentaje de recálculo del 15 % al 13,2 % con calidad equivalente, bajando el coste de prefill en produccion.
- Despliegue en CPU de la logica de seleccion: al costar unos 12 ms por peticion (dado el pase del modelo base) frente a unos 30 ms en GPU de la comprobacion de capa 1 de CacheBlend, libera GPU para la generacion y simplifica el reparto de recursos.
- Gestion de niveles de memoria KV en entornos con VRAM limitada: los `tier_logits` por bloque permiten decidir que KV mantener en GPU, CPU, disco o descartar en funcion de la peticion actual.
- Recuperacion multi-salto sobre grafos de conocimiento (2WikiMultihopQA con LinearRAG): la integracion del grafo de 40.429 nodos permite puntuar pasajes y entidades en consultas que requieren encadenar evidencia.
- Optimizacion de latencia en servicios de preguntas y respuestas con contexto largo de hasta 8.192 tokens: la puntuacion por bloques permite priorizar el recálculo de las zonas mas relevantes del prompt.
- Evaluacion e investigacion en reutilizacion de cachés KV: el modelo sirve como referencia reproducible para comparar reglas heuristicas de seleccion (como la de CacheBlend) frente a una seleccion aprendida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta dos metricas internas del metodo de seleccion:

| Metrica | CacheBlend (regla) | FastShortQ-CacheBlend |
|---|---|---|
| Fraccion de desviacion KV corregida al 15 % de recálculo | 25,7 % | 28,2 % |
| Porcentaje de bloques recalculados con calidad equivalente | 15 % | 13,2 % |
| Coste de la seleccion | ~30 ms en GPU (comprobacion capa 1) | ~12 ms en CPU (con el pase del base) |

## Requisitos de hardware

- Inferencia en CPU: el modelo esta disenado para ejecutarse en CPU; el repositorio ocupa 0,1 GB (35,7 M de parametros en safetensors).
- VRAM estimada: no disponible; no se documenta ejecucion en GPU ni cuantizaciones.
- GPU recomendadas: no aplica para este modelo; la GPU del nodo se reserva para Llama-3.1-8B-Instruct, que es quien consume los KV.
- Compatibilidad con GPU de consumo: no se documenta; el diseno apunta a CPU por defecto.
- Opciones de despliegue: modulo PyTorch plano cargado desde el snapshot (`sys.path.insert` y `CacheBlendHeadBModel.from_pretrained`); no es un modelo `transformers`, por lo que no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI. Requiere ademas los artefactos de LinearRAG para 2WikiMultihopQA (no incluidos) y el tokenizador de `meta-llama/Llama-3.1-8B-Instruct` (acceso restringido).
- Latencia: unos 12 ms en CPU para la seleccion, medidos en el mismo nodo que los ~30 ms en GPU de CacheBlend. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FastShortQ-CacheBlend | 35,7 M | 8.192 tokens | Seleccion de bloques a recalcular en stitching KV (RAG) | Llama 3.1 | Hugging Face (Yingbing/FastShortQ-CacheBlend) |
| Yingbing/Llama-CacheBlend-V3-FastShortQ | ~35 M (modelo base similar) | 8.192 tokens | Igual mas cabecera de reutilizacion de pasajes (no superaba a LRU) | Llama 3.1 | Hugging Face |
| Regla de seleccion de CacheBlend | No aplica (heuristica) | Depende del LLM servido | Seleccion por desviacion de K tras recalcular la capa 1 | Segun el proyecto CacheBlend | Codigo abierto |

No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de artefactos externos: el grafo de LinearRAG para 2WikiMultihopQA (40.429 nodos) no se incluye en el repositorio y debe obtenerse aparte.
- Dependencia del tokenizador de `meta-llama/Llama-3.1-8B-Instruct`, que requiere aceptar la licencia de Meta en el Hub.
- Licencia Llama 3.1: existen restricciones de uso comercial segun los terminos de la licencia de Meta; debe revisarse antes de un despliegue en produccion.
- Idioma: no se indica que idiomas soporta el modelo, aunque las entradas dependen del tokenizador de Llama 3.1 y de grafo y pasajes en el dataset de evaluacion.
- El modelo solo puntua bloques; no genera texto ni valida la calidad final de la respuesta, que depende del LLM servido y del pipeline CacheBlend.
- Las metricas reportadas (28,2 % frente a 25,7 % de desviacion KV corregida) proceden del autor en un escenario concreto y no se acompanan de benchmarks publicos independientes.
- Entradas estrictas: cualquier campo ausente o adicional lanza `ValueError`; la integracion en un pipeline existente debe respetar las formas exactas indicadas.
- La cabecera de reutilizacion de pasajes de la version anterior se elimino porque no superaba a LRU; no debe esperarse esa funcionalidad en este checkpoint.
- Riesgo de sobreajuste al esquema top-5 pasajes y bloques de 16 tokens con ventana de 8.192 tokens: otros tamanos de bloque o numero de pasajes no estan soportados segun la documentacion.
- Repositorio recien creado (0 descargas, 0 likes en el momento de la consulta): no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Yingbing/FastShortQ-CacheBlend
- Modelo base relacionado: https://huggingface.co/Yingbing/Llama-CacheBlend-V3-FastShortQ
- Tokenizador requerido: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- No se han encontrado mas enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
