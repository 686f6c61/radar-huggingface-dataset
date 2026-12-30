# YannickGaspar/bge-m3-FLARE

## Resumen
bge-m3-FLARE es una conversion de `BAAI/bge-m3` (modelo de embeddings densos multilingues de la Beijing Academy of Artificial Intelligence y el equipo FlagEmbedding) preparada por YannickGaspar para su ejecucion con el runtime NVIDIA HyperFlare sobre una GPU NVIDIA GB10 (arquitectura Blackwell, SM121 / DGX Spark). El modelo usa un encoder XLM-RoBERTa Large de 24 capas, 16 cabezas de atencion y anchura oculta 1.024 para producir vectores unitarios de 1.024 dimensiones destinados a busqueda por similitud coseno, con un limite de entrada de 8.192 tokens por fila y pooling CLS con normalizacion L2 en FP32 sobre encoder en BF16.

La relevancia de esta ficha radica en que no es un modelo entrenado de nuevo, sino un despliegue de inferencia en un formato especifico (HyperFlare ENCODE, sin cache KV, con 21 grafos CUDA) que cubre la porcion densa de los tres modos de recuperacion originales de BGE-M3. El autor advierte de forma explicita que se trata de un "concept build" no plenamente optimizado ni probado, y que las salidas dispersas y ColBERT multi-vector de BGE-M3 quedan fuera del alcance de esta implementacion.

Su utilidad practica es la de un endpoint compatible con `POST /v1/embeddings` para construir indices de recuperacion multilingues, pero con un caveat de seguridad importante: el paquete incluye codigo GPU ejecutable y requiere revision y firma antes de desplegarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa Large (encoder transformer), 24 capas, 16 cabezas, anchura oculta 1.024 |
| Parametros totales | no disponible en la informacion proporcionada (checksum de BGE-M3: 391 tensores convertidos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens por fila, incluidos ambos tokens de frontera |
| Tipos de cuantizacion | BF16 en el encoder mas FP32 en CLS pooling y normalizacion L2; sin cuantizacion FP8 |
| Idiomas soportados | no disponible como lista explicita (el modelo base BGE-M3 es multilingue) |
| Licencia | MIT |
| Formato de pesos | safetensors (revision `gb10`), con directorio de despliegue y `publisher.json` asociados |
| Dimension de embedding | 1.024 (vector unitario); `dimensions` admite prefijos truncados de 1 a 1.024 con renormalizacion |
| Pipeline | feature-extraction |
| Tamano del repo | 1,2 GB |
| Memoria cargada reportada | 2,05 GiB |
| API expuesta | `POST /v1/embeddings`, formatos `float` y `base64` (bytes float32 little-endian) |
| Ejecucion | HyperFlare `ENCODE` sin estado, 1 GPU, perfil `gb10-tp1`, sin KV cache |

## Arquitectura y entrenamiento
El modelo es un encoder transformer XLM-RoBERTa Large: 24 capas, 16 cabezas y anchura oculta de 1.024, empleado en modo de extraccion de caracteristicas mediante pooling CLS y normalizacion L2 en FP32, con los pesos del encoder en BF16. La ejecucion es sin estado, uno a uno con el perfil `gb10-tp1` sobre una unica GPU GB10 (SM121, familia Blackwell), sin cache KV, porque no hay generacion autoregresiva. Se capturan 21 grafos CUDA con hasta 64 filas por pasada segun la longitud de secuencia; en las pruebas se cargaron 8 slots activos y 12 grafos.

En cuanto al entrenamiento, esta ficha no incorpora datos de entrenamiento propios: el autor indica que no se aplico ningun entrenamiento adicional ni cuantizacion FP8 sobre el checkpoint original. El proceso fue de conversion y precision: el checkpoint PyTorch original de `BAAI/bge-m3` (revision `5617a9f61b028005a4858fdac845db406aefb181`) se convirtio a safetensors verificando que los 391 tensores coincidian byte a byte con la fuente; la conversion posterior a BF16 es un cambio de precision independiente. La receta de encoder y reranker para SM120 la aporto `voipmonitor`, y el port original para GB202 lo publico ese mismo usuario en Local Inference Lab.

La innovacion tecnica reseñable no esta en el modelo sino en el runtime: el servidor HyperFlare aporta soporte nativo de `ENCODE`, grafos CUDA precompilados y verificacion de pesos mediante `publisher.json`. El servidor anade automaticamente los tokens de inicio y fin de XLM-R a cada cadena de texto, por lo que no deben enviarse prefijos de consulta o pasaje; con entrada pretokenizada hay que incluir la frontera completa, con IDs `0` y `2`.

## Capacidades
- Generacion de embeddings densos de 1.024 dimensiones para recuperacion multilingue (pipeline feature-extraction).
- Recuperacion densa (dense retrieval) mediante similitud coseno sobre vectores unitarios.
- Ventana de 8.192 tokens por fila, pensada para pasajes largos y contexto extendido.
- Truncamiento de dimensiones a cualquier anchura entre 1 y 1.024, con renormalizacion automatica, para indexar en espacios reducidos.
- Salidas en `float` o `base64` (bytes float32 little-endian codificados en Base64), verificadas con divergencia inferior a `1e-5` entre ambos formatos a 1.024, 512 y 256 dimensiones.
- Compatibilidad con Postgres/pgvector, FAISS y cualquier almacen de vectores que consuma similitud coseno (deployment via API estandar `/v1/embeddings`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto: es un modelo unicamente de embeddings.
- No incluye las salidas dispersas ni ColBERT multi-vector de BGE-M3 original; el propio autor indica que requieren cabezas adicionales y quedan fuera del nucleo.

## Casos de uso
- Busqueda semantica multilingue: indexar pasajes en varios idiomas y recuperar los mas cercanos a una consulta coseno. El autor incluye un ejemplo en neerlandes que identifica correctamente el documento sobre pagos de factura con similitud 0,818251 frente a 0,306 y 0,384 de los distractores.
- RAG sobre documentacion larga: gracias al limite de 8.192 tokens por fila, permite trocear manualmente el contenido en fragmentos y embederlo sin recortes agresivos; luego se rerankea con `bge-reranker-v2-m3-FLARE` del mismo autor.
- Deduplicacion y clustering de textos: calcular embeddings de un corpus para agrupar documentos semanticamente similares y detectar duplicados antes de entrenar o almacenar.
- Recomendacion de contenido: embedir articulos o entradas de un blog y de las lecturas previas de un usuario y sugerir nuevas piezas por proximidad de coseno.
- Clasificacion zero-shot de incidencias: embedir descripciones de tickets y las etiquetas de categoria, asignar la categoria de mayor similitud, como base de un triaje automatizado.
- Moderacion y filtrado de contenido: comparar mensajes entrantes contra una lista de textos de referencia y marcar los que superen un umbral de coseno.
- Indices en almacenes vectoriales: despliegue de un endpoint local `/v1/embeddings` en infraestructura ARM64 con GPU GB10 para alimentar indices internos sin dependencia de servicios en la nube.
- Ajuste de precision vs coste: reducir `dimensions` a 512 o 256 si la latencia y el tamano del indice importan mas que el recall, siempre que se evalue la calidad antes (el autor lo advierte explicitamente).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato empirico aportado por el autor es una prueba funcional de servido: dos pasadas separadas por tiempo de inactividad seleccionaron el indice 1 (el documento que afirma que la factura vence a los catorce dias), con similitudes coseno de `0.306165`, `0.818251` y `0.384707` en el orden de entrada. El propio autor aclara que esta prueba no proporciona estimaciones de throughput ni un benchmark general de recuperacion.

## Requisitos de hardware
- GPU objetivo: una unica NVIDIA GB10 (Blackwell, SM121) con perfil `gb10-tp1`. El autor indica que el build esta preparado y probado en esa configuracion.
- Memoria: 2,05 GiB reportados como cargados, excluyendo otros requisitos del sistema. El repo pesa 1,2 GB en disco.
- Compatibilidad en GPU de consumo: no disponible; el build esta orientado a GB10/Blackwell. Existe un port previo para GB202/SM120 publicado por `voipmonitor` en Local Inference Lab.
- Software de despliegue: NVIDIA HyperFlare (compilacion Linux ARM64) con soporte nativo de `ENCODE`, en el commit `c07d799053a1` o posterior con el arreglo de espera en inactividad (PR 1563). La CLI de la version v0.8.0 es anterior a ese arreglo.
- Arranque: `hf download YannickGaspar/bge-m3-FLARE --revision gb10` y `flare run ./bge-m3-gb10/model.safetensors --publisher-keys ./bge-m3-gb10/publisher.json --verify-weights --gpus 0 --host 127.0.0.1 --port 8000 --no-advertise`. El archivo raiz y su directorio de despliegue deben mantenerse juntos.
- Escalado de batching: 21 grafos CUDA capturados con hasta 64 filas segun la longitud de secuencia; en las pruebas se subieron 12 grafos y 8 slots activos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embedding | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|---|
| bge-m3-FLARE (este) | no disponible (base: XLM-RoBERTa Large, 24 capas) | 8.192 tokens | 1.024 (truncable) | MIT | HyperFlare sobre GB10 / SM121 | Solo salida densa; sin entrenamiento adicional; build de concepto |
| BAAI/bge-m3 | no disponible en la informacion disponible | no disponible en la informacion disponible | 1.024 | no disponible en la informacion disponible | PyTorch / FlagEmbedding | Base de este build; incluye modos disperso y ColBERT multi-vector |
| bge-reranker-v2-m3-FLARE | no disponible | no disponible | no disponible (modelo de reranking) | no disponible en la informacion disponible | HyperFlare sobre GB10 | Complemento del autor para rerankear los candidatos recuperados |

No hay datos de rendimiento publicados que permitan comparar calidad de recuperacion entre estos modelos dentro de la informacion disponible.

## Limitaciones y advertencias
- Estado del build: el propio autor lo etiqueta como "concept build", no plenamente optimizado ni probado.
- Riesgo de seguridad: el paquete contiene codigo GPU ejecutable. Hay que revisar el perfil de verificacion publico (`publisher.json`) y la guia de firma de HyperFlare antes de aprobar el publisher. Huella SHA-256 de la clave publica: `0d0628998ef32bdd5c17c7b78a18ce858ac8cf76826c8e66239139b18d5303af`.
- Cobertura funcional reducida: no incluye los modos dispersos ni ColBERT multi-vector de BGE-M3, por lo que no reproduce las capacidades hibridas del modelo original.
- Nemotencnia de prefijos: el servidor añade los tokens de frontera de XLM-R; enviar prefijos de consulta o pasaje puede degradar los embeddings. Con entradas pretokenizadas hay que incluir los IDs `0` y `2`.
- Limite de longitud: 8.192 tokens por fila, incluidos ambos tokens de frontera; los textos mayores deben trocearse antes de la peticion.
- Consistencia de dimensiones: si se reduce `dimensions`, debe usarse el mismo modelo y la misma anchura en ambos lados del indice, y evaluar la calidad de recuperacion antes de reducir.
- Sesgos y alucinacion: no hay informacion sobre sesgos por idioma o dominio en el build; al ser un modelo de representacion no genera texto, pero su exposion a sesgos del modelo base puede afectar el recall en idiomas subrepresentados.
- Rendimiento: no se han publicado benchmarks de recuperacion ni cifras de latencia y throughput; la unica prueba documentada es de una sola consulta.
- Dependencia estricta de entorno: requiere Linux ARM64, una GPU Blackwell SM121 y una version de HyperFlare con el arreglo de inactividad; la CLI v0.8.0 no es suficiente.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/YannickGaspar/bge-m3-FLARE
- Rama `gb10`: https://huggingface.co/YannickGaspar/bge-m3-FLARE/tree/gb10
- Perfil de verificacion publico: https://huggingface.co/YannickGaspar/bge-m3-FLARE/blob/main/publisher.json
- Modelo base BAAI/bge-m3: https://huggingface.co/BAAI/bge-m3
- Repositorio FlagEmbedding: https://github.com/FlagOpen/FlagEmbedding
- Runtime NVIDIA HyperFlare: https://github.com/NVIDIA/hyperflare-inference
- Arreglo de espera en inactividad: https://github.com/NVIDIA/hyperflare-inference/pull/1563
- Guia de firma de HyperFlare: https://github.com/NVIDIA/hyperflare-inference/blob/c07d799053a16500a90d4061ebb54ed0287a5a3d/docs/signing.md
- Port GB202/SM120 de Local Inference Lab: https://huggingface.co/local-inference-lab/bge-m3-FLARE
- Reranker asociado: https://huggingface.co/YannickGaspar/bge-reranker-v2-m3-FLARE
