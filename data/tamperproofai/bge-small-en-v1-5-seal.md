# tamperproofai/bge-small-en-v1.5-seal

## Resumen

`bge-small-en-v1.5-seal` es un paquete cifrado con formato propietario `SEALPKG1` que encapsula el modelo de embeddings `BAAI/bge-small-en-v1.5` de BAAI, orientado a generacion de vectores de 384 dimensiones para pipelines RAG y recuperacion semantica. Lo publica la organizacion `tamperproofai` y no es un modelo nuevo: es una envoltura de seguridad sobre el checkpoint original, con pesos cifrados en reposo y verificacion de integridad en cada inferencia.

El modelo subyacente tiene 33 millones de parametros, una ventana de contexto de 512 tokens (caracteristica de la familia BGE small v1.5) y esta entrenado principalmente en ingles. La variante `seal` anade propiedades de proteccion: pesos cifrados en disco (entropia cercana a 8 bits por byte), verificacion fail-closed de integridad y un recibo firmado `X-Seal-Receipt` por llamada, sin requerir TEE de CPU o GPU.

Su relevancia practica radica en que expone el modelo a traves de un servidor local compatible simultaneamente con la API de Ollama y con los endpoints OpenAI (`/v1/embeddings`, `/v1/chat/completions`, streaming SSE y NDJSON), lo que permite sustituir backends en herramientas como Open WebUI, LM Studio, Jan o AnythingLLM sin reescribir integraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT, modelo base BAAI/bge-small-en-v1.5) |
| Parametros totales | 33 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base BGE small v1.5 usa 512 tokens) |
| Tipos de cuantizacion | Q8 (segun la model card) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Paquete cifrado `SEALPKG1` (`model.seal`, 68,70 MiB); SHA-256 del artefacto `d7dff1a0e1403fbbed5ea48f18bcbe67d0ce6883f6290227a98b8d26d09adf30` |

## Arquitectura y entrenamiento

El modelo subyacente, `BAAI/bge-small-en-v1.5`, es un transformer encoder tipo BERT de 33 millones de parametros especializado en extraccion de caracteristicas y generacion de embeddings densos de 384 dimensiones. La model card no detalla el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion de la variante `seal` no es arquitectonica sino de empaquetado y ejecucion: el checkpoint se distribuye como un contenedor cifrado (`model.seal`) con pesos cifrados en reposo, verificacion de integridad fail-closed y un recibo firmado (`X-Seal-Receipt`) emitido en cada llamada de inferencia. El runtime `seal serve` expone `model.seal` mediante un servidor local que habla tanto los endpoints `/api/*` de Ollama como los `/v1/*` de OpenAI, incluido `/v1/embeddings`, con soporte de streaming SSE y NDJSON. La model card afirma una similitud coseno de al menos 0,999 frente al modelo base, sin detallar el procedimiento de evaluacion.

## Capacidades

- Generacion de embeddings densos de 384 dimensiones para busqueda semantica y RAG.
- Similitud semantica y recuperacion de documentos (ranker o embedder en pipelines de retrieval).
- Extraccion de caracteristicas (`pipeline_tag: feature-extraction`).
- Inferencia local en CPU, Apple Silicon (Metal) y GPU CUDA.
- Servidor local con API dual: compatible con Ollama (`OLLAMA_HOST`) y con OpenAI (`/v1/embeddings`, `/v1/chat/completions`, `/v1/completions`).
- Streaming SSE y NDJSON.
- Pesos cifrados en reposo con verificacion de integridad y recibo firmado por inferencia.
- No dispone de capacidades de vision, audio, tool calling, agentes ni modo de razonamiento explicito segun la informacion disponible.
- Soporte multilingue: no disponible (no declarado).

## Casos de uso

- Busqueda semantica en corpus internos: se indexan documentos en una base vectorial usando los embeddings de 384 dimensiones del modelo, y las consultas se sirven desde el endpoint `/v1/embeddings` del servidor local sin salir de la red.
- RAG con requisitos de confidencialidad: al mantener los pesos cifrados en disco y verificar integridad en cada carga, el despliegue en entornos con politicas de cumplimiento estrictas evita almacenar checkpoints en claro.
- Deduplicacion y agrupacion de registros: los embeddings permiten calcular similitud coseno por lotes para detectar duplicados o clusters tematicos en tablas de tickets, articulos o catalogo.
- Aplicaciones de escritorio con Ollama, LM Studio, Jan o Msty: al compatibilizar con los endpoints de Ollama y OpenAI, basta apuntar `OLLAMA_HOST` o la URL base personalizada a `http://127.0.0.1:11434` para sustituir un backend sin tocar el codigo cliente.
- Recuperacion en asistentes con Open WebUI o AnythingLLM: estas herramientas consumen embeddings desde el mismo servidor local y pueden integrarse como un embedding provider adicional.
- Auditoria de inferencias: el recibo firmado `X-Seal-Receipt` permite registrar cada llamada para trazabilidad en entornos regulados o revisiones de cumplimiento.
- Prototipado en portatil: 33 M de parametros y cuantizacion Q8 permiten ejecutar el modelo en CPU o en Apple Silicon sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona unicamente una similitud coseno superior a 0,999 respecto al modelo base `BAAI/bge-small-en-v1.5`, sin detallar el dataset ni el metodo de comparacion.

## Requisitos de hardware

- Espacio en disco: 68,70 MiB para `model.seal` (repo de 0,1 GB).
- VRAM/RAM para inferencia: no disponible de forma explicita; con 33 M de parametros en Q8 la ejecucion cabe en CPU y en Apple Silicon Metal o CUDA segun la model card.
- GPU recomendadas: no se especifican; el modelo esta pensado para CPU, Apple Silicon y CUDA.
- Hardware de consumidor: 33 M de parametros permite ejecutarlo en cualquier GPU de consumidor, e incluso solo con CPU.
- Opciones de despliegue: `seal serve --seal-file model.seal --port 11434 --hf-tokenizer BAAI/bge-small-en-v1.5`; interoperable con Ollama, MLX (`mlx_lm.server` en Apple Silicon), LM Studio, Jan, Msty, llama-server, LocalAI, KoboldCpp, Open WebUI y AnythingLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `tamperproofai/bge-small-en-v1.5-seal` | 33 M | No disponible | Apache-2.0 | Hugging Face (paquete `.seal`) | Pesos cifrados, servidor local compatible Ollama/OpenAI |
| `BAAI/bge-small-en-v1.5` | 33 M | 512 tokens | MIT (segun la model card de BAAI) | Hugging Face (safetensors) | Modelo base sin cifrado; requiere runtime estandar |
| `BAAI/bge-base-en-v1.5` | ~109 M | 512 tokens | MIT | Hugging Face | Mayor dimension de embedding (768) y coste superior |
| `sentence-transformers/all-MiniLM-L6-v2` | ~22,7 M | 256 tokens | Apache-2.0 | Hugging Face | Alternativa ligera muy extendida para embeddings |

Los datos de licencia y contexto de los modelos alternativos se incluyen como referencia general y no provienen de la informacion proporcionada en esta busqueda.

## Limitaciones y advertencias

- Es un envoltorio cifrado de un modelo existente: el checkpoint original `BAAI/bge-small-en-v1.5` esta disponible publicamente en Hugging Face, por lo que la proteccion del paquete `.seal` recae sobre el artefacto almacenado, no sobre la exclusividad del modelo.
- Licencia Apache-2.0: permite uso comercial y modificacion con obligaciones de atribucion y avisos; conviene revisar los terminos adicionales del runtime `seal` y su SDK, que no aparecen detallados en la model card.
- El modelo es de extraccion de caracteristicas, no un generador de texto: no debe usarse como LLM conversacional, pese a que el servidor expone `/v1/chat/completions`.
- Idiomas soportados no declarados; el modelo base BGE small v1.5 esta orientado a ingles, por lo que el rendimiento en castellano u otros idiomas puede degradarse.
- Longitud de contexto no indicada en la model card; en el modelo base la ventana es de 512 tokens, lo que limita documentos largos si no se troceada.
- Riesgo de alucinacion: no aplica de forma directa al no generar texto, pero la calidad de recuperacion dependera del modelo base.
- La afirmacion de similitud coseno >= 0,999 no se acompana de metodologia publicada; debe verificarse en el caso de uso concreto.
- El paquete esta distribuido en un formato propietario `SEALPKG1` que exige el runtime `seal`; no se puede cargar directamente con `transformers`, `sentence-transformers` ni llama.cpp sin ese servidor.
- No se han publicado benchmarks propios ni datos de latencia o throughput.
- Repositorio con 0 descargas y 0 likes: sin evidencia de adopcion ni de mantenimiento continuo.

## Enlaces

- Hugging Face: https://huggingface.co/tamperproofai/bge-small-en-v1.5-seal
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
- Documentacion: https://tamperproof.io/docs/
- SDK e integraciones del servidor local: https://tamperproof.io/docs/reference/sdk/
