# nikolai-bratanov/Qwen3-Embedding-8B-oQ8e

## Resumen

Qwen3-Embedding-8B-oQ8e es una cuantización de 8 bits en formato MLX del modelo de embeddings Qwen3-Embedding-8B, desarrollado originalmente por el equipo Qwen de Alibaba Cloud y adaptado por el usuario nikolai-bratanov para su uso con oMLX sobre Apple Silicon. El modelo resuelve la tarea de generación de embeddings de texto (feature-extraction y similitud semántica) y su relevancia radica en que reduce el peso del checkpoint de unos 15 GB en BF16 a aproximadamente 8 GB, manteniendo una fidelidad de representación muy alta respecto al modelo original.

La arquitectura subyacente es un transformer denso de Qwen3 con 7.567.295.488 parámetros, adaptado como modelo de embeddings con pooling del último token y normalización L2. Es un modelo instruction-aware: las consultas se embeben con una instrucción de tarea y los documentos como texto plano. Esta versión concreta no modifica las capacidades del modelo, solo el formato y la precisión de los pesos.

El interés práctico está en poder servir un modelo de embeddings de 8B en hardware Apple Silicon con un consumo de memoria contenido y una API compatible con OpenAI a través de oMLX, lo que facilita su integración en pipelines de recuperación (RAG) locales. La licencia es Apache-2.0, igual que el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) adaptado a embeddings, con pooling de último token y normalización L2 |
| Parametros totales | 7.567.295.488 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8 bits afín (group size 64), pesos calibrados con importance matrix; norma en BF16; token embedding en 8 bits |
| Idiomas soportados | no disponible en la informacion proporcionada (la model card remite a la del modelo original) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en layout MLX (librería mlx), con archivos de sentence-transformers (`modules.json`, `1_Pooling/config.json`) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Qwen3 con 7.567.295.488 parámetros, reconvertido a modelo de embeddings mediante pooling del último token seguido de normalización L2. La model card de esta cuantización no detalla la composición del dataset de entrenamiento ni si hubo etapas de RLHF o DPO; esa información corresponde al modelo original Qwen3-Embedding-8B y no se incluye aquí.

La innovación técnica de esta versión es el proceso de cuantización oQe de oMLX 0.8.5: pesos afines de 8 bits con group size 64, calibrados con una importance matrix obtenida de 128 muestras de 512 tokens del conjunto `oqe_code_multilingual` de oMLX, que cubre las 252 capas de proyección. Además, se aplicó un refinamiento de código por capa que redujo el error de cuantización ponderado un 7,9%. Los tensores se renombraron al layout MLX y se activó `tie_word_embeddings`, ya que el checkpoint original no incluye `lm_head`. El tokenizador, los archivos de sentence-transformers y la licencia se copiaron sin cambios.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica y recuperación de información.
- Similitud semántica entre frases (sentence-similarity) mediante coseno sobre embeddings normalizados.
- Embeddings instruction-aware: las consultas se formatean como `Instruct: {task}\nQuery:{query}` y los documentos como texto plano.
- Soporte multilingüe y de código según el modelo base (la model card de esta cuantización no enumera idiomas y remite a la original).
- Integración con servidores compatibles con la API de OpenAI (`/v1/embeddings`) a través de oMLX.
- Compatibilidad con metadatos de sentence-transformers para cargadores que lean `modules.json` y `1_Pooling/config.json`.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso; su función es exclusivamente la extracción de características y embeddings.

## Casos de uso

- Búsqueda semántica local en Apple Silicon: indexar un corpus de documentos y embeber consultas con la instrucción de tarea adecuada, sirviendo el modelo vía oMLX con unos 8 GB de memoria en lugar de 15 GB en BF16.
- Recuperación aumentada por generación (RAG) en equipos de desarrollo: usar los embeddings para recuperar pasajes relevantes antes de pasarlos a un LLM generativo, con la ventaja de que la cuantización mantiene una fidelidad de coseno de 0,9997 respecto a BF16.
- Deduplicación y clustering de documentos: calcular similitudes por coseno entre embeddings normalizados para agrupar textos semánticamente próximos.
- Búsqueda de código: el conjunto de calibración incluye muestras de código multilingüe y el modelo base está orientado a tareas de recuperación, lo que permite embeber fragmentos de código y consultas en lenguaje natural.
- Sistemas de recomendación de contenido: embeber ítems y perfiles de usuario para calcular afinidades semánticas en tiempo de consulta.
- Evaluación de calidad de traducciones o paráfrasis: comparar embeddings de textos origen y destino para medir proximidad semántica.
- Prototipado de motores de búsqueda internos: desplegar un endpoint compatible con OpenAI en local para pruebas sin depender de servicios en la nube.

## Benchmarks y rendimiento

La model card incluye una prueba de fidelidad de representación frente a los mismos pesos en BF16 sobre 24 pares fijos de consulta/documento en inglés, ruso y código, con la instrucción de consulta original, pooling de último token y normalización L2. No es una ejecución de MTEB.

| Metrica | oQ8e |
|---|---:|
| Top-1 retrieval | 1.000 |
| Recall@5 | 1.000 |
| MRR | 1.000 |
| Coseno medio frente a BF16 | 0.99981 |
| Coseno mínimo frente a BF16 | 0.99971 |
| RMSE de similitud frente a BF16 | 0.00117 |

Como referencia, el modelo BF16 servido en FP16 (comportamiento por defecto de oMLX para Qwen3-Embedding sin cuantizar) se desvía del BF16 con un coseno medio de 0.99989 y un RMSE de 0.00122, valores del mismo orden que los de esta cuantización. No se han publicado resultados de benchmarks estándar (MTEB u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 8 GB para los pesos en 8 bits, frente a unos 15 GB en BF16.
- Hardware objetivo: Apple Silicon (MLX); la model card está orientada a oMLX y no menciona GPUs NVIDIA.
- GPU consumer: no aplica directamente, ya que el formato es MLX; en equipos Apple con memoria unificada suficiente (16 GB o más) debería caber con margen para el contexto y el runtime.
- Opciones de despliegue: oMLX (dashboard o directorio de modelos), con endpoint compatible con OpenAI; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-Embedding-8B-oQ8e | 7.567.295.488 | no disponible | MLX 8 bits | Apache-2.0 | Cuantización comunitaria, no oficial de Qwen |
| Qwen/Qwen3-Embedding-8B (BF16) | 7.567.295.488 | no disponible | safetensors BF16 | Apache-2.0 | Modelo original; ~15 GB |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | Apache-2.0 | No se dispone de datos en la información proporcionada |

No se dispone de información sobre alternativas de otros fabricantes (por ejemplo, modelos de embeddings de otros tamaños) en la documentación proporcionada, por lo que la comparativa se limita al modelo base y a esta cuantización.

## Limitaciones y advertencias

- Es una cuantización comunitaria: no es un lanzamiento oficial de Qwen y no está afiliada ni respaldada por el equipo Qwen ni por Alibaba Cloud.
- La evaluación presentada es una prueba de humo de fidelidad de representación sobre 24 pares, no una evaluación MTEB; el rendimiento en tareas reales puede diferir.
- La model card no detalla sesgos conocidos, riesgos de alucinación (no aplica generación de texto) ni limitaciones de idioma o contexto; esa información debe consultarse en la model card del modelo original.
- El formato MLX limita el despliegue a entornos Apple Silicon y a oMLX; no es directamente utilizable en stacks CUDA o en servidores x86 convencionales.
- Aunque la licencia es Apache-2.0 y permite uso comercial, conviene revisar el archivo `NOTICE` para conocer los cambios exactos respecto al checkpoint original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria adicional.
- La fecha de creación indicada (2026-12-08) es futura respecto a la información habitual de Hugging Face; conviene verificar la integridad del repositorio antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nikolai-bratanov/Qwen3-Embedding-8B-oQ8e
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-8B
- oMLX: https://github.com/jundot/omlx
- Archivo NOTICE del repositorio: https://huggingface.co/nikolai-bratanov/Qwen3-Embedding-8B-oQ8e/blob/main/NOTICE
- Archivo EVALUATION.json: https://huggingface.co/nikolai-bratanov/Qwen3-Embedding-8B-oQ8e/blob/main/EVALUATION.json
- Licencia: https://huggingface.co/nikolai-bratanov/Qwen3-Embedding-8B-oQ8e/blob/main/LICENSE
