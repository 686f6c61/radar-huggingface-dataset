# TheAndr3/lsh-forest-clinical-recommender

## Resumen

LSH Forest & MinHash Clinical Recommender es una implementacion de referencia de un motor de recomendacion por filtrado colaborativo basado en usuario, orientado a la sugerencia de procedimientos y consultas clinicas a partir del historial de un paciente. Lo desarrolla TheAndr3 en el marco de un proyecto de investigacion y extension en la Universidade Estadual de Feira de Santana (UEFS), bajo la direccion del Prof. Dr. Joao Batista da Rocha Junior, y se apoya en el trabajo de Rocha-Junior et al. (2025).

No es un modelo neuronal ni un LLM: es un artefacto algoritmico que combina firmas MinHash con `l = 200` permutaciones para estimar la similitud de Jaccard entre historiales de pacientes y una LSH Forest (Bawa et al., WWW 2005) con 8 arboles de prefijo de profundidad 25 para recuperar candidatos de forma sublineal. Sobre esos candidatos se aplica una reordenacion exacta por Jaccard y una votacion con filtro clinico por sexo del paciente.

Su relevancia actual es practica: demuestra que un sistema de recomendacion clinica puede operar con latencias de 0,2-0,3 s en caliente, atender hasta 300 pacientes por peticion HTTP y mantener el numero de candidatos examinados practicamente constante (128-144) al crecer la base de 353 a 20.000 pacientes. La implementacion usa unicamente la biblioteca estandar de Python 3.10+.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Filtrado colaborativo basado en usuario con MinHash + LSH Forest (arboles de prefijo) |
| Parametros totales | no disponible (no es un modelo neuronal; no hay pesos entrenados) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica; el historial del paciente es un conjunto de items sin limite declarado, con filtro de elegibilidad de 2 a 100 items |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | portugues (pt, pt-br) |
| Licencia | MIT |
| Formato de pesos | no disponible; el artefacto serializado es `model.pkl` (pickle de Python) y los datos de entrada en JSONL (`synthetic_patients.jsonl`) |

Parametros internos del motor:

| Parametro | Valor | Funcion |
|---|---|---|
| `num_perm` (`l`) | 200 | Permutaciones MinHash |
| `num_trees` | 8 | Arboles de prefijo de la LSH Forest (profundidad 200 / 8 = 25) |
| `k_build` | 80 | Candidatos minimos recogidos en el bosque antes de la reordenacion exacta |
| `k_query` | 20 | Vecinos usados en la votacion |
| `min_items` / `max_items` | 2 / 100 | Filtro de elegibilidad y contencion de outliers |
| `max_batch` | 300 | Limite de peticiones por llamada a `recommend_batch` |

## Arquitectura y entrenamiento

El motor no se entrena en el sentido habitual: se construye un indice a partir de un conjunto de historiales de pacientes. Cada historial se convierte en una firma MinHash de 200 valores, donde la fraccion de posiciones coincidentes entre dos firmas estima la similitud de Jaccard J(A, B) = |A ∩ B| / |A ∪ B|. La firma se divide en 8 arboles de prefijo de profundidad 25; cada arbol almacena sus porciones ordenadas y la busqueda binaria localiza los pacientes que comparten prefijo con la consulta. La busqueda parte del prefijo completo y lo acorta hasta reunir al menos `k_build = 80` candidatos, de modo que el numero de candidatos examinados no crece con el tamano de la base.

Sobre esos candidatos se aplica una reordenacion exacta por Jaccard calculada con los items ya en memoria, y los `k_query = 20` mejores se convierten en vecinos. La reordenacion exacta es una decision de diseno relevante: con catalogos pequenos hay muchos empates de similitud y reordenar por la estimacion MinHash elegiria peores vecinos entre los empatados. Cada item que el paciente aun no tiene recibe un voto por cada vecino que lo posee; se eliminan los items prohibidos para el sexo del paciente (por ejemplo, "Colica Menstrual" en pacientes masculinos) y los 3 mas votados de cada categoria forman la recomendacion. El motor incorpora degradacion graciosa en tres niveles (`lsh`, `lsh_partial`, `fallback`) y, en produccion, un cuarto nivel externo: un fail-safe de timeout de 30 s en la aplicacion que devuelve recomendaciones vacias sin bloquear el mensaje al paciente.

## Capacidades

- Recomendacion de proximos procedimientos y consultas clinicas a partir del historial de un paciente.
- Similitud entre historiales mediante estimacion de Jaccard con firmas MinHash de 200 permutaciones.
- Recuperacion sublineal de candidatos mediante LSH Forest con 8 arboles de prefijo.
- Reordenacion exacta de candidatos para desempatar vecinos en catalogos pequenos.
- Votacion de items con filtro clinico por sexo del paciente.
- Manejo de cold start: pacientes sin historial reciben recomendaciones del ranking global del mismo sexo.
- Degradacion graciosa en tres niveles declarados (`lsh`, `lsh_partial`, `fallback`).
- Procesamiento por lotes de hasta 300 peticiones por llamada (`recommend_batch`).
- Sin dependencias externas: solo biblioteca estandar de Python 3.10+.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Triaje clinico asistido: dado el historial de un paciente (por ejemplo, "Presion Arterial|Procedimiento" y "Cefalea|Consulta"), el motor sugiere los 3 procedimientos y las 3 consultas mas probables segun pacientes con historiales similares, apoyando la priorizacion en la consulta.
- Sistemas de historia clinica electronica: integracion del motor como capa de sugerencia dentro del flujo de registro, con respuesta en 0,2-0,3 s en caliente y hasta 300 pacientes por peticion HTTP, adecuado para procesos batch nocturnos o precarga de agendas.
- Planificacion de demanda de servicios: el ranking global por sexo y las recomendaciones por similitud permiten anticipar que procedimientos y consultas se solicitaran con mas frecuencia en una cohorte.
- Prototipado e investigacion en sistemas de recomendacion: el repositorio sirve como implementacion de referencia reproducible de MinHash + LSH Forest, con notebook de evaluacion en Kaggle y articulo tecnico sobre despliegue con cache LRU serverless.
- Docencia y extension universitaria: material didactico para explicar filtrado colaborativo, similitud de Jaccard, MinHash y LSH Forest con codigo funcional y datos sinteticos.
- Sistemas con restricciones de privacidad: al no requerir GPU ni servicios externos y operar sobre datos sinteticos o seudonimizados en memoria, encaja en entornos con requisitos estrictos de residencia de datos.
- Recomendacion con filtros de negocio o clinicos: el mecanismo de eliminacion de items prohibidos por sexo es extensible a otras reglas de exclusion (alergias, contraindicaciones) implementadas como filtro posterior a la votacion.

## Benchmarks y rendimiento

Resultados medidos con los 353 pacientes sinteticos de `synthetic_patients.jsonl`:

| Metrica | Resultado |
|---|---|
| Recall de los 20 vecinos frente a busqueda exacta | 99,1% |
| Candidatos examinados por consulta | ~134 |
| Candidatos examinados con bases de 353, 5.000 y 20.000 pacientes | entre 128 y 144 |
| Recomendaciones de "Colica Menstrual" a pacientes masculinos | 0 en 353 consultas |
| Latencia en produccion (warm start) | ~0,2-0,3 s |
| Peticiones por llamada HTTP | hasta 300 |

Segun la model card, el notebook de Kaggle detalla la evaluacion del error de MinHash en funcion de `l`, la tasa de acierto dejando un item fuera (frente a popularidad y frente a busqueda exacta) y la latencia al crecer la base. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ni aplican a este tipo de artefacto.

## Requisitos de hardware

- VRAM estimada: no aplica; el motor es CPU-only y no usa GPU.
- GPU recomendadas: ninguna; no requiere aceleracion por hardware.
- Cabe en cualquier maquina con Python 3.10+; el indice reside en memoria RAM con cache LRU (`MAX_CACHED = 50`) en el despliegue de produccion.
- Opciones de despliegue: ejecucion directa como modulo Python (`LSHClinicalRecommender.from_jsonl(...)`), carga de `model.pkl` con `LSHClinicalRecommender.load(...)` o servicio HTTP propio con el fail-safe de timeout de 30 s. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican.
- Latencia y throughput: ~0,2-0,3 s por peticion en caliente y hasta 300 pacientes por llamada HTTP; el tiempo por consulta se mantiene estable al escalar la base de 353 a 20.000 pacientes.

## Comparativa con modelos similares

| Sistema | Enfoque | Escalabilidad de la busqueda | Licencia | Disponibilidad |
|---|---|---|---|---|
| LSH Forest & MinHash Clinical Recommender | Filtrado colaborativo con MinHash + LSH Forest | Sublineal; 128-144 candidatos examinados de 353 a 20.000 pacientes | MIT | Hugging Face, Kaggle, articulo en dev.to |
| Busqueda exacta por Jaccard (linea base del propio autor) | Comparacion contra todos los pacientes | Lineal con el tamano de la base | no disponible | Referencia interna en el notebook de evaluacion |
| Recomendacion por popularidad global (linea base del propio autor) | Ranking global por sexo | Constante | no disponible | Referencia interna en el notebook de evaluacion |
| FAISS u otros indices ANN vectoriales | Similitud vectorial aproximada | Sublineal | licencias variadas | ampliamente disponible |

No se dispone de comparaciones publicadas frente a otros motores de recomendacion clinica en la informacion proporcionada.

## Limitaciones y advertencias

- Ambito limitado a portugues (pt, pt-br): no hay soporte declarado para otros idiomas.
- No es un modelo de lenguaje: no genera texto, no razona, no responde preguntas ni soporta tool calling; solo produce listas de procedimientos y consultas.
- Depende de la calidad y cobertura del historial: pacientes con historial escaso o inexistente caen en `fallback` y reciben solo el ranking global por sexo.
- Riesgo de sesgo por popularidad: el ranking global y la votacion favorecen los items frecuentes en la cohorte, lo que puede infrarepresentar procedimientos poco comunes pero clinicamente relevantes.
- Filtro clinico limitado: la unica regla documentada es la exclusion por sexo; no se describen validaciones de contraindicaciones, alergias ni interacciones.
- Los resultados publicados se obtuvieron con 353 pacientes sinteticos; no hay validacion con datos clinicos reales ni evidencia de impacto en resultados de salud.
- Cargar `model.pkl` ejecuta codigo arbitrario (pickle); el autor recomienda entrenar desde el JSONL y cargar pickles solo de fuentes de confianza.
- El repositorio reproduce el algoritmo, no la capa de servicio: cache LRU, fail-safe de timeout y API HTTP deben implementarse aparte.
- Licencia MIT: permite uso comercial y modificacion con atribucion, sin garantias explicitas.
- No debe usarse como sustituto del juicio clinico; el propio autor lo plantea como apoyo al triaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheAndr3/lsh-forest-clinical-recommender
- Demo interactiva (Space): https://huggingface.co/spaces/TheAndr3/lsh-forest-recommender-demo
- Notebook de implementacion y evaluacion en Kaggle: https://www.kaggle.com/code/theandr3br/2-lsh-forest-minhash-recommender
- Articulo tecnico en dev.to: https://dev.to/theandr3/sistemas-de-recomendacao-em-producao-com-lsh-forest-minhash-e-cache-lru-serverless-latencia-de-1mk1
