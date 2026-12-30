# Yingbing/FastShortQ-8K-Reuse-NoHistory

## Resumen

FastShortQ-8K-Reuse-NoHistory es un checkpoint experimental publicado por el usuario Yingbing que extiende el modelo base Yingbing/FastShortQ-8K-noise con una cabeza de prediccion de reutilizacion de bloques KV entre peticiones. El modelo base es un codificador de importancia de bloques KV condicionado por la pregunta; el checkpoint anade una capa GNN relacional (10.086 parametros) que, a partir de la peticion actual y del contenido de la cache, predice en que nivel de jerarquia (GPU, CPU, disco o descarte) conviene retener cada bloque de 16 tokens para peticiones futuras, junto con una prioridad de retencion de 0 a 100.

La particularidad de esta variante es que prescinde de historial de uso: la cabeza no consulta contadores de uso, marcas temporales ni tasas de acceso, de modo que su salida no depende del orden ni del momento de llegada de peticiones anteriores. Eso simplifica la evaluacion (sin ablaciones sobre el orden de llegada) a cambio de perder entre 0,6 y 3,3 puntos de tasa de acierto frente a la version con historial (Yingbing/FastShortQ-8K-Reuse).

El interes practico reside en que devuelve todas las salidas originales del modelo base sin modificarlas y anade, en la misma pasada, la prediccion de reutilizacion con el mismo formato. Segun la model card, supera a LRU en tasa de acierto en las 18 ejecuciones de repeticion de traza evaluadas, con una mejora de entre +0,9 y +3,2 puntos, aunque se trata de una publicacion de investigacion validada en una reproduccion de cache guiada por traza y no integrada todavia en un motor de servicio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador del modelo base FastShortQ-8K-noise (congelado) mas cabeza GNN relacional de una capa, con compuerta condicionada por la pregunta, sobre aristas de arbol de prefijos |
| Parametros totales | No disponible para el modelo base; la cabeza anadida tiene 10.086 parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8K (segun el nombre del modelo base, FastShortQ-8K); el resto no disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Checkpoints PyTorch (`model.pt` para el base y `heads/gnn_prefix_nohist_wave50.pt` para la cabeza); libreria `pytorch` |

## Arquitectura y entrenamiento

El modelo base Yingbing/FastShortQ-8K-noise se mantiene congelado y sin cambios. Procesa los tokens del prompt y produce, por cada bloque de 16 tokens, un vector de 256 dimensiones, ademas de sus salidas propias: log-probabilidades sobre cuatro niveles (drop, disk, cpu, gpu) y una prioridad de 0 a 100 para la peticion actual. Sobre esas representaciones se monta la cabeza de reutilizacion, que aplica una unica capa de GNN relacional con compuerta basada en la pregunta sobre las aristas padre-hijo del arbol de prefijos.

Por cada bloque, la cabeza utiliza el vector del bloque generado por el modelo base, el vector de la pregunta, la longitud del prefijo, si el bloque pertenece a la peticion actual, la similitud bloque-pregunta y las aristas del arbol de prefijos. No utiliza el recuento de usos, el tiempo desde el ultimo uso, la tasa de acceso decaida ni el tiempo de inactividad, que quedan fijados a cero; de ahi la denominacion "no-history". El coste anadido declarado es de aproximadamente 2,4 ms de CPU por peticion, considerando los bloques actuales y 256 bloques retenidos re-puntuados.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni sobre si se emplearon tecnicas de RLHF o DPO. La model card no detalla el procedimiento de entrenamiento de la cabeza ni del modelo base.

## Capacidades

- Prediccion de nivel de retencion en cache por bloque KV de 16 tokens, con cuatro clases: descarte, disco, CPU y GPU, en forma de log-probabilidades.
- Prediccion de nivel para peticiones futuras con horizontes definidos: GPU si se reutiliza en 4 peticiones, CPU en 64, disco en 256 y descarte en caso contrario.
- Prioridad de retencion de 0 a 100, calculada como 100 multiplicado por la media de P(reutilizacion en 1, 4, 16, 64 y 256 peticiones).
- Probabilidad acumulada de reutilizacion para los horizontes 1, 4, 16, 64 y 256 peticiones.
- Re-puntuacion de bloques ya retenidos en cache mediante el parametro `rescore`, con un almacen de bloques (`model.store`) que guarda el vector del modelo base, el hash del padre y la profundidad.
- Conservacion integra de las salidas del modelo base (log-probabilidades de nivel, prioridad, puntuaciones de ranking, representaciones, mascara de tokens y demas), con conversion mediante `as_base_prediction()`.
- Compatibilidad con flujos de cache de prefijos tipo vLLM y LMCache mediante hashes de prefijo de bloques completos.
- No se declaran capacidades de generacion de texto, codigo, matematicas, vision, tool calling, agentes ni multilingues: el checkpoint es un componente de gestion de cache, no un modelo generativo.

## Casos de uso

- Planificacion de colocacion en cache de prefijos en un servidor de inferencia: el modelo devuelve, por cada bloque de 16 tokens de la peticion, la probabilidad de reutilizacion en horizontes de 1 a 256 peticiones, lo que permite llenar primero la GPU con los bloques de mayor P(gpu) y continuar con CPU y disco segun la capacidad disponible (recomendacion explicita de la model card).
- Politica de expulsions en caches LRU existentes: sustituir la evacuacion por antiguedad por una evacuacion guiada por P(retencion), descartando primero los bloques con menor probabilidad y evitando descartar bloques con descendientes en cache, ya que una cache de prefijos solo acierta hasta el primer bloque ausente.
- Evaluacion reproducible de politicas de cache: al no depender del historial de uso, la salida es independiente del orden y del momento de llegada de peticiones, lo que simplifica las comparativas sin necesidad de ablaciones sobre la secuencia de llegada.
- Integracion con Graph RAG: el modelo base consume representaciones de grafo (`node_repr`), identificadores de nodos recuperados y puntuaciones de recuperacion, por lo que encaja en pipelines de recuperacion sobre grafos de conocimiento que comparten prefijos entre consultas.
- Re-puntuacion periodica de bloques retenidos: mediante `rescore`, el motor puede re-evaluar una porcion rotatoria de los bloques almacenados y ajustar su nivel antes de que la cache se llene.
- Investigacion sobre gestion de KV cache en motores tipo vLLM/LMCache: el checkpoint sirve como banco de pruebas para politicas de colocacion en niveles y para medir el equilibrio entre tasa de acierto y coste de CPU en la planificacion.
- Analisis de trazas de trafico: ejecutando la reproduccion de traza descrita por el autor, se pueden comparar politicas frente a LRU con las mismas entradas y medir la ganancia de tasa de acierto en un rango de +0,9 a +3,2 puntos.

## Benchmarks y rendimiento

La model card no publica resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de capacidades. El unico dato cuantitativo es la evaluacion de tasa de acierto en 18 ejecuciones de repeticion de traza:

| Metrica | Resultado |
|---|---|
| Tasa de acierto frente a LRU | Mejora en las 18 ejecuciones de repeticion, entre +0,9 y +3,2 puntos |
| Perdida frente a la version con historial | Entre 0,6 y 3,3 puntos de tasa de acierto |
| Coste anadido de la cabeza | Aproximadamente 2,4 ms de CPU por peticion (bloques actuales mas 256 bloques retenidos re-puntuados) |
| Benchmarks de capacidades (MMLU, HumanEval, GSM8K) | No se han publicado resultados de benchmarks en la informacion disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El checkpoint no declara el tamano del modelo base, y el repositorio figura con 0,0 GB, lo que sugiere que los pesos se distribuyen en otros repositorios.
- GPU recomendadas: no disponibles; la model card no especifica requisitos de GPU.
- Cabeza de reutilizacion: 10.086 parametros, con un coste declarado de aproximadamente 2,4 ms de CPU por peticion; puede ejecutarse en CPU.
- Almacen de bloques: aproximadamente 1 KB por bloque retenido para el vector del modelo base, mas el hash del padre y la profundidad.
- Modelo base: se descarga desde Yingbing/FastShortQ-8K-noise, con la variable de entorno `BASE_MODEL_DIR` para usar una copia local.
- Opciones de despliegue: la model card menciona compatibilidad con entornos de vLLM y LMCache por el uso de hashes de prefijo, pero indica explicitamente que no esta integrado todavia en un motor de servicio. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles, salvo el coste de la cabeza (aproximadamente 2,4 ms de CPU por peticion).

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yingbing/FastShortQ-8K-Reuse-NoHistory | Cabeza GNN sin historial sobre codificador de bloques KV | 8K (base) | Mejora de +0,9 a +3,2 puntos frente a LRU en 18 repeticiones de traza | No disponible | Hugging Face, release de investigacion |
| Yingbing/FastShortQ-8K-Reuse | Cabeza GNN con historial de uso | 8K (base) | Entre 0,6 y 3,3 puntos de tasa de acierto por encima de la variante sin historial | No disponible | Hugging Face |
| Yingbing/FastShortQ-8K-noise | Modelo base: codificador de importancia de bloques KV condicionado por pregunta | 8K | No disponible | No disponible | Hugging Face |
| Politica LRU de una cache de prefijos | Heuristica de evacuacion por antiguedad | No aplica | Referencia frente a la que se compara (mejorada en las 18 ejecuciones) | No aplica | Implementada en motores como vLLM |

No se han identificado otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Estado experimental: es una publicacion de investigacion validada en una reproduccion de cache guiada por traza, no integrada en ningun motor de servicio.
- Perdida de rendimiento frente a la variante con historial: entre 0,6 y 3,3 puntos de tasa de acierto, como precio de no consultar historial de uso.
- Modo de uso recomendado: actuar directamente sobre la etiqueta argmax de cada bloque funciona mal, porque la clase mas probable suele ser "drop" incluso cuando hay un 30-40 % de probabilidad de reutilizacion. La colocacion debe hacerse por probabilidad bajo restriccion de capacidad.
- Gestion del almacen: cuando la cache evacua bloques es necesario llamar a `model.store.forget(evicted_hashes)`; el almacen guarda metadatos de cache (vector, hash del padre y profundidad), no historial de uso.
- El modelo base debe permanecer congelado y sin cambios para conservar las salidas originales.
- Riesgo de alucinacion: no aplica en el sentido habitual, al no ser un modelo generativo; no obstante, la model card no documenta calibracion de las probabilidades ni evaluacion de sesgos.
- Licencia no disponible: no se puede confirmar si se permite el uso comercial sin consultar con el autor.
- Idiomas no disponibles: se desconoce si el codificador base tiene sesgos por idioma o limitaciones de tokenizacion.
- Dependencia de la calidad del hash de prefijos del motor de servicio, necesario para alinear los bloques con la cache real.
- No se documenta soporte para cuantizacion ni para formatos GGUF y similares.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yingbing/FastShortQ-8K-Reuse-NoHistory
- Modelo base (FastShortQ-8K-noise): https://huggingface.co/Yingbing/FastShortQ-8K-noise
- Variante con historial (FastShortQ-8K-Reuse): https://huggingface.co/Yingbing/FastShortQ-8K-Reuse
