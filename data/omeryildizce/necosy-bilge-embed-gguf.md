# omeryildizce/Necosy-Bilge-Embed-GGUF

## Resumen
Necosy-Bilge-Embed-GGUF es una cuantización en formato GGUF del modelo de embeddings BILGEM-AI/Bilge-embedding-1B, desarrollado por el usuario omeryildizce a partir del modelo original de TÜBİTAK BİLGEM. Se trata de un modelo de extracción de características (feature extraction) orientado a similitud semántica entre frases, con soporte para turco e inglés y una longitud de contexto de 512 tokens según los ejemplos de uso proporcionados.

El modelo resuelve el problema de la búsqueda semántica en documentos: permite recuperar pasajes relevantes aunque las palabras de la consulta no aparezcan literalmente en el texto. Su relevancia actual radica en que ofrece una alternativa ligera (1.268 millones de parámetros totales) que puede ejecutarse en local mediante llama.cpp sin enviar documentos a servidores externos, lo que resulta adecuado para entornos con requisitos de privacidad.

La versión GGUF incluye cuatro cuantizaciones (Q4_K_M, Q5_K_M, Q6_K y Q8_0), con tamaños que van de 831,92 MB a 1353,12 MB, lo que permite desplegar el modelo en hardware modesto y en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo de embeddings, detalle arquitectónico no disponible) |
| Parametros totales | 1.268.058.144 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (según los parámetros `-c 512` usados en los ejemplos) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF); existen variantes MLX 4bit y MLX 8bit mencionadas en las pruebas |
| Idiomas soportados | tr (turco), en (inglés) |
| Licencia | bilge-community-1.0 (other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo base es BILGEM-AI/Bilge-embedding-1B, un modelo de 1.268 millones de parámetros diseñado para tareas de similitud de frases y extracción de características. La ficha disponible no detalla la arquitectura interna (número de capas, dimensiones de atención, mecanismo de pooling original) ni los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). La cuantización GGUF conserva el comportamiento del modelo original: según la model card, se mantiene la forma en que el modelo original procesa el texto, incluyendo advertencias de SEP/EOS en llama.cpp.

El aspecto técnico destacable es la conversión a GGUF para ejecución local con llama.cpp, con pooling de tipo mean y un separador de embeddings configurable (`--embd-separator "<#sep#>"`) que permite procesar consultas de múltiples líneas como una única entrada. Cada texto produce un vector de 2048 dimensiones.

## Capacidades
- Generación de embeddings de 2048 dimensiones para frases y pasajes.
- Búsqueda semántica: recupera pasajes relevantes aunque la consulta no comparta literalmente las palabras con el documento.
- Similitud de frases (pipeline sentence-similarity).
- Soporte multilingüe limitado a turco e inglés.
- Ejecución local y offline mediante llama.cpp, sin necesidad de enviar documentos a servidores externos.
- Capacidad de procesar consultas y pasajes por separado para comparar sus vectores.
- No genera texto: no es un modelo generativo, no responde preguntas ni abre PDFs por sí mismo.

## Casos de uso
- Búsqueda semántica en documentos contractuales: el modelo permite que una consulta como "¿cuánto subirá el alquiler?" recupere el pasaje "la renta se incrementa cada año según el IPC", aunque no coincidan las palabras exactas.
- Sistemas RAG (retrieval-augmented generation) en local: se generan los embeddings de los fragmentos de un corpus y se almacenan en un índice vectorial para recuperar los pasajes más cercanos a una consulta, sin salida de datos a la nube.
- Búsqueda documental con requisitos de privacidad: al ejecutarse con llama.cpp en el propio equipo, es adecuado para documentos legales o internos que no deben enviarse a servicios externos.
- Clasificación y deduplicación de textos en turco e inglés: comparar vectores de frases para agrupar documentos similares o detectar duplicados.
- Motor de búsqueda híbrido (palabra + semántica): la model card describe pruebas con combinación RRF de ranking léxico y vectorial, aplicable a aplicaciones de búsqueda sobre PDFs con referencia a página.
- Sistemas de recomendación de contenido textual: comparar la similitud entre descripciones o artículos para sugerir contenidos relacionados.
- Filtrado de coincidencias falsas en recuperación: las pruebas miden el comportamiento con preguntas sin respuesta en el corpus (40 de 200), útil para calibrar umbrales de similitud en producción.

## Benchmarks y rendimiento
Los datos disponibles provienen de la evaluación propia del autor (herramienta Bulgu) sobre 30 documentos ficticios con 180 páginas y 200 preguntas (160 con respuesta en los documentos, 40 sin respuesta). La búsqueda combina búsqueda por palabras y búsqueda semántica con fusión RRF. Fragmentos de hasta 500 caracteres y dos frases.

| Versión | Primera posición | Top 5 | MRR | Falsos positivos |
|---|---|---|---|---|
| Q4_K_M | 116/160 | 145/160 | 0,7906 | 6/40 |
| Q5_K_M | 115/160 | 145/160 | 0,7905 | 6/40 |
| Q6_K | 114/160 | 143/160 | 0,7842 | 5/40 |
| Q8_0 | 113/160 | 143/160 | 0,7799 | 5/40 |
| MLX 4bit | 110/160 | 143/160 | 0,7687 | 5/40 |
| MLX 8bit | 113/160 | 143/160 | 0,7793 | 5/40 |

La model card menciona además un test de desarrollo con 300 preguntas (240 con respuesta, 60 sin respuesta) sobre los mismos 30 documentos, aunque la tabla correspondiente no está completa en la información disponible. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MTEB) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el ejemplo de la model card ejecuta en CPU con `-ngl 0`, por lo que no requiere GPU. El tamaño en memoria es del orden del tamaño del archivo: aproximadamente 832 MB para Q4_K_M hasta 1353 MB para Q8_0, más el overhead de contexto.
- GPU recomendadas: no se especifican en la información disponible; al ser un modelo de 1.268 millones de parámetros, cabe en tarjetas consumer como RTX 3060, RTX 4060, RTX 4090, así como en A100 o H100 (estimación basada en el tamaño del modelo, no confirmada en la ficha).
- Cabe en GPU consumer: sí, todas las cuantizaciones GGUF caben en GPUs consumer de 4 GB o más.
- Opciones de despliegue: llama.cpp (`llama-embedding`), versiones MLX (4bit y 8bit) para Apple Silicon mencionadas en las pruebas, y endpoints compatibles según los tags del Hub (`endpoints_compatible`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se dispone de datos de modelos alternativos de embeddings en la información proporcionada. Los únicos datos comparativos son entre las propias cuantizaciones del mismo modelo (ver tabla de benchmarks).

## Limitaciones y advertencias
- No es un modelo generativo: no responde preguntas ni redacta texto; solo produce vectores para similitud.
- No abre PDFs ni localiza páginas por sí mismo: en documentos escaneados es necesario aplicar OCR antes.
- Los resultados de búsqueda dependen de la aplicación que construye el índice vectorial; la model card advierte de que los resultados en documentos reales pueden variar.
- Riesgo de coincidencias falsas: en la prueba con 40 preguntas sin respuesta en el corpus, entre 5 y 6 produjeron un falso positivo según la versión.
- Se recomienda verificar números y fechas contra la página fuente del documento.
- Si se cambia de versión de cuantización, hay que regenerar todos los vectores del corpus (la model card indica que las consultas y los documentos deben procesarse con la misma versión).
- Soporte lingüístico limitado a turco e inglés.
- Licencia bilge-community-1.0: es necesario consultar el enlace de licencia (https://bilge.gov.tr/license) antes de un uso comercial; la model card indica que esta conversión es independiente y no es un producto oficial de TÜBİTAK ni de BİLGEM.
- Contexto de 512 tokens según los ejemplos: los fragmentos largos deben dividirse.
- El modelo puede emitir advertencias de SEP/EOS en llama.cpp, un comportamiento heredado del procesamiento del modelo original.

## Enlaces
- Hugging Face: https://huggingface.co/omeryildizce/Necosy-Bilge-Embed-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia: https://bilge.gov.tr/license
