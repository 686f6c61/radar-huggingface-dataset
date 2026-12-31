# wolframko/bge-code-v1-bnb-4bit

## Resumen

`wolframko/bge-code-v1-bnb-4bit` es una version cuantizada en 4 bits (bitsandbytes) del modelo de embeddings `BAAI/bge-code-v1`, un modelo orientado a recuperacion de codigo y similitud semantica entre texto y codigo. Lo publica el usuario `wolframko` sobre el modelo base de BAAI y usa la libreria `sentence-transformers`, con arquitectura Qwen2 y 888.203.264 parametros.

El modelo resuelve tareas de recuperacion de codigo (code search) y retrieval de texto: dada una consulta en lenguaje natural en ingles o chino, devuelve fragmentos de codigo o documentos relevantes. Segun la model card del autor, el modelo base soporta busqueda de codigo en 20 lenguajes de programacion y recuperacion de texto en ingles, chino, japones y frances.

Su relevancia practica esta en ofrecer una version de 4 bits del modelo base para reducir el consumo de memoria en inferencia, integrable con `transformers`, `accelerate` y `bitsandbytes`, y compatible con `text-embeddings-inference`. La cuantizacion emplea `int4` con `fp4`, doble cuantizacion activada, compute dtype `bfloat16` y almacenamiento `int8`. El repositorio ocupa 1,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only adaptado a extraccion de features) |
| Parametros totales | 888.203.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso trunca a `max_length=4096`) |
| Tipos de cuantizacion | 4-bit bitsandbytes, `int4` con `bnb_4bit_quant_type=fp4`, doble cuantizacion activada, `bnb_4bit_compute_dtype=bfloat16`, `bnb_4bit_quant_storage=int8` |
| Idiomas soportados | zh, en (el modelo base soporta ademas recuperacion de texto en japones y frances segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (cuantizacion bitsandbytes), biblioteca `sentence-transformers` |

## Arquitectura y entrenamiento

La arquitectura es Qwen2, un transformer decoder-only usado aqui como modelo de embeddings: el pooling se realiza tomando el ultimo token no de padding (con `padding_side="left"`) del `last_hidden_state`, seguido de normalizacion L2 antes de calcular similitud coseno. El modelo esta cuantizado a 4 bits mediante bitsandbytes, con almacenamiento en `int8` y computo en `bfloat16`.

El autor de esta ficha no documenta el proceso de cuantizacion completo ni el entrenamiento del modelo base. La model card del repositorio remite a la model card original de `BAAI/bge-code-v1` y a `FlagEmbedding`, e incluye las puntuaciones de recuperacion del modelo base, no del modelo cuantizado. No hay informacion disponible sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO. El tipo de la cuantizacion y los hiperparametros de bitsandbytes son los unicos datos tecnicos del procedimiento publicados.

## Capacidades

- Generacion de representaciones vectoriales (embeddings) para extraccion de features (`feature-extraction`) y similitud semantica entre frases o fragmentos.
- Recuperacion de codigo (code retrieval / code search) en 20 lenguajes de programacion, segun la model card del autor, con consultas en ingles y chino.
- Recuperacion de texto en ingles, chino, japones y frances segun la model card.
- Soporte de instrucciones de tarea mediante prefijos `<instruct>` y `<query>` para adaptar el retrieval al tipo de tarea (por ejemplo, Text2SQL, explicacion de codigo, respuesta a preguntas con mezcla de texto y codigo).
- Ranking de fragmentos SQL y otros codigos mediante similitud coseno de embeddings normalizados.
- Compatibilidad con pipelines de `sentence-transformers` y con `text-embeddings-inference`; metadatos de endpoints compatibles.
- No se documentan capacidades de generacion de texto, vision, audio, tool calling ni razonamiento multi-paso; el modelo es un recuperador de embeddings, no un modelo generativo conversacional.

## Casos de uso

- Busqueda semantica de codigo en repositorios internos: se indexan funciones y ficheros como embeddings y se consulta en lenguaje natural; el modelo devuelve los fragmentos mas similares mediante similitud coseno.
- Ranking de consultas SQL en asistentes de base de datos: la model card muestra un ejemplo de ranking de sentencias `DELETE` frente a preguntas en ingles usando `<instruct>` con el texto de tarea.
- RAG sobre documentacion tecnica: se construye un indice de embeddings de manuales y se recuperan pasajes relevantes para alimentar a un LLM generador en tareas de soporte.
- Recuperacion de respuestas en Stack Overflow o foros de programacion: las consultas pueden mezclar texto y fragmentos de codigo y el modelo recupera respuestas o hilos relevantes, segun los benchmarks del modelo base.
- Traduccion y equivalencia de codigo entre lenguajes: el modelo base obtiene puntuaciones en tareas CodeTrans de traduccion semantica entre Python y C++ (94,38 en CodeTrans-Contest y 46,13 en CodeTrans-DL en la tabla del modelo base).
- Autocompletado de documentacion: dada una funcion o fragmento de codigo, se recupera el docstring o documento que la describe (task CSN en los benchmarks del modelo base).
- Deduplicacion y agrupacion de codigo similar: generacion de embeddings de funciones para detectar duplicados o equivalencias en un repositorio.
- Despliegue en entornos con memoria limitada: al estar cuantizado a 4 bits, ocupa 1,6 GB en el repositorio y se reduce la huella de memoria frente al modelo base, lo que facilita su uso en infraestructura con GPU de consumo.

## Benchmarks y rendimiento

La model card del repositorio incluye tablas de benchmarks del modelo base `BAAI/bge-code-v1`, no del modelo cuantizado. Las puntuaciones proceden de la model card original de BAAI.

| Benchmark | Apps | CosQA | Text2SQL | CSN | CSN-CCR | CodeTrans-Contest | CodeTrans-DL | StackOverFlow-QA | CodeFeedBack-ST | CodeFeedBack-MT | AVG |
|---|---|---|---|---|---|---|---|---|---|---|---|
| CodeXEmbed-2B | 76,86 | 40,47 | 78,42 | 87,87 | 97,66 | 90,30 | 38,57 | 94,47 | 86,36 | 65,51 | 75,65 |
| CodeXEmbed-7B | 85,38 | 42,47 | 78,94 | 89,67 | 97,95 | 94,45 | 40,46 | 96,33 | 87,53 | 68,83 | 78,20 |
| Voyage-Code-002 | 26,52 | 29,79 | 69,26 | 81,79 | 73,45 | 72,77 | 27,48 | 67,68 | 65,35 | 28,74 | 56,26 |
| Voyage-Code-003 | 93,62 | 34,45 | 62,87 | 89,35 | 90,05 | 94,96 | 38,57 | 97,17 | 90,67 | 93,58 | 78,53 |
| BGE-Code-v1 | 98,08 | 46,72 | 64,35 | 89,53 | 98,30 | 94,38 | 46,13 | 95,35 | 90,56 | 94,38 | 81,77 |

| Benchmark | HumanEval | MBPP | DS-1000 | ODEX | RepoEval | SWE-bench-Lite | AVG |
|---|---|---|---|---|---|---|---|
| SFR | 100,0 | 99,0 | 19,3 | 37,1 | 83,8 | 62,7 | 67,0 |
| Jina-v2-code | 100,0 | 97,7 | 26,2 | 19,9 | 90,5 | 58,3 | 65,4 |
| CodeXEmbed-2B | 100,0 | 97,4 | 25,4 | 23,9 | 88,7 | 52,4 | 64,6 |
| Voyage-Code-002 | 100,0 | 99,0 | 33,1 | 26,6 | 94,3 | 29,1 | 63,7 |
| BGE-Code-v1 | 100,0 | 99,2 | 40,9 | 36,1 | 93,1 | 67,4 | 72,8 |

No se han publicado resultados de benchmarks especificos de la version cuantizada 4-bit en la informacion disponible.

## Requisitos de hardware

- Tamano del repositorio: 1,6 GB en disco los pesos cuantizados a 4 bits (int4 con almacenamiento int8).
- VRAM estimada para inferencia: no disponible de forma explicita; con 888 millones de parametros en 4 bits, el peso aproximado es inferior a 1 GB y el consumo adicional depende de la longitud de la secuencia de entrada y del batch.
- GPU recomendadas: no disponible; el ejemplo usa `device_map="auto"`, por lo que funciona en GPU con memoria suficiente para los pesos cuantizados y las activaciones en `bfloat16`.
- Cabe en GPU de consumo: no se especifica un modelo concreto; el tamano reducido del repositorio permite su uso en GPU de consumo con memoria suficiente, aunque no hay datos oficiales de memoria total necesaria.
- Opciones de despliegue: `transformers` con `accelerate` y `bitsandbytes`, `sentence-transformers`, y compatibilidad declarada con `text-embeddings-inference` y endpoints compatibles.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (AVG CoIR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wolframko/bge-code-v1-bnb-4bit | 888.203.264 | no disponible (ejemplo con `max_length=4096`) | no disponible para la version cuantizada; base: 81,77 | apache-2.0 | Hugging Face, `sentence-transformers` |
| CodeXEmbed-2B | no disponible | no disponible | 75,65 | no disponible | referenciado en la tabla del modelo base |
| CodeXEmbed-7B | no disponible | no disponible | 78,20 | no disponible | referenciado en la tabla del modelo base |
| Voyage-Code-002 | no disponible | no disponible | 56,26 | no disponible | referenciado en la tabla del modelo base |
| Voyage-Code-003 | no disponible | no disponible | 78,53 | no disponible | referenciado en la tabla del modelo base |
| SFR (CodeRAG AVG) | no disponible | no disponible | 67,0 | no disponible | referenciado en la tabla del modelo base |
| Jina-v2-code (CodeRAG AVG) | no disponible | no disponible | 65,4 | no disponible | referenciado en la tabla del modelo base |

Las puntuaciones de CodeXEmbed, Voyage, SFR y Jina corresponden a los experimentos del modelo base publicados en la model card de BAAI y no a comparativas independientes.

## Limitaciones y advertencias

- El modelo es un modelo de embeddings para recuperacion, no un generador; no debe usarse para generar texto, codigo, planes de accion ni razonamiento conversacional.
- Los benchmarks publicados corresponden al modelo base sin cuantizar; la cuantizacion a 4 bits puede introducir perdida de precision en la calidad de los embeddings y no hay evaluacion publicada que la cuantifique.
- La recuperacion multilingue esta soportada principalmente en chino e ingles; aunque la model card del autor menciona japones y frances para retrieval de texto, no hay evaluacion multilingue independiente ni soporte documentado para el espanol.
- El idioma declarado en los metadatos del repositorio es zh y en; no se documenta rendimiento en espanol.
- El uso del modelo requiere aplicar correctamente el prefijo `instruct` y la normalizacion L2 y el pooling de ultimo token; un uso incorrecto degrada la calidad de los rankings.
- Riesgo de alucinacion no aplica directamente en un modelo de embeddings, pero la recuperacion puede devolver pasajes semanticamente similares no relevantes si el conjunto indexado no contiene la respuesta.
- La licencia es apache-2.0, lo que permite uso comercial y modificacion con atribucion, segun los terminos de dicha licencia.
- La model card del autor remite a la documentacion original; la cuantizacion se realizo con una herramienta experimental (`bnb-my-repo`) y no se documenta una validacion formal.
- El modelo tiene un uso muy reducido en el Hub (52 descargas y 1 me gusta en el momento de la consulta), por lo que la comunidad y el mantenimiento son limitados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wolframko/bge-code-v1-bnb-4bit
- Modelo base: https://huggingface.co/BAAI/bge-code-v1
- Repositorio FlagEmbedding: https://github.com/FlagOpen/FlagEmbedding
- Herramienta de cuantizacion: https://huggingface.co/spaces/bnb-community/bnb-my-repo
- Paper referenciado (arXiv 2409.15700): https://arxiv.org/abs/2409.15700
- Paper referenciado (arXiv 2402.03216): https://arxiv.org/abs/2402.03216
- Paper referenciado (arXiv 2309.07597): https://arxiv.org/abs/2309.07597
