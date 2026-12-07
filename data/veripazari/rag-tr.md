# veripazari/rag-tr

## Resumen

rag-tr es un sistema de generacion aumentada por recuperacion (RAG) especializado en documentos en turco, desarrollado originalmente por hekimcan206 y archivado por VeriPazari. No se trata de un modelo de lenguaje con pesos publicados, sino de un pipeline completo de recuperacion y respuesta que combina busqueda hibrida (pgvector + BM25 en PostgreSQL), procesamiento linguistico especifico para turco y generacion de respuestas citadas mediante un LLM local (por defecto Ollama con gemma3:4b, o un generador extractivo sin descarga).

El proyecto aborda fallos concretos de los pipelines RAG genericos cuando se aplican al turco: el casing no localizado (Python convierte "IŞIKLIOVA" en "işikliova" en lugar de "ışıklıova"), los sufijos apostrofados en nombres propios, la morfologia aglutinante con decenas de formas flexionadas por sustantivo, la escritura sin caracteres turcos y los documentos institucionales casi duplicados que exigen recuperar la entidad correcta y no solo el tema.

La relevancia actual reside en su enfoque reproducible: incluye un conjunto de evaluacion y cifras concretas detras de cada decision de diseno. Todo el corpus es sintetico (municipios, empresas y electrodomesticos ficticios), sin datos personales reales. El repositorio de Hugging Face no contiene pesos: el tamano es de 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline RAG: splitter de frases en turco, chunker estructural, embedder multilingue, analizador lexico turco, busqueda hibrida (pgvector HNSW + BM25 en SQL), fusion RRF, rerank con cross-encoder opcional y generador LLM local o extractivo |
| Parametros totales | no disponible (no se publican pesos; el generador por defecto es gemma3:4b via Ollama) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (el contexto efectivo lo determina el generador; el pipeline selecciona top 5 chunks tras fusion y rerank) |
| Tipos de cuantizacion | no disponible (depende del generador externo; Ollama aplica su propia cuantizacion) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio sin pesos; codigo Python 3.13 y datos sinteticos) |

## Arquitectura y entrenamiento

El sistema se organiza en dos fases. En la ingesta, un documento pasa por un splitter de frases consciente de abreviaturas y numeros de piso ("3. kat", "Dr. Ayşe"), un chunker limitado por secciones que antepone una cabecera "Title > Section", un embedder multilingue (multilingual-e5-small) que escribe en `chunks.embedding` con indice HNSW de pgvector, y un analizador turco que alimenta la tabla `chunk_terms`. Ese analizador aplica casing localizado, gestion de sufijos apostrofados, eliminacion de stopwords, stemming por prefijo-5 y plegado ASCII. En consulta, la pregunta se vectoriza y se analiza en paralelo: se recuperan los top 50 por similitud coseno HNSW y los top 50 por BM25 en una unica sentencia SQL, se fusionan con Reciprocal Rank Fusion, se aplica un rerank opcional con cross-encoder y se conservan los top 5 para el generador.

No hay entrenamiento de un modelo propio ni datos de RLHF o DPO: el rendimiento procede del diseno del pipeline. Las decisiones estan documentadas como ADR con mediciones. El analizador turco eleva el recall R@5 de BM25 de 0.837 a 0.955; el stemming por prefijo-5 supera a Snowball (0.955 frente a 0.932, y 0.866 frente a 0.796 en parafrasis). Los chunks limitados por seccion con cabecera ofrecen el mejor recall a igual coste de contexto (R@300w); sin cabecera, los chunks pequenos pierden el nombre de la entidad y el R@1 cae a 0.147. El generador recibe reglas de sistema y los documentos etiquetados y devuelve una respuesta con marcadores de cita `[n]` o una frase fija de absteccion ("Belgelerde bu sorunun yanıtı yok"). El sistema descarta marcadores de cita fuera del rango 1..5.

## Capacidades

- Respuesta a preguntas sobre documentos en turco con citas `[n]` que enlazan al chunk, titulo, seccion y fragmento exactos.
- Absteccion explicita cuando los documentos no cubren la pregunta, en lugar de responder con informacion inventada.
- Busqueda en tres modos: `bm25`, `dense` e `hybrid`, con rerank opcional mediante cross-encoder.
- Normalizacion lexica turca: casing localizado, sufijos apostrofados, stemming por prefijo-5 y plegado ASCII para consultas escritas sin caracteres turcos.
- Ingesta de Markdown y texto plano por HTTP (`PUT /v1/documents/{id}`), idempotente en reingesta.
- Evaluacion reproducible con suites `main`, `chunking`, `normalisation`, `embedders`, `generation` y `ci`.
- Integracion con generadores externos via Ollama (`RAGTR_GENERATOR=ollama`) o generador extractivo sin descarga.
- No soporta tool calling, agentes multi-paso, vision ni audio: es un pipeline RAG acotado a recuperacion y respuesta.

## Casos de uso

- Atencion ciudadana sobre normativa municipal: el modelo responde preguntas sobre tasas de matrimonio, abono de agua o aparcamiento citando la seccion exacta del documento, lo que permite verificar la respuesta antes de publicarla.
- Busqueda interna en documentacion institucional casi duplicada: al recuperar por entidad y no solo por tema, evita atribuir el importe de deposito de un municipio a otro distinto.
- Consulta tolerante a errores de tecleado: usuarios que escriben "isikliova nikah hafta sonu ucreti" sin caracteres turcos obtienen la respuesta correcta gracias al plegado ASCII y al stemming por prefijo-5.
- Base de conocimiento con absteccion controlada: en entornos donde una respuesta incorrecta es peor que ninguna, el pipeline devuelve la frase fija de absteccion cuando el corpus no cubre la pregunta.
- Evaluacion de pipelines RAG en turco: las suites de evaluacion permiten medir el impacto de cambiar embedder, estrategia de chunking o normalizacion lexica con cifras comparables (R@5, R@1, R@300w).
- Despliegue local sin dependencia de la nube: con PostgreSQL + pgvector y Ollama en local, el sistema completo funciona sin enviar documentos a servicios externos.
- Prototipado rapido de asistentes documentales: el generador extractivo por defecto permite arrancar sin descargar modelos, y el cambio a Ollama se hace por variable de entorno.

## Benchmarks y rendimiento

| Metrica | Configuracion | Resultado |
|---|---|---|
| BM25 R@5 | `str.lower` / linea base | 0.837 |
| BM25 R@5 | Analizador turco completo | 0.955 |
| BM25 R@5 | Stemming Snowball | 0.932 |
| BM25 R@5 | Stemming prefijo-5 | 0.955 |
| BM25 R@5 (parafrasis) | Stemming Snowball | 0.796 |
| BM25 R@5 (parafrasis) | Stemming prefijo-5 | 0.866 |
| R@1 | Chunks sin cabecera de entidad | 0.147 |
| R@300w | Chunks por seccion con cabecera | mejor recall a igual coste de contexto |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el proyecto no entrena un modelo de lenguaje propio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el pipeline; depende del generador. Con gemma3:4b via Ollama se requiere aproximadamente la VRAM que exige ese modelo cuantizado, no especificada en la documentacion.
- GPU recomendadas: no disponibles en la informacion proporcionada. El generador extractivo por defecto no requiere GPU.
- Cabe en GPU de consumo: si, con el generador extractivo (sin GPU) o con un modelo pequeno como gemma3:4b en Ollama sobre GPU de consumo; no se detallan modelos concretos.
- Opciones de despliegue: PostgreSQL con extension pgvector, Ollama para generacion local, API HTTP propia (`ragtr_app`) con endpoints `/v1/documents/{id}`, `/v1/search` y `/v1/ask`, y CLI `ragtr` con subcomandos `ingest`, `ask` y `eval`.
- Latencia y throughput: no disponibles; la API devuelve tiempos por etapa en la respuesta, pero no se publican cifras agregadas.

## Comparativa con modelos similares

| Sistema | Enfoque | Idioma principal | Busqueda | Licencia | Pesos publicados |
|---|---|---|---|---|---|
| rag-tr | Pipeline RAG con analizador turco | Turco | Hibrida pgvector + BM25, RRF, rerank | MIT | No |
| Tutoriales RAG genericos (p. ej. basados en LangChain) | Pipeline RAG estandar | Ingles por defecto | Dense o BM25 simple | Variable | No |
| Soluciones con Zemberek para turco | Analisis morfologico | Turco | Lexica | Variable | No |
| Modelos de embedding multilingues (multilingual-e5-small) | Componente de recuperacion | Multilingue | Dense | MIT (segun el modelo) | Si |

No se dispone de comparativas con sistemas RAG turcos equivalentes con mediciones publicadas en la informacion proporcionada.

## Limitaciones y advertencias

- El corpus es completamente sintetico (municipios, empresas y electrodomesticos ficticios); el rendimiento medido no garantiza el mismo comportamiento sobre documentos reales.
- Solo soporta turco; no hay capacidades multilingues declaradas.
- No incluye pesos de modelo: es codigo y datos, por lo que la calidad final depende del generador externo configurado.
- El generador por defecto es extractivo, con respuestas menos naturales que un LLM; el modo Ollama requiere descargar y ejecutar un modelo aparte.
- Riesgo de alucinacion del generador subyacente: el pipeline mitiga con absteccion y filtrado de citas fuera de rango, pero no elimina el riesgo si el LLM ignora las reglas de sistema.
- El rerank con cross-encoder es opcional y anade latencia; no se publican cifras de latencia para evaluar el coste.
- La licencia MIT permite uso comercial, pero el aviso de la model card indica que el proyecto fue archivado por VeriPazari conservando la documentacion original; conviene verificar el estado de mantenimiento del repositorio original.
- Los documentos institucionales casi duplicados exigen que la recuperacion acierte la entidad; un fallo de recuperacion puede producir una respuesta con la cifra de otro municipio citada de forma convincente.

## Enlaces

- Hugging Face: https://huggingface.co/veripazari/rag-tr
- Repositorio original en GitHub: https://github.com/hekimcan206/rag-tr
- Plataforma VeriPazari: https://veripazari.com.tr
- ADR 0001, normalizacion lexica turca: https://github.com/hekimcan206/rag-tr/blob/main/docs/adr/0001-turkish-lexical-normalisation.md
- ADR 0002, chunking por secciones: https://github.com/hekimcan206/rag-tr/blob/main/docs/adr/0002-... (enlace truncado en la informacion disponible)
- Licencia MIT: https://github.com/hekimcan206/rag-tr/blob/main/LICENSE
- CI: https://github.com/hekimcan206/rag-tr/actions/workflows/ci.yml
- CodeQL: https://github.com/hekimcan206/rag-tr/actions/workflows/codeql.yml
