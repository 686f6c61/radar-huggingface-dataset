# Twu31/Qwen3-Reranker-4B-Ascend-LowLatency

## Resumen

Twu31/Qwen3-Reranker-4B-Ascend-LowLatency es una variante cuantizada y podada del modelo Qwen3-Reranker-4B de Alibaba Qwen, publicada por el usuario Twu31. Su objetivo es acelerar el reranking de pasajes en pipelines de recuperacion (RAG) sobre hardware Huawei Ascend 910B2, manteniendo una calidad de ordenacion muy cercana a la del modelo original en BF16. El modelo se distribuye en formato safetensors con cuantizacion W8A8 (pesos INT8 simetricos firmados por canal de salida y activaciones INT8 dinamicas por token) y una poda estructurada de capas: la revision `main` conserva 32 bloques decodificadores de los 36 originales.

La propuesta tecnica central es reducir el numero de bloques por los que pasa cada par consulta-documento, de modo que el checkpoint resultante sea contiguo y lo lea directamente el cargador estandar de Ascend, sin necesidad de saltos de capa en tiempo de ejecucion ni kernels personalizados. Segun la model card, over un Ascend 910B2 de 64 GiB el modelo procesa 149,27 documentos por segundo y rerankea cuatro listas de 100 candidatos en 2,68 s de media, frente a 3,06 s del rival comunitario mas rapido. El coste en calidad es muy pequeno pero no nulo: entorno a 0,001 de NDCG@10 en chino e ingles.

El modelo es relevante para equipos que despliegan RAG en entornos con NPU Ascend y necesitan latencia baja en la etapa de reranking. La licencia Apache 2.0 facilita su adopcion comercial. No obstante, el repo es muy reciente y sin actividad (0 descargas, 0 likes en el momento de la consulta), con resultados reportados unicamente por el autor y sin dataset de evaluacion publico adjunto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) especializado como reranker, podado de 36 a 32 bloques en la revision `main` (30 bloques en la rama `speed-30l`) |
| Parametros totales | No disponible con precision (el repo pesa 4,7 GB en W8A8 y el modelo base se denomina Qwen3-Reranker-4B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 512 tokens en los experimentos reportados; el script de ejemplo rechaza prompts de mas de 511 tokens para reservar una posicion al scoring |
| Tipos de cuantizacion | W8A8 INT8: pesos INT8 simetricos firmados por canal de salida, activaciones INT8 dinamicas por token en siete proyecciones por bloque; embeddings y normalizacion en BF16 |
| Idiomas soportados | Evaluado en chino, ingles y japones; la lista oficial de idiomas no esta disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-Reranker-4B, un transformer decoder-only de Qwen3 adaptado a la tarea de ranking de pasajes. El scoring no usa una cabeza clasificadora separada: cada puntuacion es la probabilidad logaritmica cruda del siguiente token `yes` menos la de `no` para un prompt dado. La inferencia en los experimentos del autor se realizo con vLLM 0.32.0 + vLLM-Ascend 0.32.0rc1, PyTorch 2.10.0, torch-npu 2.10.0.post7 y Transformers 5.19.0, con TP 1, ejecucion eager, contexto de 512 tokens, hasta 64 secuencias por lote y 8192 tokens en lote, cache KV de 2 GiB y prefix caching desactivado. Los dos checkpoints comunitarios de comparacion se cargaron con el loader de compressed-tensors.

La innovacion del checkpoint es la poda estructurada combinada con cuantizacion W8A8. El exportador offline (`export.py`, recetas en `recipes.json`) parte de un snapshot BF16 de Qwen3-Reranker-4B, verifica hashes de entrada, cuantiza a INT8 y genera tanto un control de profundidad completa (36 capas) como la variante acortada. La revision de 32 capas elimina los bloques originales con indices base cero 25, 27, 28 y 33 y renumera los restantes; al ser un checkpoint contiguo se puede servir con el cargador estandar de Ascend. No se ha publicado informacion sobre el dataset de entrenamiento del modelo base, la composicion del corpus, ni sobre si hubo RLHF o DPO en su alineamiento.

## Capacidades

- Reranking de pasajes y documentos: devuelve puntuaciones de relevancia consulta-documento y ordena resultados en forma descendente.
- Retrieval para RAG: selecciona que pasajes se envian al modelo generador en un pipeline de recuperacion aumentada.
- Reranking con instruccion de producto (`--product` para busqueda de productos en EcomRetrieval).
- Fusion por reciprocal rank fusion (RRF) opcional con constante de rango 60, comparando posiciones originales y reordenadas.
- Soporte multilingue parcial: evaluado en chino, ingles y japones, aunque la lista oficial de idiomas del modelo base no se detalla en la informacion disponible.
- No es un modelo generativo: no se ha documentado soporte de tool calling, agentes ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Reranking en pipelines RAG sobre NPU Ascend: el modelo reduce el coste de la etapa de reordenacion al eliminar bloques decodificadores y cuantizar a INT8, lo cual es especialmente util cuando la infraestructura ya es Huawei 910B2 y no se dispone de GPUs NVIDIA.
- Busqueda empresarial con latencia estricta: en lotes de 4 consultas con 20 documentos el checkpoint de 32 capas tarda 289,8 ms de media, lo que permite reordenar resultados en un buscador interno con presupuestos de latencia por debajo del segundo.
- Comercio electronico: el modo `--product` y la fusion RRF cubren el caso EcomRetrieval; con 1000 consultas evaluadas el modelo obtiene 537 hits@1 directos y 574 tras fusionar con la recuperacion original, frente a 562 de la recuperacion sin reordenar.
- Filtrado de candidatos en corpus cientifico o multilingue: el autor reporta NDCG@10 de 0,91950 en un split de recuperacion cientifica de 550 consultas y 0,85451 en 400 consultas de producto en japones, lo que indica utilidad en colecciones tecnicas con mezcla de idiomas.
- Optimizacion de memoria en servidores compartidos: el pico de memoria medido es de 10,20 GiB para el checkpoint de 32 capas, inferior a los 10,57 GiB de bowmanslayer y los 10,95 GiB de megafetis, lo que deja mas margen para colocar varias instancias en un mismo 910B2 de 64 GiB.
- Evaluacion comparativa de checkpoints de reranker comunitarios: el repo incluye scripts de verificacion de hashes y de exportacion que facilitan reproducir la comparacion entre variantes W8A8 de distinta profundidad en un mismo entorno.

## Benchmarks y rendimiento

Todos los datos provienen de la model card del autor y se midieron con vLLM-Ascend sobre una unica Ascend 910B2 de 64 GiB. Cada grupo incluye cuatro consultas con 100 candidatos; el tiempo incluye todos los pasos del planificador. Menor tiempo y mayor NDCG@10 son mejores.

| Checkpoint | Docs/s | Media ms | P95 ms | Pico GiB | NDCG@10 chino | NDCG@10 ingles |
|---|---:|---:|---:|---:|---:|---:|
| bowmanslayer W8A8 | 130,66 | 3.061 | 3.108 | 10,57 | 0,75801 | 0,92351 |
| megafetis W8A8 | 127,20 | 3.145 | 3.203 | 10,95 | 0,76109 | 0,92465 |
| Control 36 capas W8A8 | 131,05 | 3.052 | 3.108 | 10,57 | 0,76105 | 0,92263 |
| 32 capas (main) | 149,27 | 2.680 | 2.734 | 10,20 | 0,75697 | 0,92247 |
| 30 capas (speed-30l) | 158,29 | 2.527 | 2.602 | 10,01 | 0,75889 | 0,92319 |

Reducciones de latencia declaradas para la variante `main` de 32 capas: 12,46 % frente a bowmanslayer y 14,78 % frente a megafetis; en una segunda ejecucion en orden inverso, 11,44 % frente a bowmanslayer. El coste en calidad frente a bowmanslayer es de 0,00104 puntos de NDCG@10 tanto en chino como en ingles. La rama de 30 capas reduce el tiempo medio de grupo un 5,70 % adicional, pero en un split cientifico de 550 consultas baja a 0,91820 (frente a 0,91950 del modelo de 32 capas) y en 400 consultas de producto en japones a 0,85344 (frente a 0,85451 del modelo de 32 capas y 0,86001 de bowmanslayer).

Resultados en EcomRetrieval (tiempos medios): 1 consulta x 20 documentos, 95,4 ms con 32 capas y 90,4 ms con 30 capas (frente a 106,1 ms de bowmanslayer y 105,5 ms de megafetis); 4 consultas x 20 documentos, 289,8 ms con 32 capas y 275,6 ms con 30 capas (frente a 318,0 ms y 337,0 ms). Hits@1 directos: 537 con 32 capas y 531 con 30 capas, frente a 543 de bowmanslayer y 545 de megafetis. Hits@1 tras fusion RRF: 574 y 579, frente a 578 y 581; la recuperacion sola obtiene 562 y solo 915 de las 1000 consultas tienen el objetivo en la lista corta.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Inferencia medida en una Ascend 910B2 de 64 GiB con un pico de memoria de 10,20 GiB para la revision `main` de 32 capas y 10,01 GiB para la de 30 capas.
- No hay datos de VRAM para GPU NVIDIA ni para inferencia en CPU en la informacion disponible; no se recomienda extrapolar el consumo desde el tamano del repo.
- Opciones de despliegue documentadas: vLLM-Ascend (vLLM 0.32.0 + vLLM-Ascend 0.32.0rc1, torch-npu 2.10.0, Transformers 5.19.0) y el loader estandar de Ascend, que lee el checkpoint contiguo sin parches de runtime.
- Configuracion de servicio usada en las mediciones: TP 1, ejecucion eager, contexto de 512 tokens, hasta 64 secuencias y 8192 tokens en lote, cache KV de 2 GiB, prefix caching desactivado.
- Latencias y throughput observados: 149,27 documentos/s en grupos de 4 x 100 candidatos, con media de 2,68 s por grupo y P95 de 2,734 s; en EcomRetrieval, 95,4 ms para 1 consulta x 20 documentos y 289,8 ms para 4 consultas x 20 documentos.
- No cabe en GPUs de consumo en el sentido de que no hay soporte ni mediciones documentadas para CUDA; la cuantizacion W8A8 y el pico de 10,2 GiB si sugieren que podria ejecutarse en GPU con unsupported/unverified support, dato no disponible.
- El repositorio pesa 4,7 GB, espacio necesario para descargar una revision completa (tokenizer, configuracion, shards y ficheros Python).

## Comparativa con modelos similares

| Modelo | Profundidad | Cuantizacion | Docs/s (910B2) | Media grupo (ms) | Pico GiB | NDCG@10 chino | NDCG@10 ingles | Licencia |
|---|---|---:|---:|---:|---:|---:|---:|---|
| Este modelo (`main`) | 32 bloques | W8A8 INT8 | 149,27 | 2.680 | 10,20 | 0,75697 | 0,92247 | Apache 2.0 |
| Este modelo (`speed-30l`) | 30 bloques | W8A8 INT8 | 158,29 | 2.527 | 10,01 | 0,75889 | 0,92319 | Apache 2.0 |
| bowmanslayer W8A8 | No disponible | W8A8 INT8 | 130,66 | 3.061 | 10,57 | 0,75801 | 0,92351 | No disponible |
| megafetis W8A8 | No disponible | W8A8 INT8 | 127,20 | 3.145 | 10,95 | 0,76109 | 0,92465 | No disponible |
| Qwen/Qwen3-Reranker-4B (base) | 36 bloques | BF16 | No disponible | No disponible | No disponible | No disponible | No disponible | Apache 2.0 |

La diferencia de rendimiento entre este checkpoint y los dos comunitarios esta medida en el mismo backend (vLLM-Ascend sobre 910B2), lo que hace la comparacion razonablemente controlada. megafetis obtiene la mejor NDCG@10 en ambos idiomas, a costa de ser el mas lento y el que mas memoria pico consume.

## Limitaciones y advertencias

- Riesgo de alucinacion no aplica de la misma forma que en un generador, pero si existe riesgo de ordenacion erronea: los hits@1 directos en EcomRetrieval son 537, por debajo de los 562 de la recuperacion sin reordenar, es decir, el reranking directo empeora el top-1 en esa tarea.
- El propio autor advierte que la regla de fusion RRF se exploro despues de observar la linea base de recuperacion y debe validarse en una muestra separada.
- Solo 915 de 1000 consultas de EcomRetrieval tienen el objetivo en la lista corta; las ausencias se cuentan como fallos, lo que sesga las puntuaciones comparativas.
- El modelo no ha sido evaluado oficialmente fuera de chino, ingles y japones; el comportamiento en otros idiomas no esta disponible.
- Contexto efectivo de 512 tokens en las mediciones y limite de 511 tokens en el script de ejemplo: pasajes o consultas largas requieren troceado previo.
- La poda de capas cambia la calidad de forma no uniforme segun la tarea: la rama de 30 capas rinde mejor en los splits de chino e ingles pero peor en recuperacion cientifica y en producto en japones.
- Es un checkpoint publicado por un tercero, no por el equipo de Qwen: los resultados son autoinformados y sin dataset publico adjunto, y el repo no tiene actividad (0 descargas y 0 likes en el momento de la consulta).
- La verificacion de integridad depende de los hashes de `recipes.json`, y el autor advierte que las versiones de serializacion pueden afectar a los ficheros.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conserva las obligaciones de atribucion y la clausula de patentes; conviene verificar las condiciones sobre el modelo base, que tambien es Apache 2.0.
- El soporte se limita al stack Apache/NPU descrito (vLLM-Ascend y Uneten loader); no hay evidencias de que el checkpoint funcione en GPU NVIDIA o en llama.cpp/Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Twu31/Qwen3-Reranker-4B-Ascend-LowLatency
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-4B
- Checkpoint comunitario bowmanslayer W8A8: https://huggingface.co/bowmanslayer/Qwen3-Reranker-4B-W8A8-INT8
- Checkpoint comunitario megafetis W8A8: https://huggingface.co/megafetis/Qwen3-Reranker-4B-W8A8
- Recetas de exportacion (en el repo): recipes.json
- Scripts incluidos en el repo: rank.py, fuse.py, export.py
