# prereasoner/prereasoner-weights

## Resumen

Prereasoner es un sistema de pregunta-respuesta sobre tablas (table-question-answering) orientado a la interpretabilidad, desarrollado por el usuario independiente ManiDoraisamy y publicado bajo el identificador `prereasoner`. Este repositorio no contiene un modelo generativo de extremo a extremo, sino un conjunto de pesos de runtime (encoders, cabezas de evidencia semantica y adaptadores LoRA) que producen evidencia estructurada sobre una pregunta y un esquema de datos. Un constructor determinista de AST tipado traduce esa evidencia en consultas ejecutables; ningun modelo del bundle escribe SQL.

La relevancia del proyecto esta en su enfoque: separa el razonamiento semantico (aprendido) de la planificacion y ejecucion de consultas (determinista y auditable). Los componentes aprendidos asignan coordenadas nombradas a columnas y palabras de la pregunta, puntuan propiedades y clases de Schema.org 30.0, y leen que tablas, columnas, valores, agrupaciones, ordenaciones y calculos solicita el usuario. El bundle se apoya en Qwen2.5-0.5B (adaptador LoRA) y en variantes de XLM-RoBERTa base y large afinadas como lectores.

El repositorio ocupa 20 GB y esta fijado por un manifiesto con digests SHA-256 por archivo, lo que permite verificar la integridad del bundle antes de instalarlo. La licencia del bundle es Apache-2.0, aunque los modelos base y los datasets de entrenamiento conservan sus propias condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bundle multi-componente: adaptador LoRA sobre Qwen2.5-0.5B, encoders XLM-RoBERTa base y large afinados, cabezas de evidencia (Schema.org, primitivas, re-scorer) y constructor determinista de AST tipado |
| Parametros totales | no disponible (pesos distribuidos en multiples componentes; el repo pesa 20 GB) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (encoders en bfloat16, cabezas en float32 segun la model card) |
| Idiomas soportados | no disponible (los lectores se entrenan sobre preguntas de Spider, BIRD y Spider-Syn, mayoritariamente en ingles) |
| Licencia | Apache-2.0 (bundle); modelos base y datasets con sus propias licencias |
| Formato de pesos | safetensors (adaptador LoRA), .pt (encoders y cabezas), .npz (umbrales y primitivas), JSON (configuracion) |

## Arquitectura y entrenamiento

El sistema combina varios modulos con responsabilidades acotadas. El adaptador LoRA sobre Qwen2.5-0.5B y el encoder compartido emiten probabilidades de propiedades Schema.org, propuestas de clase calibradas y embeddings para el tipado de columnas y la intencion estructural. Los lectores propios de datos son cinco modelos XLM-RoBERTa: un modelo de esquema (stage1, XLM-R base) que puntua el uso de cada tabla y columna, cuatro modelos de lectura (stage2_a a stage2_d, XLM-R large) que interpretan que tablas, columnas, valores, grupos, ordenaciones y calculos pide la pregunta, y un re-scorer (XLM-R base) que puntua las consultas que llegaron a ejecutarse. Un modelo logistico (`readers/choice.json`) combina el logit del re-scorer con el numero de lectores que construyen consulta, ordena las candidatas y se abstiene por debajo de un umbral.

El entrenamiento de los lectores se realizo sobre las preguntas de train y dev de Spider (Yu et al., EMNLP 2018), train de BIRD (Li et al., NeurIPS 2023) y Spider-Syn (Gan et al., ACL 2021), ademas de preguntas generadas por Gemini sobre las bases de datos de entrenamiento; el conjunto de test de Spider no aparece en ninguna fase de entrenamiento. La procedencia del encoder compartido esta peor documentada que la de la cabeza Schema.org, que dispone de manifiesto de corpus, split, semilla, dependencias y metrica en held-out. La model card advierte explicitamente de no combinar metricas de ambas pistas. Solo el subconjunto calibrado de las 926 clases Schema.org es servible; las coordenadas no soportadas o infra-calibradas se abstienen.

## Capacidades

- Lectura semantica de preguntas sobre tablas: identifica tablas, columnas, valores, agrupaciones, ordenaciones y calculos solicitados.
- Asignacion de coordenadas nombradas: propiedades y clases de Schema.org 30.0 con puntuaciones calibradas.
- Tipado de columnas y deteccion de intencion estructural mediante embeddings del encoder.
- Generacion de evidencia interpretable: cada decision queda expuesta como coordenada o puntuacion auditable.
- Planificacion determinista: el AST tipado se construye por codigo, con gestion de joins, verificacion de calculos, renderizado y ejecucion fuera de los modelos.
- Abstenccion calibrada: el modelo de eleccion rechaza consultas por debajo de umbral en lugar de forzar una respuesta.
- Preguntas sobre datos propios (own-data): los lectores XLM-R operan sobre esquemas y valores del usuario, no solo sobre bases de datos de benchmark.
- No soporta generacion de SQL por parte de ningun modelo, ni clasificacion autoritativa de identidad o entidad.

## Casos de uso

- Pregunta-respuesta local sobre hojas de calculo y tablas propias: el sistema lee la pregunta con los lectores XLM-R, construye un AST tipado y ejecuta la consulta sobre el fichero del usuario, mostrando el plan para su inspeccion.
- Analisis de datos asistido con planes auditables: en entornos donde se exige trazabilidad, cada respuesta va acompanada de la evidencia semantica y del AST que la origino, lo que facilita la revision por parte de analistas.
- Investigacion en planificacion SQL determinista: el bundle sirve como banco de pruebas para estudiar como dimensiones aprendidas y nombradas alimentan un planificador simbolico sin generacion libre de SQL.
- Anotacion semantica de esquemas: las cabezas de propiedades y clases Schema.org permiten etiquetar tablas y columnas con vocabulario estandar, util para catalogos de datos y gobierno del dato.
- Enrutado y desambiguacion de preguntas: el modelo de eleccion y el re-scorer pueden decidir si una pregunta es respondible con los datos disponibles y abstenerse cuando no lo es.
- Evaluacion de robustez en text-to-SQL: al mantener separados los lectores y el planificador, permite medir por componente el impacto de variaciones en la formulacion de la pregunta (por ejemplo, sobre Spider-Syn).
- Docencia y divulgacion: la separacion entre evidencia aprendida y ejecucion determinista hace el sistema adecuado para explicar como se valida una consulta paso a paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a los resultados de Spider del repositorio fuente (`spider/results/RESULTS.md`), pero no incluye cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el bundle completo pesa 20 GB y combina un modelo de 0,5B (Qwen2.5) con cinco XLM-R (base y large) y cabezas en float32.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el perfil de los componentes, se espera que quepan en GPUs de consumo con suficiente VRAM (por ejemplo, RTX 4090 de 24 GB) si se cargan todos los modulos, aunque esta estimacion no esta confirmada por el autor.
- Cabe en GPU de consumo: probablemente si, en funcion de la VRAM y de si se cargan todos los lectores simultaneamente; no confirmado.
- Opciones de despliegue: el flujo previsto es clonar el repositorio fuente y ejecutar `python -m engine.fetch_weights`, que descarga y verifica el bundle contra el manifiesto. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prereasoner (este bundle) | Evidencia semantica + planificador determinista | no disponible (multi-componente, 20 GB) | no disponible | Apache-2.0 | Hugging Face + repo fuente |
| Modelos text-to-SQL generativos (por ejemplo, familia basada en Qwen o CodeLlama afinada para SQL) | Generacion directa de SQL | variable (0,5B a 30B+) | variable | variable | Hugging Face |
| PICARD / correctores de restricciones sobre T5 | Generacion con decodificacion restringida | cientos de millones | 512-1024 tokens | Apache-2.0 | Repos publicos |

La comparacion directa con modelos text-to-SQL no es del todo equivalente: Prereasoner no genera SQL y su unidad de comparacion seria el planificador mas los lectores, no un unico modelo. No se dispone de cifras comparativas de rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo text-to-SQL autonomo: ningun componente del bundle escribe SQL, y usarlo como generador de consultas produce resultados invalidos.
- Solo el subconjunto calibrado de clases Schema.org es servible; el resto de las 926 clases se abstiene, lo que puede dejar preguntas sin respuesta.
- La procedencia del encoder compartido esta incompletamente documentada; no deben combinarse sus metricas con las de la cabeza Schema.org.
- Los lectores estan afinados principalmente sobre preguntas en ingles de Spider, BIRD y Spider-Syn; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion acotado por diseno (evidencia estructurada y abstenccion), pero las puntuaciones de propiedades y clases pueden ser erroneas y el umbral del modelo de eleccion puede rechazar preguntas validas.
- Los pesos estan fijados a una revision concreta del codigo fuente; usarlos con una revision no verificada o incompatible puede romper la cadena de evidencia.
- Fuera de alcance: decisiones medicas, legales, fiscales, financieras o de seguridad sin revision especifica de la fuente.
- La licencia Apache-2.0 cubre el bundle, pero los modelos base (Qwen2.5, XLM-RoBERTa) y los datasets (Spider, BIRD, Spider-Syn, generaciones de Gemini) conservan sus terminos; hay que mantener las atribuciones al redistribuir.
- El adaptador `sql_proposer/` fue retirado del repositorio el 2026-10-02 y solo permanece en el historial; no debe utilizarse.

## Enlaces

- Hugging Face: https://huggingface.co/prereasoner/prereasoner-weights
- Repositorio fuente: https://github.com/ManiDoraisamy/prereasoner-data
- Model card del repositorio fuente: https://github.com/ManiDoraisamy/prereasoner-data/blob/main/docs/MODEL_CARD.md
- Data card: https://github.com/ManiDoraisamy/prereasoner-data/blob/main/docs/DATA_CARD.md
- Resultados en Spider: https://github.com/ManiDoraisamy/prereasoner-data/blob/main/spider/results/RESULTS.md
- Modelo base Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Modelo base XLM-RoBERTa base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Modelo base XLM-RoBERTa large: https://huggingface.co/FacebookAI/xlm-roberta-large
