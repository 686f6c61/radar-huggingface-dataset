# YannickGaspar/bge-reranker-v2-m3-FLARE

## Resumen

`YannickGaspar/bge-reranker-v2-m3-FLARE` es una conversion de pesos del checkpoint `BAAI/bge-reranker-v2-m3` de BAAI al formato de ejecucion de NVIDIA HyperFlare, preparada para ejecutarse en una GPU NVIDIA GB10 (arquitectura Blackwell, SM121), como la que integra el DGX Spark. Se trata de un cross-encoder multilingue de la familia XLM-RoBERTa Large que recibe un par consulta-documento y devuelve una puntuacion de relevancia calibrada con sigmoide, apto para tareas de reordenacion de pasajes en pipelines de recuperacion de informacion.

El modelo hereda de BGE-M3 la arquitectura y los pesos, sin reentrenamiento adicional: el autor exporta el checkpoint original en BF16 para el codificador y mantiene la cabeza de clasificacion en FP32. La relevancia practica de esta build es que ofrece una ruta de despliegue especifica para hardware Blackwell GB10 con servidor HTTP que expone `POST /v1/rerank` y `POST /rerank`, graficas CUDA precompiladas y verificacion de pesos mediante firma del publicador.

La model card la etiqueta explicitamente como "concept build": no esta totalmente optimizada ni validada. El autor solo documenta una prueba funcional de extremo a extremo en GB10, sin benchmarks de recuperacion ni medidas de rendimiento, y advierte de que el binario incluye codigo GPU ejecutable que conviene revisar antes de aprobar la clave del publicador. Repo de 1.2 GB, licencia Apache-2.0, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en XLM-RoBERTa Large: 24 capas, 16 cabezas de atencion, ancho oculto 1024 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens por par, incluyendo instruccion opcional y cuatro tokens de frontera |
| Tipos de cuantizacion | BF16 en el codificador y FP32 en la cabeza de clasificacion con sigmoide; no se aplico cuantizacion FP8 |
| Idiomas soportados | no disponible en la informacion proporcionada (la model card lo describe como multilingue) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (revision `gb10` con el nucleo completo y perfil de verificacion `publisher.json`); `main` contiene metadatos, documentacion y perfil de verificacion publico |
| Pipeline | text-ranking |
| Modelo base | BAAI/bge-reranker-v2-m3 |
| Tamano del repositorio | 1,2 GB |
| Precision de ejecucion | BF16 en encoder, FP32 en la cabeza de clasificacion |
| Motor de ejecucion | HyperFlare `ENCODE` sin estado, una GPU, configuracion `gb10-tp1`, sin cache KV |
| Captura CUDA | 21 graficas CUDA, hasta 64 filas segun la longitud de secuencia |
| Carga de memoria observada | 2,06 GiB reportados como cargados, 8 slots activos, 12 graficas subidas |

## Arquitectura y entrenamiento

El modelo es un cross-encoder XLM-RoBERTa Large de 24 capas, 16 cabezas y 1024 de dimension oculta, con una cabeza de clasificacion sobre la representacion de la secuencia que aplica sigmoide para producir `relevance_score`. El servidor construye cada par con el formato `<s> query </s></s> document </s>`; la instruccion opcional se antepone a la consulta y computa dentro del limite compartido de 8.192 tokens. La ejecucion es sin estado y sin cache KV, con grafos CUDA capturados (hasta 21 grafos y 64 filas segun la longitud de secuencia) para reducir el overhead de lanzamiento.

En cuanto al entrenamiento original, el checkpoint procede de BAAI y del equipo FlagEmbedding (`BAAI/bge-reranker-v2-m3`, revision `953dc6f6f85a1b2dbfca4c34a2796e7dde08d41e`). Esta build de la comunidad no aplica entrenamiento adicional ni cuantizacion FP8: la exportacion lee directamente el safetensors original y prepara el codificador en BF16. No se dispone de informacion sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO en la documentacion proporcionada. La receta de encoder y reranker para XLM-R en SM120 procede de voipmonitor (Local Inference Lab), y la build original para GB202 fue tambien publicada por voipmonitor.

## Capacidades

- Reordenacion de pasajes (reranking) en pares consulta-documento con puntuacion de relevancia normalizada mediante sigmoide.
- Soporte de API HTTP de reordenacion en dos rutas: `POST /v1/rerank` y `POST /rerank`.
- Parametro `top_n` para limitar los resultados devueltos y `return_documents: false` para omitir los textos originales en la respuesta.
- Indice de cada resultado referido a la posicion original del documento (indice base cero).
- Instruccion opcional antepuesta a la consulta, dentro del limite de 8.192 tokens por par.
- Capacidad multilingue heredada de XLM-RoBERTa, aunque la lista de idiomas concretos no esta disponible.
- Procesamiento de contexto largo en entrada (hasta 8.192 tokens por par), adecuado para pasajes extensos.
- Integracion como segunda etapa tras un retriever como BGE-M3.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso, y no tiene modo de pensamiento ni capacidades de vision o audio.

## Casos de uso

- Reordenacion en un pipeline RAG: recuperar candidatos con un retriever bi-encoder como BGE-M3 sobre la coleccion completa y pasar los 50-200 mejores pasajes a este cross-encoder para obtener el orden final; los 8.192 tokens por par permiten reordenar fragmentos extensos sin truncar.
- Busqueda documental multilingue: dada una consulta en neerlandes, como en el ejemplo de la model card ("Wanneer moet ik de factuur betalen?"), el modelo puntua documentos en otros idiomas y selecciona el pasaje relevante.
- Reordenacion en un servicio de atencion al cliente: exponer `POST /v1/rerank` detras de un buscador de articulos de ayuda y usar `top_n` y `return_documents: false` para devolver solo indices y puntuaciones al orquestador.
- Filtrado de calidad de fuentes para entrenamiento: puntuar pares pregunta-respuesta candidatos y descartar los que queden por debajo de un umbral de `relevance_score` antes de incluirlos en un dataset.
- Deduplicacion semantica y priorizacion de resultados de busqueda: ordenar resultados de un indice invertido con la puntuacion del cross-encoder para mejorar el orden de presentacion.
- Evaluacion de sistemas de recuperacion: usar las puntuaciones como componente de metricas de reordenacion en entornos de validacion de hasta 64 filas por lote segun la longitud de secuencia.
- Despliegue en hardware Blackwell GB10: ejecutar con `flare run` sobre una unica GPU con verificacion de pesos por clave del publicador, util en entornos DGX Spark donde no hay acceso a motores habituales de reordenacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica verificacion documentada es funcional: en GB10, con la consulta de ejemplo en neerlandes, dos pasadas separadas por tiempo de inactividad seleccionaron el documento indice 1 (la factura debe pagarse en catorce dias), con puntuaciones aproximadas de 0,00001634, 0,932928 y 0,00001633 en el orden de entrada, y ambas rutas HTTP devolvieron el mismo primer resultado. El autor indica que este ejemplo comprueba unicamente la ruta de servicio y no aporta estimaciones de rendimiento ni benchmark general de recuperacion.

## Requisitos de hardware

- GPU NVIDIA GB10 (arquitectura Blackwell, SM121), en configuracion `gb10-tp1` con una sola GPU.
- Memoria: 2,06 GiB reportados como cargados por el runtime, con 8 slots activos y 12 grafos subidos; es una observacion del runtime y excluye otros requisitos del sistema.
- No esta documentada la ejecucion en GPUs consumer (RTX 4090 y similares) ni en A100/H100; esta build esta orientada a GB10.
- Motor: compilacion Linux ARM64 de NVIDIA HyperFlare con soporte nativo de `ENCODE` y la correccion de espera en inactividad (PR 1563); los tests usaron el commit `c07d799053a1`. La CLI v0.8.0 es anterior a esa correccion.
- Despliegue: `flare run` con `--publisher-keys`, `--verify-weights`, `--gpus 0`, `--host 127.0.0.1`, `--port 8000` y `--no-advertise`.
- No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI, ni latencia o throughput medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YannickGaspar/bge-reranker-v2-m3-FLARE (esta build) | no disponible (XLM-R Large, 24 capas, hidden 1024) | 8.192 tokens por par | Cross-encoder de reordenacion | Apache-2.0 | Hugging Face, build especifica GB10/SM121 |
| BAAI/bge-reranker-v2-m3 (checkpoint base) | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Cross-encoder de reordenacion | Apache-2.0 | Hugging Face |
| local-inference-lab/bge-reranker-v2-m3-FLARE (build GB202) | no disponible | no disponible | Cross-encoder de reordenacion | no disponible en la informacion proporcionada | Hugging Face |
| YannickGaspar/bge-m3-FLARE | no disponible | no disponible | Retriever bi-encoder (primera etapa) | no disponible en la informacion proporcionada | Hugging Face |

Las tres primeras comparten pesos de origen (BGE-reranker-v2-m3); la diferencia es el motor de ejecucion y la GPU objetivo. El cuarto es complementario, no equivalente: actua como recuperador inicial.

## Limitaciones y advertencias

- La model card la declara explicitamente como "concept build", no totalmente optimizada ni probada; no hay benchmarks de recuperacion ni medidas de throughput.
- El nucleo de la revision `gb10` incluye codigo GPU ejecutable; el autor recomienda revisar el perfil de verificacion publico (`publisher.json`) y la guia de firma antes de aprobar la clave del publicador (huella SHA-256 de la clave publica: `0d0628998ef32bdd5c17c7b78a18ce858ac8cf76826c8e66239139b18d5303af`).
- Requiere una compilacion concreta de HyperFlare (commit `c07d799053a1` o posterior con la correccion de espera en inactividad); la CLI v0.8.0 no es valida para esta build.
- La cabeza ya aplica sigmoide: aplicar sigmoide de nuevo distorsiona las puntuaciones.
- El limite de 8.192 tokens es compartido entre consulta, instruccion opcional, documento y cuatro tokens de frontera; los documentos mas largos deben trocearse.
- El indice devuelto se refiere a la posicion original del documento, no a la posicion en la lista reordenada.
- Esta build cubre solo el cross-encoder XLM-R basado en BGE-M3; otras familias de reranker y las opciones de seleccion de capas del README original de BAAI corresponden a modelos distintos.
- No se dispone de informacion sobre sesgos, tasas de alucinacion (no aplica estrictamente a un modelo no generativo), cobertura linguistica concreta ni comportamiento fuera de GB10.
- El repositorio tenia 0 descargas y 0 likes en el momento de la consulta, y la build raiz y el directorio de despliegue deben mantenerse juntos.
- Licencia Apache-2.0: permite uso comercial segun los terminos de la licencia, sin restricciones adicionales documentadas en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YannickGaspar/bge-reranker-v2-m3-FLARE
- Rama `gb10` con el nucleo completo: https://huggingface.co/YannickGaspar/bge-reranker-v2-m3-FLARE/tree/gb10
- Perfil de verificacion publico: https://huggingface.co/YannickGaspar/bge-reranker-v2-m3-FLARE/blob/main/publisher.json
- Modelo base: https://huggingface.co/BAAI/bge-reranker-v2-m3/tree/953dc6f6f85a1b2dbfca4c34a2796e7dde08d41e
- Retriever complementario BGE-M3 en formato FLARE: https://huggingface.co/YannickGaspar/bge-m3-FLARE
- Build original GB202: https://huggingface.co/local-inference-lab/bge-reranker-v2-m3-FLARE/commit/7b3de8fad575937198bb37ad09d64d3306e37ec0
- Model card de la build SM120: https://huggingface.co/local-inference-lab/bge-reranker-v2-m3-FLARE/blob/7b3de8fad575937198bb37ad09d64d3306e37ec0/README.md
- NVIDIA HyperFlare: https://github.com/NVIDIA/hyperflare-inference/tree/c07d799053a16500a90d4061ebb54ed0287a5a3d
- Correccion de espera en inactividad: https://github.com/NVIDIA/hyperflare-inference/pull/1563
- Guia de firma: https://github.com/NVIDIA/hyperflare-inference/blob/c07d799053a16500a90d4061ebb54ed0287a5a3d/docs/signing.md
- FlagEmbedding: https://github.com/FlagOpen/FlagEmbedding
- Receta XLM-R encoder y reranker para SM120: https://github.com/local-inference-lab/hyperflare-blackwell-recipes/pull/813
- Perfil de voipmonitor: https://huggingface.co/voipmonitor
- Perfil de voipmonitor en GitHub: https://github.com/voipmonitor
- Paper de referencia citado en los tags: arXiv:2312.15503 (https://arxiv.org/abs/2312.15503)
- Paper de referencia citado en los tags: arXiv:2402.03216 (https://arxiv.org/abs/2402.03216)
