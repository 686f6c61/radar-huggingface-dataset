# sbdhkfl/embed-minilm-tiny

## Resumen

Embed MiniLM Tiny es un modelo de embeddings de frases publicado por el usuario sbdhkfl en Hugging Face, obtenido mediante ajuste fino de `sentence-transformers/all-MiniLM-L6-v2` para búsqueda semántica en entornos de recursos limitados. Forma parte de la iniciativa Laptop AI Suite, una coleccion de 10 modelos diminutos entrenados en un portatil con Intel i7-1260P, 16 GB de RAM y sin GPU CUDA. Con 22.713.216 parametros y un tamano de repositorio de 0,1 GB, el modelo esta pensado para ejecutarse en CPU.

El modelo resuelve el problema de generar representaciones vectoriales densas para similitud entre frases y recuperacion semantica en escenarios donde no hay GPU disponible: prototipos, aplicaciones de escritorio, sistemas embebidos o pipelines de busqueda ligera. Su relevancia radica en que permite ejecutar recuperacion semantica en hardware muy modesto sin renunciar a la API estandar de sentence-transformers.

La arquitectura subyacente es BERT (la del modelo base MiniLM-L6-v2), por lo que hereda las caracteristicas de una arquitectura transformer encoder compacta. No obstante, no se dispone de informacion detallada sobre la longitud de contexto, los idiomas soportados ni los formatos de pesos mas alla de safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (derivado de sentence-transformers/all-MiniLM-L6-v2) |
| Parametros totales | 22.713.216 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (safetensors en precision completa) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | sentence-transformers |
| Pipeline | sentence-similarity |
| Tamano del repositorio | 0,1 GB |
| Modelo base | sentence-transformers/all-MiniLM-L6-v2 |
| Descargas | 0 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `sentence-transformers/all-MiniLM-L6-v2`, un transformer encoder compacto basado en MiniLM con arquitectura BERT. La tarea objetivo es la generacion de embeddings de frases normalizados para similitud semantica y busqueda. El entrenamiento se realizo con la funcion de perdida MultipleNegativesRankingLoss sobre 2.500 pares de entrenamiento (ancla/positivo) extraidos del dataset `sentence-transformers/all-nli`, en 60 pasos y con una perdida final de 0,2001. El proceso completo duro 138,1 segundos, lo que confirma que se trata de un ajuste ligero sobre el modelo base.

Segun la model card, la evaluacion reporto una precision top-1 de 1 sobre los indices [0, 1, 2, 3] en el conjunto de evaluacion, aunque no se detallan mas metricas. Los ejemplos de evaluacion publicados muestran puntuaciones de similitud coseno entre 0,489 y 0,680 para pares de consulta-pasaje como "reset my password" frente a "I forgot my login credentials" (0,6796). No se indica si hubo tecnicas adicionales como destilacion, cuantizacion durante entrenamiento o estrategias de negativizacion supervisada. Los codigos de entrenamiento y los generadores de datos se encuentran en el repositorio GitHub `laptop-ai-suite`.

## Capacidades

- Generacion de embeddings de frases y similitud semantica.
- Recuperacion semantica para busqueda sobre corpus pequenos y medianos.
- Ejecucion en CPU con baja huella de memoria gracias a sus 22,7 millones de parametros.
- Integracion directa con la libreria `sentence-transformers` mediante `SentenceTransformer.encode`.
- Soporte de normalizacion de embeddings (`normalize_embeddings=True`), lo que permite usar similitud coseno como producto escalar.
- Compatible con Text Embeddings Inference (tag `text-embeddings-inference`) y con endpoints compatibles.
- No se especifican capacidades de generacion de texto, razonamiento, tool calling, agentes, vision ni audio; el modelo es exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica en aplicaciones de escritorio: el modelo puede indexar y consultar un corpus de documentos en un portatil sin GPU, usando embeddings normalizados y similitud coseno sobre 22,7 millones de parametros, con latencia inferior al segundo en CPU modesta.
- Clasificacion de intenciones en chatbots ligeros: comparando la consulta del usuario con un patron de intenciones mediante embeddings precalculados, reduciendo la necesidad de un modelo generativo para decidir el enrutamiento.
- Recomendacion de articulos o faq: el modelo permite emparejar preguntas frecuentes con respuestas previamente indexadas, como ilustra el ejemplo "reset my password" frente a "I forgot my login credentials".
- Deduplicacion y agrupamiento de textos: la similitud semantica permite detectar tuits, tickets o entradas de blog duplicadas mediante umbrales de distancia coseno, con un coste computacional muy bajo.
- Filtrado de alertas en sistemas de monitorizacion: se pueden vectorizar alertas y compararlas con descripciones conocidas para reducir ruido antes de escalar a un operador humano.
- Generacion de caracteristicas para clasificadores clasicos: los embeddings sirven como entrada para modelos tabulares o de regresion (por ejemplo, predecir etiquetas sobre tickets de soporte) sin requerir GPU.
- Indexacion semantica en pipelines de CI con recursos limitados: al ser compatible con Text Embeddings Inference y tener un repositorio de 0,1 GB, puede desplegarse en contenedores pequenos para validar busquedas semanticas en pruebas automatizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento (perdida final 0,2001 en 60 pasos y 2.500 pares) y una exactitud top-1 de 1 sobre una evaluacion de 4 indices, sin detallar el conjunto de evaluacion ni comparaciones con modelos estandar como MTEB.

## Requisitos de hardware

- VRAM estimada para inferencia: uso exclusivo en CPU; en GPU no se requieren datos significativos, ya que el modelo tiene 22,7 millones de parametros y un repositorio de 0,1 GB.
- GPU recomendadas: no es necesario GPU; cualquier GPU consumer como RTX 3060 o superior puede ejecutarlo, pero el modelo esta disenado para CPU (etiqueta `cpu-friendly`).
- Cabe en cualquier GPU consumer y tambien en CPU con 16 GB de RAM, segun el hardware de entrenamiento reportado (Intel i7-1260P, 16 GB de RAM, sin CUDA).
- Opciones de despliegue: sentence-transformers en Python, Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints compatibles. No se menciona soporte explicito para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles. El entrenamiento completo duro 138,1 segundos, pero no se publican tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sbdhkfl/embed-minilm-tiny | 22.713.216 | no disponible | no disponible (solo evaluacion interna top-1=1 sobre 4 indices) | Apache 2.0 | Hugging Face, 0 descargas |
| sentence-transformers/all-MiniLM-L6-v2 | no disponible en la informacion proporcionada | no disponible | no disponible | Apache 2.0 (modelo base) | Hugging Face, ampliamente utilizado |
| Otros modelos de embeddings de la Laptop AI Suite | no disponibles | no disponible | no disponible | no disponible | Hugging Face / GitHub |

La comparativa con alternativas de la misma categoria no puede completarse con rigor: el unico punto de referencia claro es su modelo base, `all-MiniLM-L6-v2`, que tiene la misma arquitectura y licencia Apache 2.0, mientras que el resto de especificaciones de ambos modelos no estan disponibles en la informacion proporcionada. No se dispone de datos de benchmarks publicos para ninguno de los dos.

## Limitaciones y advertencias

- El ajuste se realizo con solo 2.500 pares de entrenamiento y 60 pasos, lo que sugiere un ajuste muy ligero; el rendimiento en dominios distintos a all-NLI no esta validado.
- La evaluacion reportada (precision top-1 de 1 sobre 4 indices) es una muestra muy pequena y no permite generalizar conclusiones de calidad.
- No se especifican los idiomas soportados; aunque el modelo base es mayoritariamente multilingue-ingles, no hay confirmacion para espanol u otros idiomas.
- Riesgo de sesgo y alucinacion: no aplica directamente al ser un modelo de embeddings, pero la similitud semantica puede producir falsos positivos en recuperacion, especialmente con consultas fuera de dominio.
- La licencia Apache 2.0 permite uso comercial con atribucion, pero el modelo hereda las condiciones del modelo base y del dataset all-NLI, cuyas licencias concretas no se detallan en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes, creado y actualizado el mismo dia, por lo que no existe evidencia de uso en produccion ni de validacion por la comunidad.
- La longitud de contexto no esta disponible, lo que impide planificar documentos largos sin consultar previamente la model card de `all-MiniLM-L6-v2`.
- No se dispone de soporte documentado para cuantizacion GGUF ni para despliegue en llama.cpp u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sbdhkfl/embed-minilm-tiny
- Repositorio GitHub de la suite: https://github.com/sbdhkfl/laptop-ai-suite
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/sentence-transformers/all-nli
