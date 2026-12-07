# speakleash/Bielik-SPLADE-static-v1.0

## Resumen

Bielik-SPLADE-static-v1.0 es un codificador de consultas estático para recuperación de información en polaco, desarrollado por SpeakLeash como parte de la colección Bielik-SPLADE v1.0. No es un transformer en el lado de la consulta: es una tabla de búsqueda (lookup table) que sustituye al codificador neuronal del modelo completo speakleash/Bielik-SPLADE-82M-v1.0. Cada token de la consulta se mapea a un máximo de 6 dimensiones ponderadas del vocabulario, y la tabla incluye además filas para palabras completas y para pares de palabras adyacentes.

El modelo resuelve un problema clásico en producción de buscadores: el coste de codificar consultas en tiempo real. Al eliminar el transformer del lado de la consulta, la codificación se reduce a una pasada de tokenizador más una consulta a tabla, sin GPU y en 0,56 ms de mediana en un solo hilo de CPU. Los documentos siguen codificándose con el modelo completo de 82M, por lo que el índice es idéntico al del modelo completo y se puede cambiar el codificador de consultas sin reindexar.

La relevancia actual del modelo está en su equilibrio calidad/coste: sobre el índice del modelo completo alcanza un nDCG@10 medio de 52,37 en las 32 tareas públicas de PIRB, por encima de sdadas/polish-splade (51,34) y a solo 2,64 puntos del modelo completo (55,01), con el menor coste de consulta de su release (71,0 dimensiones y 9.046 postings por consulta). Está disponible bajo licencia gemma y requiere sentence-transformers >= 5.0 con trust_remote_code=True.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SPLADE sparse encoder con ruta de consulta estática (tabla de búsqueda) y ruta de documento transformer MLM de 82M |
| Parametros totales | No disponible (modelo base de 82M; la tabla de consulta tiene 250.001 filas y 1.346.293 slots activos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card (existen exportaciones int8 ONNX en la colección, no descritas aquí) |
| Idiomas soportados | Polaco (pl) |
| Licencia | gemma |
| Formato de pesos | safetensors (tabla en `static_query.safetensors` + `static_query.json`; pesos del documento en safetensors) |

## Arquitectura y entrenamiento

El modelo es un SparseEncoder de Sentence Transformers con dos rutas diferenciadas. La ruta de consulta es una tabla estática en formato `static-sparse-query/1`: 250.001 filas (50.001 filas de token y 200.000 filas para palabras y pares de palabras adyacentes), cada una con 6 slots, y 1.346.293 slots activos en total. El vector de consulta se obtiene como el máximo sobre las filas que la consulta activa. La ruta de documento contiene el mismo fichero de pesos que speakleash/Bielik-SPLADE-82M-v1.0 (SHA-256 idéntico), con un MLMTransformer y un SpladePooling, de modo que el índice construido con este repositorio es el mismo que el del modelo de 82M.

La tabla de consulta se destila a partir del modelo completo de 82M, que actúa como profesor del lado de la consulta. No se detallan en la model card el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica principal es la inferencia sin transformer en el lado de la consulta: la codificación es tokenizador más lookup, sin GPU, y no se beneficia de más hilos (0,19 ms de tokenización, 0,05 ms de lookup, el resto es sobrecarga de librería). El repositorio ocupa unos 335 MB, de los cuales la ruta de consulta son unos 20 MB descargables de forma independiente.

## Capacidades

- Recuperación de información dispersa (sparse retrieval) en polaco: genera representaciones dispersas ponderadas para consultas y documentos.
- Codificación de consultas sin transformer ni GPU, mediante tabla de búsqueda estática.
- Codificación de documentos con el modelo SPLADE completo de 82M.
- Expansión de consultas por token, palabra completa y pares de palabras adyacentes (6 slots por fila).
- Compatibilidad con índices construidos por Bielik-SPLADE-82M-v1.0 y por Bielik-SPLADE-50M-v1.0.
- Extracción de características (pipeline feature-extraction) vía Sentence Transformers.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento: es un codificador de recuperación, no un modelo generativo.

## Casos de uso

- Motor de búsqueda documental en polaco: se indexan los documentos una vez con el modelo de 82M y se sirven consultas con la tabla estática, reduciendo el coste por consulta a 0,56 ms en CPU y liberando la GPU para otras tareas.
- Búsqueda en atención al cliente sobre base de conocimiento: la codificación de consultas en el edge o en el servidor de aplicaciones permite respuestas de recuperación de baja latencia sin depender de infraestructura GPU.
- Búsqueda jurídica o administrativa polaca: el ejemplo de la model card (deducción de pérdidas de inversión en el PIT) ilustra el uso sobre corpus normativos donde la expansión de términos mejora el recall frente a BM25 (40,32 de nDCG@10 frente a 52,37).
- Migración progresiva de un buscador existente: al compartir índice con Bielik-SPLADE-82M-v1.0, se puede desplegar primero el modelo completo y sustituir después el codificador de consultas por la tabla sin reindexar.
- Servicios de búsqueda con presupuesto de CPU: al no necesitar GPU ni transformer, encaja en contenedores pequeños o funciones serverless con la ruta de consulta de solo 20 MB.
- Recuperación híbrida en pipelines RAG: la representación dispersa generada es compatible con índices invertidos y se puede combinar con recuperación densa para alimentar un generador.
- Evaluación y benchmarking de recuperación en polaco: sirve como línea base ligera sobre las 32 tareas públicas de PIRB para comparar sistemas de recuperación.

## Benchmarks y rendimiento

Resultados de la model card sobre las 32 tareas públicas de PIRB (nDCG@10 medio):

| Modelo | nDCG@10 medio | Postings por consulta |
|---|---|---|
| Bielik-SPLADE-82M | 55,01 | 13.945 |
| Bielik-SPLADE-50M | 53,81 | 12.725 |
| Bielik-SPLADE-static (sobre índice 82M) | 52,37 | 9.046 |
| sdadas/polish-splade | 51,34 | 16.807 |
| BM25 | 40,32 | No disponible |

Coste de consulta del modelo estático: 71,0 dimensiones y 9.046 postings por consulta (media sobre una muestra de coste de 1.350 consultas). Latencia en un hilo de CPU (AMD Ryzen 5 5600X, batch 1): 0,56 ms de mediana y 0,64 ms de media a través de Sentence Transformers.

## Requisitos de hardware

- Inferencia de consultas: CPU únicamente, sin GPU ni transformer; 0,56 ms de mediana por consulta en un hilo (Ryzen 5 5600X).
- Inferencia de documentos: requiere el modelo completo de 82M; no se especifican requisitos de VRAM en la model card, pero por tamaño (82M parámetros) cabe en cualquier GPU consumer moderna e incluso en CPU.
- GPU recomendadas: no disponibles en la información proporcionada; para indexación masiva se puede usar cualquier GPU con suficiente memoria para un modelo de 82M, o CPU.
- Cabe en GPU consumer: sí, la ruta de documento de 82M es apta para GPUs de consumo; la ruta de consulta no necesita GPU.
- Despliegue: Sentence Transformers >= 5.0 con trust_remote_code=True; la ruta de consulta se puede descargar sola (unos 20 MB) mediante snapshot_download con allow_patterns. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un encoder de recuperación.
- Almacenamiento: repositorio completo de unos 335 MB; ruta de consulta de unos 20 MB.
- Latencia y throughput: 0,56 ms por consulta en un hilo; más hilos no mejoran el rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | nDCG@10 (PIRB, 32 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bielik-SPLADE-static-v1.0 | 82M (documento) + tabla estática | No disponible | 52,37 | gemma | Hugging Face |
| Bielik-SPLADE-82M-v1.0 | 82M | No disponible | 55,01 | no disponible | Hugging Face |
| Bielik-SPLADE-50M-v1.0 | 50M | No disponible | 53,81 | no disponible | Hugging Face |
| sdadas/polish-splade | No disponible | No disponible | 51,34 | no disponible | Hugging Face |
| BM25 | No aplica | No aplica | 40,32 | No aplica | Implementación estándar |

## Limitaciones y advertencias

- Solo soporta polaco; no hay capacidades multilingües declaradas.
- Es un codificador de recuperación, no un modelo generativo: no genera texto, no razona, no hace tool calling ni soporta agentes.
- La calidad de la consulta estática queda 2,64 puntos por debajo del modelo completo de 82M en PIRB; para aplicaciones donde cada punto de nDCG importa, el modelo completo puede ser preferible.
- Los resultados cubren solo 32 de las 41 tareas de PIRB (la parte pública); el rendimiento en las 9 tareas privadas no está documentado.
- Requiere trust_remote_code=True y ejecuta código del repositorio (`static_query_expansion.py`); la model card recomienda leer ese fichero antes de habilitarlo.
- El módulo `SparseStaticEmbedding` integrado no puede portar los slots de expansión, por lo que la tabla depende de código remoto.
- Licencia gemma: conviene revisar los términos de la licencia Gemma antes de un uso comercial, ya que impone condiciones específicas de uso y redistribución.
- No se detallan sesgos conocidos, riesgo de alucinación ni composición del dataset de entrenamiento en la información disponible.
- La tabla solo funciona sobre índices construidos por los modelos de la colección Bielik-SPLADE v1.0 (82M o 50M); no es portable a otros índices sin verificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/speakleash/Bielik-SPLADE-static-v1.0
- Modelo base (82M): https://huggingface.co/speakleash/Bielik-SPLADE-82M-v1.0
- Modelo de 50M: https://huggingface.co/speakleash/Bielik-SPLADE-50M-v1.0
- Colección Bielik-SPLADE v1.0: https://huggingface.co/collections/speakleash/bielik-splade-v10
- Modelo de referencia sdadas/polish-splade: https://huggingface.co/sdadas/polish-splade
- PIRB (Polish Information Retrieval Benchmark): no disponible en la información proporcionada
