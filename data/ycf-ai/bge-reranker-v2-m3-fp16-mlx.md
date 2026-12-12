# YCF-AI/bge-reranker-v2-m3-fp16-MLX

## Resumen

YCF-AI/bge-reranker-v2-m3-fp16-MLX es una conversion a FP16 y al formato MLX del cross-encoder multilingue BAAI/bge-reranker-v2-m3, desarrollado originalmente por BAAI (Beijing Academy of Artificial Intelligence) dentro del ecosistema FlagEmbedding. El modelo resuelve la segunda fase de un pipeline de recuperacion de informacion (retrieval): recibe pares consulta-documento y devuelve una puntuacion de relevancia que permite reordenar los candidatos recuperados previamente por un modelo de embeddings. Se trata de un cross-encoder basado en la arquitectura XLM-RoBERTa, con 567.755.777 parametros totales y una ventana de entrada compartida de 8192 tokens entre consulta y documento.

La relevancia de esta version concreta es su orientacion al hardware de Apple Silicon: los pesos estan convertidos a MLX en FP16 y se distribuyen junto a un preset de oMLX 0.8.5, lo que permite ejecutar el reordenador de forma nativa en chips M-series sin depender de CUDA ni de PyTorch. El autor documenta una mejora medible de latencia frente a una conversion parcial (solo tablas de embeddings en FP16): la mediana para 24 documentos baja de 385,4-386,8 ms a 305,5-309,3 ms en un M1 Ultra de 64 GiB, manteniendo R@1 y MRR@10 sin cambios y con una diferencia maxima de puntuacion de 0,0034 sobre 1152 pares evaluados.

No se ha reentrenado el modelo: la conversion afecta exclusivamente al almacenamiento de los 393 tensores, que pasan a FP16, mientras que el tokenizador y el `config.json` se conservan intactos (incluido el valor `torch_dtype: float32` del upstream). La licencia Apache-2.0 se mantiene y el autor incluye un registro de cambios y sumas SHA-256 para verificar la integridad de la descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (cross-encoder, text-classification) |
| Parametros totales | 567.755.777 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8192 tokens compartidos entre consulta y documento |
| Tipos de cuantizacion | FP16 (todos los tensores); sin otras variantes en este repo |
| Idiomas soportados | multilingue (heredado de bge-reranker-v2-m3; lista concreta no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |
| Tamano del repositorio | 1,2 GB |
| Pipeline | text-classification (reordenacion) |
| Modelo base | BAAI/bge-reranker-v2-m3 |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en XLM-RoBERTa que procesa conjuntamente la consulta y el documento candidato, produciendo una puntuacion escalar de relevancia en lugar de representaciones vectoriales independientes. Esta formulacion permite capturar interacciones token a token entre consulta y pasaje, lo que habitualmente mejora la precision frente a la similitud coseno de un bi-encoder, a costa de un mayor coste computacional por par evaluado. La ventana de 8192 tokens se reparte entre la consulta y cada documento, de modo que documentos largos consumen presupuesto de contexto y pueden requerir troceado.

Esta publicacion no incluye entrenamiento ni ajuste fino: es una conversion de precision y formato del checkpoint original de BAAI. El autor convirtio primero tres tablas de embeddings a FP16, verifico los rangos numericos y despues convirtio los 390 tensores restantes, dejando los 393 tensores almacenados en FP16. No se modificaron el tokenizador ni `config.json`, y el campo `torch_dtype` conserva el valor `float32` del upstream. Los detalles de entrenamiento originales (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Reordenacion de pasajes recuperados: asigna una puntuacion de relevancia a cada par consulta-documento y permite ordenar candidatos de mayor a menor relevancia.
- Soporte multilingue: hereda el caracter multilingue del modelo base, util para busquedas en corpus con varios idiomas.
- Manejo de consultas y documentos largos: ventana compartida de 8192 tokens; para textos extensos el autor sugiere puntuar fragmentos de aproximadamente 192 tokens y quedarse con la mejor puntuacion por documento.
- Integracion como endpoint de reordenacion: el preset de oMLX expone el modelo a traves de `/v1/rerank` con parametros `query`, `documents` y `top_n`.
- Clasificacion de texto: pipeline declarado `text-classification`.
- No dispone de generacion de texto, razonamiento generativo, codigo, matematicas, vision, audio, tool calling ni modo de pensamiento; es un modelo discriminativo de reordenacion.

## Casos de uso

- Busqueda empresarial en dos fases: un modelo de embeddings recupera, por ejemplo, los 50 candidatos mas proximos y este cross-encoder los reordena; el autor recomienda empezar con 16 candidatos y ajustar segun la coleccion.
- RAG sobre documentacion tecnica: tras la recuperacion vectorial, reordenar los fragmentos antes de enviarlos al modelo generador reduce el ruido en el contexto y mejora la fidelidad de las respuestas.
- Asistentes de atencion al cliente con base de conocimiento multilingue: el reordenador prioriza los articulos mas relevantes para la consulta del usuario antes de que un LLM redacte la respuesta.
- Busqueda juridica o normativa: con documentos largos, trocear en fragmentos de unos 192 tokens, puntuar cada uno y conservar la mejor puntuacion por documento para no perder secciones relevantes.
- Reordenacion de resultados en aplicaciones locales para macOS: al ejecutarse en MLX sobre Apple Silicon, encaja en herramientas de escritorio o servidores locales sin GPU NVIDIA.
- Filtrado y deduplicacion de candidatos en pipelines de mineria de datos: usar la puntuacion para descartar pasajes por debajo de un umbral calibrado con datos propios.
- Evaluacion de calidad de recuperacion: comparar configuraciones de embeddings midiendo R@1 y MRR@10 con las puntuaciones del reordenador como referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible; el modelo es un reordenador y no un modelo generativo. El autor si documenta mediciones propias de latencia y estabilidad numerica:

| Medicion | Configuracion | Resultado |
|---|---|---|
| Latencia mediana, 24 documentos | Solo embeddings en FP16 | 385,4-386,8 ms |
| Latencia mediana, 24 documentos | Todos los tensores en FP16 | 305,5-309,3 ms |
| Diferencia maxima de puntuacion | 1152 pares | 0,0034 |
| Pares que cruzan el umbral 0,05 | 1152 pares | 1 |
| R@1 y MRR@10 | Comparativa FP16 parcial vs total | sin cambios |

Hardware de la medicion: M1 Ultra de 64 GiB, oMLX 0.7.1, ejecucion aislada, fecha 2026-10-21.

## Requisitos de hardware

- VRAM o memoria unificada: el repo pesa 1,2 GB en FP16; en Apple Silicon la memoria unificada necesaria es del orden de esa cifra mas el overhead del runtime.
- Hardware objetivo: Apple Silicon (chips M-series); el formato MLX no esta pensado para GPU NVIDIA.
- Cabe en equipos de consumo: si, en cualquier Mac con Apple Silicon y memoria suficiente para el runtime de oMLX; el autor valido en un M1 Ultra de 64 GiB.
- Despliegue: oMLX 0.8.5 (preset incluido en `omlx/model-entry.json`), endpoint `/v1/rerank`; descarga via Hugging Face CLI con verificacion `shasum -a 256 -c SHA256SUMS`.
- Latencia estimada: mediana de 305,5-309,3 ms para 24 documentos en M1 Ultra; el autor advierte que lotes grandes de reordenacion pueden retrasar chats concurrentes.
- Ajustes del preset: `model_alias` BGE-Reranker-V2-M3, `ttl_seconds` 3600, `is_pinned` y `trust_remote_code` en false.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| YCF-AI/bge-reranker-v2-m3-fp16-MLX | 567,8 M | 8192 tokens compartidos | MLX safetensors FP16 | Apache-2.0 | Conversion para Apple Silicon, preset oMLX |
| BAAI/bge-reranker-v2-m3 | 567,8 M | 8192 tokens compartidos | safetensors (PyTorch) | Apache-2.0 | Modelo original, mismo comportamiento esperado |
| BAAI/bge-reranker-base | no disponible en la informacion proporcionada | no disponible | safetensors | Apache-2.0 (upstream) | Alternativa mas ligera de la misma familia |
| BAAI/bge-reranker-large | no disponible en la informacion proporcionada | no disponible | safetensors | Apache-2.0 (upstream) | Alternativa de mayor tamano de la misma familia |

Los datos de las variantes base y large no estan confirmados en la informacion disponible; se listan como referencia de categoria.

## Limitaciones y advertencias

- Es un modelo discriminativo: no genera texto ni responde preguntas; solo puntua pares consulta-documento.
- Las puntuaciones son comparables dentro de una misma consulta; los umbrales deben calibrarse con datos propios, como advierte el autor.
- Documentos largos comparten la ventana de 8192 tokens con la consulta; el troceado en fragmentos de aproximadamente 192 tokens es una recomendacion empirica del autor, no un valor garantizado.
- La lista concreta de idiomas soportados no esta disponible; el caracter multilingue se hereda del modelo base.
- Riesgo de sesgo y alucinacion: no se documentan evaluaciones de sesgo en la informacion disponible; al ser un reordenador, el riesgo principal es ordenar mal pasajes ambiguos o poco representados en el entrenamiento original.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el registro de cambios del autor.
- La conversion a FP16 puede introducir pequenas variaciones de puntuacion (maximo medido 0,0034); una pareja cruzo el umbral 0,05 en la muestra evaluada.
- Dependencia de oMLX y Apple Silicon: no es portable directamente a entornos CUDA sin reconvertir los pesos.
- El repo declara `torch_dtype: float32` en `config.json` pese a almacenar los tensores en FP16; conviene tenerlo en cuenta al integrar con otras herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YCF-AI/bge-reranker-v2-m3-fp16-MLX
- Modelo base: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Revision fijada del modelo base citada por el autor: https://huggingface.co/BAAI/bge-reranker-v2-m3/tree/953dc6f6f85a1b2dbfca4c34a2796e7dde08d41e
- Repositorio FlagEmbedding: https://github.com/FlagOpen/FlagEmbedding
- Preset de oMLX incluido en el repo: `omlx/model-entry.json` (dentro del repositorio de Hugging Face)
