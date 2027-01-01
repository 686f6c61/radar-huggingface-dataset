# omeryildizce/Necosy-Bilge-Embed-MLX

## Resumen

Necosy-Bilge-Embed-MLX es una conversión independiente al formato MLX del modelo de embeddings BILGEM-AI/Bilge-embedding-1B, desarrollada por el usuario omeryildizce. Se trata de un modelo de codificación de frases para la tarea de similitud semántica (sentence-similarity), orientado a búsqueda semántica sobre documentos en turco e inglés, con una dimensión de vector de 2048. Su desarrollador no tiene relación con TÜBİTAK ni con BİLGEM, y la model card aclara que esta versión no es un producto oficial de dichas instituciones.

El modelo resuelve el problema de recuperar fragmentos de documentos que no contienen literalmente las palabras de la consulta: por ejemplo, ante una pregunta del tipo "cuánto va a subir el alquiler", localiza el fragmento donde se menciona la tasa de variación según el IPC (TÜFE). Incluye dos pesos cuantizados en formato safetensors, a 4 bits (713,42 MB) y 8 bits (1347,41 MB), y el repositorio ocupa 2,1 GB en total. La librería de referencia es MLX, por lo que la ejecución está pensada para hardware Apple Silicon con Metal.

Su relevancia actual radica en que permite ejecutar búsqueda semántica completamente en local y sin conexión en un Mac, sin enviar documentos a un servidor, con una licencia comunitaria específica (bilge-community-1.0) y soporte declarado para los idiomas turco e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformador codificador de embeddings), conversión MLX con custom_code |
| Parametros totales | 1B (según el modelo base Bilge-embedding-1B) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (4bit) y 8 bits (8bit) en formato MLX |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (licencia "other", enlace: https://bilge.gov.tr/license) |
| Formato de pesos | safetensors (MLX); dimension del vector de embedding: 2048 |

## Arquitectura y entrenamiento

No se detallan en la información disponible los datos de entrenamiento del modelo base Bilge-embedding-1B (número de tokens, composición del dataset ni si hubo RLHF/DPO o fases de ajuste contrastivo). Lo que sí consta es que la arquitectura declarada en las etiquetas es de tipo Llama, con código personalizado para la conversión a MLX, y que el modelo se usa como codificador de frases que produce vectores de 2048 dimensiones para cada consulta y para cada pasaje.

La innovación destacable de esta versión concreta no está en la arquitectura, sino en la conversión independiente a MLX con cuantización a 4 y 8 bits para ejecución en Apple Silicon. La model card indica que el modelo no abre PDFs ni localiza números de página por sí mismo: el pipeline requiere trocear el documento en fragmentos (en sus pruebas, hasta 500 caracteres y dos frases), codificar cada fragmento, comparar la consulta contra los vectores y combinar la búsqueda léxica y vectorial mediante RRF (Reciprocal Rank Fusion). En las pruebas descritas, el ejemplo de codificación añade automáticamente la instrucción y el prefijo de consulta (en turco, "Sorgu:") a la pregunta por medio del script de ejemplo.

## Capacidades

- Generación de embeddings de frases para similitud semántica y recuperación de información, con vectores de 2048 dimensiones.
- Búsqueda semántica en documentos turcos (y en menor medida ingleses), incluyendo consultas que no coinciden literalmente con el texto del pasaje.
- Codificación en local y sin conexión en hardware Apple Silicon mediante MLX.
- Operación como parte de pipelines híbridos: la model card documenta la combinación de búsqueda léxica y vectorial con RRF.
- No es un modelo generativo: no redacta respuestas, no resume y no razona en múltiples pasos por sí solo.
- No procesa imágenes ni audio: los documentos escaneados requieren un paso previo de OCR.
- Soporte de tool calling / function calling: no disponible como capacidad del modelo (no es una capacidad declarada para un modelo de embeddings).
- Capacidad multilingüe limitada a los idiomas declarados: turco e inglés.

## Casos de uso

- Búsqueda semántica de cláusulas contractuales: el modelo encuentra el pasaje sobre la cláusula de subida del alquiler aunque la consulta use otras palabras; se usaría troceando el contrato en fragmentos de hasta ~500 caracteres, codificándolos y comparando el vector de la pregunta con 2048 dimensiones.
- Búsqueda local y privada en Mac para documentos sensibles: al ejecutarse completamente offline con MLX, permite indexar contratos, expedientes o normativa sin subir los ficheros a un servidor.
- Atención al cliente orientada a recuperación (RAG sin generación): localizar de forma fiable el párrafo relevante de la base de conocimiento antes de pasarlo a un modelo generativo, combinando ranking léxico y vectorial con RRF.
- Indexación de corpus bilingües turco-inglés: soporta los dos idiomas declarados, útil para organizaciones con documentación mixta en ambos idiomas.
- Sistemas de preguntas frecuentes y buscadores internos: comparar la consulta del usuario contra preguntas y respuestas indexadas y ordenar los fragmentos más cercanos por página y nombre de documento.
- Clasificación por similitud de textos: usar los vectores de 2048 dimensiones para agrupar noticias, incidencias o tickets por temática mediante vecinos más cercanos.
- Recuperación en entornos con recursos limitados: la variante de 4 bits ocupa 713,42 MB de pesos, apropiada para portátiles Apple Silicon con memoria unificada modesta.

## Benchmarks y rendimiento

La model card publica resultados de recuperación sobre un corpus de evaluación propio ("Bulgu"): 30 documentos ficticios de 180 páginas, con 200 preguntas (160 con respuesta presente en los documentos y 40 sin respuesta, para medir falsos positivos). Textos troceados a un máximo de 500 caracteres y dos frases, con fusión léxica y vectorial mediante RRF.

Conjunto de validación (200 preguntas):

| Version | Primer puesto | Top 5 | MRR | False match |
|---|---:|---:|---:|---:|
| Q4_K_M | 116/160 | 145/160 | 0,7906 | 6/40 |
| Q5_K_M | 115/160 | 145/160 | 0,7905 | 6/40 |
| Q6_K | 114/160 | 143/160 | 0,7842 | 5/40 |
| Q8_0 | 113/160 | 143/160 | 0,7799 | 5/40 |
| MLX 4bit | 110/160 | 143/160 | 0,7687 | 5/40 |
| MLX 8bit | 113/160 | 143/160 | 0,7793 | 5/40 |

Conjunto de desarrollo (300 preguntas, con 240 con respuesta y 60 sin respuesta):

| Version | Primer puesto | Top 5 | MRR | False match |
|---|---:|---:|---:|---:|
| Q4_K_M | 168/240 | 220/240 | 0,7853 | 2/60 |
| Q5_K_M | 163/240 | 219/240 | 0,7687 | 1/60 |
| Q6_K | 167/240 | 218/240 | 0,7811 | 1/60 |
| Q8_0 | 164/240 | 218/240 | 0,7738 | 1/60 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MTEB, etc.); los datos anteriores son evaluaciones de recuperación propias del autor.

## Requisitos de hardware

- Tamaño de pesos: 713,42 MB para la versión de 4 bits y 1347,41 MB para la de 8 bits. La model card advierte que el tamaño del fichero no es igual a la memoria necesaria en ejecución.
- Hardware objetivo: Apple Silicon con acceso a Metal; los ejemplos están probados en un Mac con Python 3.12 y MLX 0.33.0.
- Cabe en GPU de consumo: en el contexto declarado, se ejecuta en Apple Silicon de gama de portátil; no hay datos de ejecución sobre GPUs NVIDIA o AMD.
- Opciones de despliegue: la variante MLX requiere la librería `mlx` y `tokenizers`, junto con los ficheros `config.json`, `tokenizer.json` y los scripts de la carpeta `examples`. No se mencionan otros runtimes (vLLM, llama.cpp, Ollama, TGI) para esta conversión.
- Latencia y throughput: no disponibles.
- La model card señala que para documentos escaneados con errores de OCR la versión de 8 bits produce valores más cercanos al modelo original que la de 4 bits.

## Comparativa con modelos similares

Los únicos comparables disponibles en la información son las otras cuantizaciones del mismo modelo, evaluadas por el autor:

| Version | Formato | Tamano | Primer puesto (val.) | Top 5 | MRR | False match |
|---|---|---:|---:|---:|---:|---:|
| Q4_K_M | GGUF | No disponible | 116/160 | 145/160 | 0,7906 | 6/40 |
| Q5_K_M | GGUF | No disponible | 115/160 | 145/160 | 0,7905 | 6/40 |
| Q6_K | GGUF | No disponible | 114/160 | 143/160 | 0,7842 | 5/40 |
| Q8_0 | GGUF | No disponible | 113/160 | 143/160 | 0,7799 | 5/40 |
| MLX 4bit | MLX safetensors | 713,42 MB | 110/160 | 143/160 | 0,7687 | 5/40 |
| MLX 8bit | MLX safetensors | 1347,41 MB | 113/160 | 143/160 | 0,7793 | 5/40 |

No se dispone de comparativas con modelos de embeddings de terceros (parametros, contexto, rendimiento y licencia) en la información proporcionada. El modelo base es BILGEM-AI/Bilge-embedding-1B, del que esta ficha solo conoce la relación de cuantización.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la documentación; al ser una cuantización de un modelo entrenado para turco e inglés, su comportamiento fuera de esos idiomas no está evaluado.
- Riesgo de alucinación: el modelo no genera texto, pero puede devolver coincidencias incorrectas cuando la respuesta no está en el documento; en la prueba de validación con MLX 4 bits se produjeron 5 falsos positivos sobre 40 preguntas sin respuesta.
- Validación en dominio restringido: las métricas provienen de 30 documentos ficticios en turco; el propio autor advierte de que los resultados pueden variar con documentos reales y recomienda verificar números y fechas en la página de origen.
- Dependencia de OCR: no procesa documentos escaneados por sí mismo; requiere un paso previo de reconocimiento de texto, cuyos errores penalizan la recuperación (de ahí la recomendación de 8 bits en esos casos).
- Coherencia de versión: las consultas y los fragmentos deben codificarse con la misma versión; si se cambia de cuantización hay que regenerar todos los vectores del corpus.
- Longitud de contexto: no disponible; los ejemplos de evaluación trocean a 500 caracteres y dos frases, por lo que los pasajes muy largos pueden no representarse bien.
- Licencia: bilge-community-1.0 (licencia "other"), con condiciones en https://bilge.gov.tr/license; deben revisarse antes de cualquier uso comercial. No hay restricción declarada de uso no comercial en la información disponible, pero las condiciones concretas no están detalladas.
- Autoría y soporte: conversión no oficial, sin relación con TÜBİTAK ni BİLGEM; las versiones no son productos oficiales de las instituciones y el repositorio registra 69 descargas y 2 "likes".
- Ejecución: está limitada en la práctica a Apple Silicon con MLX; no se documenta ejecución en GPUs NVIDIA o en servidores Linux con CUDA.
- El uso de `custom_code` obliga a confiar en código del repositorio al cargar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omeryildizce/Necosy-Bilge-Embed-MLX
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia: https://bilge.gov.tr/license
- Ejemplos y scripts: https://huggingface.co/omeryildizce/Necosy-Bilge-Embedding-1B-MLX/tree/main/examples
- Ficheros citados en la model card: `config.json`, `tokenizer.json`, `Necosy-Bilge-Embed-MLX-4bit.safetensors`, `Necosy-Bilge-Embed-MLX-8bit.safetensors`
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
