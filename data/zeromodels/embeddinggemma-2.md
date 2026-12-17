# zeromodels/embeddinggemma-2

## Resumen

`zeromodels/embeddinggemma-2` es una conversión a Keras 3 del checkpoint `google/embeddinggemma-2`, publicada por el usuario `zeromodels` dentro del proyecto ZeroModels. No es un modelo nuevo ni un reentrenamiento: reproduce la receta de embeddings del modelo original (backbone `embedding_gemma2`, pooling por media, normalización L2 y similitud coseno) en un formato ejecutable con Keras 3 y la librería `zeromodels.sentence_transformers`. El resultado son vectores de 768 dimensiones pensados para tareas de similitud de frases y recuperación de información.

La relevancia de esta ficha es acotada: se trata de una conversión de terceros con 0 descargas y 0 likes en el momento de la consulta, con licencia Apache 2.0 heredada y un tamaño de repositorio de 0,6 GB. Su interés práctico está en poder ejecutar el encoder de texto de EmbeddingGemma 2 sin depender de la pila de Sentence Transformers original, usando Keras 3 con backend Torch.

Un punto crítico: la conversión es **solo de texto**. El modelo original de Google también genera embeddings de imagen, vídeo y audio; aquí únicamente se incluye el codificador de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone `embedding_gemma2` (familia Gemma 4, encoder tipo transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible (pesos cargados en bfloat16; se admite `load_dtype="float32"`) |
| Idiomas soportados | Multilingue (etiqueta `multilingual` en la model card; listado de idiomas no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos Keras 3 (repo de 0,6 GB); no se distribuye GGUF ni safetensors estándar |
| Dimension de embedding | 768 |
| Pooling | Mean |
| Normalizacion | L2 (embeddings unitarios) |
| Funcion de scoring | Similitud coseno |
| Proyeccion densa | Ninguna |
| Checkpoint original | `google/embeddinggemma-2`, revision `f9972ac22e696a105c482202646979e33e4b5a1e` |
| Libreria | `zeromodels` (Keras 3) |

## Arquitectura y entrenamiento

La ficha describe una conversión, no un entrenamiento. El backbone es `embedding_gemma2`, que la model card asocia a la familia Gemma 4; el pipeline es el de un encoder de frases: tokenización, paso por el transformer, pooling por media sobre la secuencia y normalización L2 para producir vectores de 768 dimensiones. No hay capa densa de proyección intermedia, a diferencia de la variante `embeddinggemma-300m` del mismo proyecto, que sí incluye Dense.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo original empleó RLHF, DPO u otras técnicas de ajuste. La model card remite explícitamente a la ficha de `google/embeddinggemma-2` para los detalles de entrenamiento y uso previsto. La conversión, según el autor, "preserva la receta de embeddings del modelo fuente; no introduce una nueva ejecución de entrenamiento". La paridad de embeddings se verificó únicamente con el backend Torch de Keras; no se reclama paridad en otros backends.

Una innovación operativa destacable es el uso de **prefijos de tarea** obligatorios: el modelo espera que cada texto vaya precedido por una cadena como `task: sentence similarity | query: ` o `task: search result | query: `, y para documentos `title: none | text: `. La función `encode()` no añade estos prefijos automáticamente, por lo que el integrador debe gestionarlos.

## Capacidades

- Generación de embeddings de texto de 768 dimensiones con normalización L2 y scoring por similitud coseno.
- Recuperación de información y búsqueda documental mediante prefijos de tarea específicos (`task: search result`).
- Question answering sobre corpus: prefijo `task: question answering` para consultas y `title: none | text: ` para documentos.
- Fact checking y verificación de afirmaciones contra fuentes (`task: fact checking`).
- Búsqueda de código (`task: code retrieval`).
- Clasificación de textos y clustering por similitud (`task: classification`, `task: clustering`).
- Similitud de frases y paráfrasis (`task: sentence similarity`).
- Soporte multilingüe según la etiqueta de la model card, aunque sin listado explícito de idiomas.
- Ventana de entrada de hasta 8192 tokens, útil para documentos largos.
- **No soporta** generación de texto, razonamiento, tool calling, function calling, agentes ni modo thinking: es exclusivamente un modelo de embeddings.
- **No soporta** visión, vídeo ni audio en esta conversión, pese a que el modelo original sí lo hace.

## Casos de uso

- **Búsqueda semántica sobre documentación interna**: indexar los documentos con el prefijo `title: <titulo> | text: <contenido>` y consultar con `task: search result | query: <pregunta>`; la ventana de 8192 tokens permite indexar fragmentos largos sin trocear en exceso.
- **RAG (generación aumentada por recuperación)**: usar el modelo como recuperador en un pipeline RAG, almacenando los vectores de 768 dimensiones en una base vectorial (FAISS, Qdrant, pgvector) y recuperando los k vecinos más cercanos por similitud coseno antes de pasar el contexto a un LLM generador.
- **Deduplicación y clustering de corpus**: agrupar noticias, tickets de soporte o reseñas por similitud usando el prefijo `task: clustering`; los embeddings ya normalizados permiten umbrales de coseno directos sin reescalado.
- **Detección de paráfrasis y plagio**: comparar pares de frases con `task: sentence similarity` para alimentar un clasificador binario de duplicados o un sistema de control de originalidad.
- **Búsqueda de código en repositorios**: indexar funciones y ficheros con `task: code retrieval` para construir un buscador semántico de código o un asistente que localice implementaciones relevantes antes de sugerir cambios.
- **Verificación de afirmaciones en pipelines editoriales**: con `task: fact checking`, contrastar afirmaciones de un borrador contra un corpus de fuentes y marcar las que no tienen respaldo documental.
- **Moderación y enrutado de peticiones**: clasificar consultas entrantes por temática (`task: classification`) para dirigirlas al departamento o al modelo adecuado.
- **Ejecución sin la pila de Sentence Transformers**: al ser una conversión a Keras 3, permite integrar el encoder en entornos donde ya se usa Keras con backend Torch, evitando dependencias adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta conversión no incluye métricas de MTEB ni de ningún otro conjunto de evaluación; únicamente menciona que se comprobó la paridad de embeddings respecto al checkpoint original en el backend Torch, sin cifras asociadas.

## Requisitos de hardware

- **VRAM estimada**: el repositorio ocupa 0,6 GB, por lo que los pesos en bfloat16 rondan esa cifra; en float32 serían aproximadamente el doble (en torno a 1,2 GB). El consumo real de VRAM depende del tamaño de lote y de la longitud de las secuencias, que pueden llegar a 8192 tokens.
- **GPU recomendadas**: cualquier GPU con soporte nativo de bfloat16 (Ampere en adelante: A100, H100, RTX 3090, RTX 4090) es la opción natural. En GPUs sin bfloat16 nativo, o en CPU, debe pasarse `load_dtype="float32"`.
- **Consumer GPU**: sí, cabe holgadamente en GPUs de consumo con 8 GB o más de VRAM, e incluso en equipos con menos memoria si se limita el tamaño de lote.
- **Precisión**: cargar en bfloat16 (precisión de los pesos originales). **No usar float16**: la model card advierte de que las activaciones desbordan.
- **Opciones de despliegue**: la librería `zeromodels` con Keras 3 (backend Torch verificado). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no distribuirse en GGUF no hay ruta directa a llama.cpp.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Licencia | Notas |
|---|---|---|---|---|---|
| `zeromodels/embeddinggemma-2` | no disponible | 8192 | 768 | Apache 2.0 | Conversión Keras 3, solo texto, 0 descargas |
| `zeromodels/embeddinggemma-300m` | ~300M (según nombre) | no disponible | no disponible | Apache 2.0 | Variante del mismo proyecto con Dense + normalize |
| `google/embeddinggemma-2` | no disponible | 8192 | 768 | Apache 2.0 | Checkpoint original; soporta texto, imagen, vídeo y audio |
| `zeromodels/all-mpnet-base-v2` | no disponible | no disponible | no disponible | Apache 2.0 | Conversión MPNet del mismo proyecto, mean + normalize |

La comparación relevante es frente al checkpoint original de Google: misma receta de embeddings y misma dimensión, pero la conversión pierde las modalidades de imagen, vídeo y audio y no aporta métricas propias de rendimiento. Frente a `embeddinggemma-300m` del mismo proyecto, la diferencia está en el backbone (Gemma 4 frente a Gemma 3) y en que esta variante no incluye capa Dense.

## Limitaciones y advertencias

- **Solo texto**: no genera embeddings de imagen, vídeo ni audio, a diferencia del modelo original de Google.
- **Prefijos obligatorios**: el modelo espera un prefijo de tarea en cada texto y `encode()` no lo añade; omitirlo degrada la calidad de los embeddings sin aviso.
- **Precisión**: no usar float16 por desbordamiento de activaciones; en CPU o GPUs sin bfloat16 nativo hay que forzar float32.
- **Paridad no garantizada**: la paridad de embeddings solo se verificó en el backend Torch de Keras; no se reclama en otros backends.
- **Tokenizer acoplado**: debe usarse el tokenizer del mismo repositorio, que trunca a 8192 tokens.
- **Riesgo de alucinación**: no aplica en el sentido generativo, pero sí existe riesgo de recuperaciones erróneas si los prefijos o el truncado se gestionan mal.
- **Sesgos**: no se documentan sesgos conocidos en la información disponible; al heredar el comportamiento del modelo original, los sesgos de este se trasladan.
- **Licencia**: Apache 2.0, permisiva para uso comercial, pero conviene verificar las condiciones del checkpoint original de Google antes de desplegar en producción.
- **Madurez**: 0 descargas y 0 likes, creado y actualizado el mismo día (17 de diciembre de 2026); es una conversión reciente sin validación comunitaria.
- **Sin benchmarks**: no hay métricas publicadas que permitan estimar su calidad frente a alternativas.
- **Soporte de idiomas**: la etiqueta indica multilingüe, pero no se detalla la lista de idiomas ni su cobertura real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zeromodels/embeddinggemma-2
- Checkpoint original: https://huggingface.co/google/embeddinggemma-2
- Revisión del checkpoint original: https://huggingface.co/google/embeddinggemma-2/tree/f9972ac22e696a105c482202646979e33e4b5a1e
- Repositorio ZeroModels: https://github.com/IMvision12/ZeroModels
- Documentación de Sentence Transformers en ZeroModels: https://imvision12.github.io/ZeroModels/sentence_transformer/
- Variante `embeddinggemma-300m`: https://huggingface.co/zeromodels/embeddinggemma-300m
