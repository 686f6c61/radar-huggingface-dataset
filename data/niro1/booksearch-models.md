# niro1/booksearch-models

## Resumen

`niro1/booksearch-models` es un repositorio de conversiones a GGUF de tres modelos de recuperación de información (embeddings y reranking) en chino, empaquetados para su uso con llama.cpp. No se trata de un modelo entrenado por el autor, sino de una distribución de pesos cuantizados de modelos existentes: BAAI/bge-base-zh-v1.5, Qwen/Qwen3-Embedding-4B y Qwen/Qwen3-Reranker-0.6B. El repositorio lo publica el usuario niro1 como parte de "书库搜索" (Booksearch), una aplicación de escritorio offline para búsqueda semántica sobre libros en formato ODT almacenados localmente.

El propósito es práctico: la aplicación descarga estos tres ficheros en la primera configuración y los usa en dos modos de búsqueda. El modo rápido emplea bge-base-zh-v1.5 en F16 (unos 204 MB) como modelo de embeddings; el modo preciso emplea Qwen3-Embedding-4B en Q8_0 (unos 4,28 GB) para generar representaciones y Qwen3-Reranker-0.6B en Q8_0 (unos 639 MB) para reordenar los candidatos recuperados. El repositorio ocupa 5,1 GB en total e incluye sumas SHA-256 para verificar la integridad de cada descarga.

La relevancia de esta ficha es acotada: no aporta innovación arquitectónica ni entrenamiento nuevo, sino una receta de conversión reproducible y verificada para llevar modelos de embeddings chinos a GGUF, con metadatos correctos para que llama.cpp sepa extraer el vector ([CLS] en bge, último token en Qwen3) y aplicar las plantillas de instrucción adecuadas. Es útil para quien quiera replicar un pipeline de búsqueda semántica local en chino sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (bge-base-zh-v1.5) y decoder-only (Qwen3-Embedding-4B, Qwen3-Reranker-0.6B) |
| Parametros totales | 101.677.056 (dato de safetensors del repo; corresponde al modelo bge-base-zh-v1.5) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | F16 (bge-base-zh-v1.5), Q8_0 (Qwen3-Embedding-4B y Qwen3-Reranker-0.6B); tensores 1D y sesgos en F32 |
| Idiomas soportados | zh |
| Licencia | MIT (bge-base-zh-v1.5) y Apache-2.0 (Qwen3-Embedding-4B, Qwen3-Reranker-0.6B); el repo declara "mit-and-apache-2.0" |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El repositorio no entrena ni ajusta ningún modelo: solo convierte pesos `.safetensors` a GGUF mediante un script propio del autor de la aplicación, sin leer ficheros `.bin`. Las matrices de pesos bidimensionales se guardan en F16 para bge-base-zh-v1.5 y en Q8_0 para los dos modelos Qwen3; los tensores unidimensionales y los sesgos se mantienen en F32, siguiendo la convención del conversor oficial de llama.cpp. Los metadatos y nombres de pesos se ajustan al formato que espera llama.cpp.

Los tres modelos base tienen naturalezas distintas. bge-base-zh-v1.5 es un encoder tipo BERT de unos 102 millones de parámetros, orientado a embeddings de frases en chino con extracción del vector [CLS] y normalización posterior; la consulta debe prefijarse con la instrucción "为这个句子生成表示以用于检索相关文章：" mientras que los pasajes no llevan prefijo. Qwen3-Embedding-4B es un modelo decoder-only de 4B parámetros que genera embeddings tomando el último token y normalizando; la consulta se formatea como `Instruct: <tarea>\nQuery:<consulta>`. Qwen3-Reranker-0.6B se convierte como un modelo de lenguaje Qwen3 convencional (no en el formato rerank nativo de llama.cpp): la relevancia se calcula a partir de los logits del siguiente token para `yes` y `no`, usando su diferencia o la probabilidad softmax de `yes`. El autor indica que los dos modelos de embeddings se validaron comparando los vectores generados con los del modelo original.

## Capacidades

- Generación de embeddings de texto en chino para búsqueda semántica y recuperación densa (bge-base-zh-v1.5 y Qwen3-Embedding-4B).
- Reranking de pares consulta-pasaje mediante puntuación de relevancia basada en logits (Qwen3-Reranker-0.6B).
- Soporte de instrucciones de tarea en las consultas (Qwen3-Embedding-4B acepta un prefijo `Instruct:`).
- Ejecución local y offline mediante llama.cpp, sin dependencia de API externa.
- Verificación de integridad de descarga mediante SHA-256 y tamaño de fichero.
- No soporta tool calling, agentes, visión ni audio: son modelos de recuperación, no asistentes generales.
- Capacidad multilingüe limitada: el repositorio declara únicamente `zh`.

## Casos de uso

- Búsqueda semántica en una biblioteca local de libros ODT en chino: la aplicación indexa pasajes con bge-base-zh-v1.5 (modo rápido) o Qwen3-Embedding-4B (modo preciso) y recupera los más similares a la consulta del usuario, todo sin conexión.
- Reordenación de resultados en dos etapas: tras la recuperación densa, Qwen3-Reranker-0.6B puntúa cada par consulta-pasaje y reordena, mejorando la precisión en consultas ambiguas o largas.
- Despliegue en escritorio con recursos limitados: bge-base-zh-v1.5 en F16 (204 MB) permite indexar y buscar en equipos sin GPU dedicada usando llama.cpp en CPU.
- Pipeline de recuperación aumentada (RAG) sobre documentación interna en chino: los embeddings alimentan un índice vectorial y el reranker filtra los fragmentos antes de pasarlos a un LLM.
- Evaluación comparativa de recuperadores en chino: al estar los tres modelos en un mismo formato GGUF, se pueden intercambiar en el mismo pipeline para medir calidad y latencia.
- Archivado reproducible: las sumas SHA-256 y las referencias a commits concretos de los modelos originales permiten reconstruir el entorno exacto de la aplicación en el futuro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2 GB para bge-base-zh-v1.5 F16, 4,3 GB para Qwen3-Embedding-4B Q8_0 y 0,64 GB para Qwen3-Reranker-0.6B Q8_0 (tamaños de fichero; el consumo real en memoria añade overhead del runtime).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para el modo preciso completo; para el modo rápido basta CPU.
- Cabe en GPU de consumo: sí; el modo rápido funciona en CPU y el modo preciso encaja en tarjetas tipo RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores.
- Opciones de despliegue: llama.cpp (formato nativo del repo), y por extensión servidores compatibles con GGUF como llama-server u Ollama si aceptan los metadatos de embedding.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Formato |
|---|---|---|---|---|---|
| bge-base-zh-v1.5 (incluido) | ~102 M | no disponible | zh | MIT | GGUF F16 |
| Qwen3-Embedding-4B (incluido) | 4B | no disponible | multilingue (repo declara zh) | Apache-2.0 | GGUF Q8_0 |
| Qwen3-Reranker-0.6B (incluido) | 0,6B | no disponible | multilingue (repo declara zh) | Apache-2.0 | GGUF Q8_0 |

No se dispone de datos de rendimiento comparado en la informacion proporcionada; la comparativa se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- El repositorio no es un modelo entrenado: es una conversión de terceros; la calidad depende enteramente de los modelos originales.
- Solo declara soporte de chino (`zh`); el rendimiento en castellano u otros idiomas no está garantizado.
- Los embeddings de Qwen3-Embedding-4B en Q8_0 pueden diferir ligeramente de los del modelo original en FP16/BF16; el autor solo indica que verificó los vectores, sin publicar métricas de desviación.
- El reranker se convierte como modelo de lenguaje, no en formato rerank nativo de llama.cpp, lo que exige implementar manualmente la lógica de logits `yes`/`no` y la plantilla de prompt.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de recuperaciones irrelevantes si se omiten los prefijos de instrucción o la normalización.
- Licencias mixtas: MIT para bge y Apache-2.0 para los Qwen3; el uso comercial exige respetar cada licencia por separado y conservar avisos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria independiente.
- El tamaño del repo (5,1 GB) y la necesidad de verificar SHA-256 añaden complejidad al despliegue automatizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/niro1/booksearch-models
- Modelo base bge: https://huggingface.co/BAAI/bge-base-zh-v1.5
- Modelo base Qwen3-Embedding-4B: https://huggingface.co/Qwen/Qwen3-Embedding-4B
- Modelo base Qwen3-Reranker-0.6B: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
