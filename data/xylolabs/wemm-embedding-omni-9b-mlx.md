# Xylolabs/WeMM-Embedding-Omni-9B-MLX

## Resumen

WeMM-Embedding-Omni-9B-MLX es una conversion al framework MLX del modelo de embeddings multimodales tencent/WeMM-Embedding-Omni-9B, publicada por Xylolabs. El objetivo es ofrecer el codificador de texto del modelo original en cuantizaciones de 8, 6 y 4 bits para su ejecucion en Apple silicon mediante la libreria MLX. El repositorio incluye unicamente los tensores del modelo de lenguaje; las torres de vision y audio del checkpoint original se han descartado, por lo que el artefacto resultante es un extractor de caracteristicas puramente textual.

El modelo base es un transformer de aproximadamente 9.000 millones de parametros (el repo de 8 bits ocupa unos 8,45 GB) con soporte de embeddings Matryoshka (MRL), lo que permite truncar el vector de salida a 64, 128, 256, 512, 1024, 2048 o 4096 dimensiones sin reentrenar. Esta pensado para tareas de recuperacion y similitud semantica, con un formato de pooling especifico: se toma el estado oculto final en el token especial `` (id 248077) y se aplica normalizacion L2 en BF16.

La relevancia actual del artefacto es de nicho: cubre la demanda de embeddings de alta dimensionalidad ejecutables en macOS sobre MLX, algo poco comun en modelos de este tamano. La model card advierte de que las metricas de calidad (similitud coseno frente al BF16 original y nDCG@10/Recall@10 en SciFact) figuran como "pending", es decir, aun no verificadas publicamente. El repositorio registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (backbone compatible con el modelo de texto Qwen3.5 de mlx-lm), con pooling en token `` y embeddings Matryoshka |
| Parametros totales | Aproximadamente 9.000 millones (el repo de 8 bits ocupa 8.452.801.942 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits, 6 bits y 4 bits (cuantizacion afina de MLX, group size 64) |
| Idiomas soportados | No disponible (la model card menciona pasajes de calibracion en coreano e ingles, pero no declara cobertura oficial) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (cuantizados, para MLX); repositorio de 19,4 GB en total |

## Arquitectura y entrenamiento

El modelo base es un transformer causal de aproximadamente 9.000 millones de parametros. La model card de la conversion indica que los tensores del modelo de lenguaje cargan en el modelo de texto Qwen3.5 de mlx-lm, lo que sugiere una arquitectura derivada de la familia Qwen con atencion causal. El checkpoint incorpora ademas un mecanismo Gated DeltaNet, cuyos parametros de decaimiento y sesgo se mantienen sin cuantizar en esta conversion. El modelo original de Tencent es multimodal (texto, imagen y audio), pero esta version MLX elimina las torres de vision y audio, el escalar `logit_scale` y la cabeza de vocabulario.

El proceso de conversion aplica cuantizacion afina de MLX con group size 64 sobre pesos lineales y de embedding; las capas de normalizacion, la convolucion y los parametros de Gated DeltaNet permanecen en precision sin cuantizar. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. La model card menciona que la calibracion de la verificacion de calidad se realizo sobre 2.000 parrafos de calibracion y 170 pasajes retenidos de Wikipedia en coreano y codigo.

## Capacidades

- Generacion de embeddings de texto para recuperacion semantica y similitud, con pooling en el token ``.
- Embeddings Matryoshka: truncado del vector a 64, 128, 256, 512, 1024, 2048 o 4096 dimensiones manteniendo la normalizacion L2.
- Soporte de instrucciones opcionales antepuestas al texto de entrada (parametro `instruction` en la funcion de tokenizacion).
- Procesamiento por lotes con padding a la derecha; al ser el backbone causal, el padding posterior al ultimo token no altera el resultado.
- Capacidades multimodales (vision y audio): no incluidas en esta conversion; se remite al repositorio GGUF del mismo autor para imagenes.
- Tool calling, agentes, razonamiento multi-paso y modo thinking: no disponibles, al tratarse de un modelo de embeddings y no de un modelo generativo.
- Capacidades multilingues: no declaradas oficialmente; la unica evidencia es el uso de pasajes en coreano en la verificacion.

## Casos de uso

- Busqueda semantica en aplicaciones macOS nativas: el modelo puede integrarse en apps de escritorio para Apple silicon mediante MLX, generando embeddings de documentos y consultas con vectores de 256 o 512 dimensiones para reducir memoria y latencia.
- Recuperacion aumentada (RAG) en local: al ejecutarse en MLX sin GPU dedicada, es adecuado para pipelines RAG que deban permanecer en el dispositivo, indexando fragmentos de documentacion con vectores truncados a 256 dimensiones.
- Deduplicacion y agrupamiento de textos: la similitud coseno entre embeddings permite agrupar articulos, tickets o registros duplicados en lotes, aprovechando el procesamiento por lotes con padding a la derecha.
- Clasificacion zero-shot por similitud: comparar embeddings de textos con embeddings de etiquetas descriptivas para categorizar correos o incidencias sin entrenamiento adicional.
- Filtrado de contenido y moderacion: calcular la distancia semantica frente a descripciones de referencia de contenido no deseado; la licencia Apache-2.0 permite uso comercial sin restricciones de atribucion adicionales.
- Prototipado e investigacion en entornos Apple: util para experimentar con embeddings de 9B y dimensiones Matryoshka en portatiles con chip M-series, antes de migrar a un despliegue en servidor con el checkpoint BF16 original.
- Sistemas de recomendacion basados en contenido: representar articulos o productos como vectores y recuperar los mas proximos a la historial del usuario, con vectores de 64 dimensiones para indices en memoria.

## Benchmarks y rendimiento

La model card incluye una tabla de verificacion cuyos valores figuran todos como "pending" (pendientes) en el momento de la consulta. No se han publicado resultados definitivos.

| Carpeta | Tamano (bytes) | Coseno 4096 | Coseno 256 | Coseno 64 | SciFact nDCG@10 | SciFact Recall@10 | Estado |
|---|---:|---:|---:|---:|---:|---:|---|
| 8bit | 8.452.801.942 | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente |
| 6bit | 6.469.143.691 | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente |
| 4bit | 4.485.485.567 | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente |

La metodologia declarada mide la similitud coseno media entre el embedding agrupado de cada archivo y el del modelo BF16 sobre 2.170 textos (2.000 parrafos de calibracion y 170 pasajes retenidos de Wikipedia en coreano y codigo), tanto a 4096 dimensiones como en los prefijos Matryoshka de 256 y 64. SciFact emplea 300 consultas de test frente a 2.400 documentos. Las mediciones se realizaron con el backend CUDA de MLX sobre una NVIDIA H200, no sobre Apple silicon, y no se publican cifras de velocidad.

## Requisitos de hardware

- VRAM/RAM unificada estimada: aproximadamente 8,5 GB para la variante de 8 bits, 6,5 GB para 6 bits y 4,5 GB para 4 bits, solo para los pesos.
- GPU recomendadas: para el checkpoint BF16 original, A100 o H100; para esta conversion, chips Apple M-series con memoria unificada suficiente (M1 Pro de 16 GB en adelante para 8 bits; M1 de 8 GB solo para 4 bits).
- Cabe en GPU de consumo: si, en tarjetas con 8-12 GB de VRAM mediante el backend CUDA de MLX (la model card cita pruebas en H200 con CUDA), o en Apple silicon con memoria unificada.
- Opciones de despliegue: MLX y mlx-lm (probado con mlx 0.32.5 y mlx-lm 0.32.2), mas la libreria `tokenizers`. Para imagenes, el autor remite a la variante GGUF; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para esta conversion.
- Latencia y throughput: no disponibles; la model card indica explicitamente que no incluye cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-9B-MLX (esta ficha) | ~9B | no disponible | safetensors MLX (8/6/4 bits) | Apache-2.0 | Conversion MLX, solo texto |
| tencent/WeMM-Embedding-Omni-9B | ~9B | no disponible | safetensors | Apache-2.0 | Modelo original multimodal (texto, imagen, audio) |
| Xylolabs/WeMM-Embedding-Omni-9B-GGUF | ~9B | no disponible | GGUF | Apache-2.0 | Conversion GGUF del mismo autor, cubre imagenes |

No se dispone de datos de rendimiento publicados para establecer una comparacion cuantitativa con alternativas de la misma categoria; las metricas de la conversion MLX figuran como pendientes.

## Limitaciones y advertencias

- Solo texto: las torres de vision y audio, el escalar `logit_scale` y la cabeza de vocabulario se han eliminado; no puede procesar imagenes ni audio.
- Metricas sin verificar: todos los valores de calidad (coseno y SciFact) figuran como "pending"; no hay evidencia publica de la perdida de precision frente al BF16.
- Sin cifras de velocidad: las pruebas se hicieron con el backend CUDA de MLX en una H200, no en Apple silicon, por lo que el rendimiento real en Mac no esta documentado.
- Sesgos: no disponibles; la model card no documenta evaluaciones de sesgo ni de toxicidad.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero los embeddings pueden producir similitudes espurias en dominios alejados de los datos de entrenamiento del modelo original.
- Cobertura idiomatica no declarada: la unica evidencia es el uso de pasajes en coreano e ingles en la calibracion; no se garantiza calidad en castellano.
- Longitud de contexto no especificada: limita el uso con documentos largos sin fragmentacion previa.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar la licencia del modelo base de Tencent para confirmar compatibilidad y obligaciones de atribucion.
- Repositorio sin adopcion: 0 descargas y 0 likes en el momento de la consulta; no hay comunidad que valide su comportamiento en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-MLX
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-9B
- Variante GGUF (imagenes): https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-GGUF
- Repositorio del autor (assets y herramienta de cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
- MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
