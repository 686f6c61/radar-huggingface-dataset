# suato/pharmacopilot

## Resumen

PharmaCopilot es un sistema de generacion aumentada por recuperacion (RAG) con arquitectura agentica orientado a asesoramiento regulatorio farmaceutico, concretamente en el ambito de las Buenas Practicas de Fabricacion (CPOB/GMP) y de las guias ICH. Lo desarrolla el usuario `suato` como proyecto final del AI Engineering Bootcamp Batch 14 de Ruangguru, con una iteracion fechada el 19 de diciembre de 2026 que anade ingestion automatica de documentos nuevos y consulta mediante un agente.

No se trata de un modelo de pesos publicados, sino de un pipeline de codigo: extrae texto de PDF con pymupdf4llm, trocea por encabezados Markdown, genera embeddings con NVIDIA llama-text-embed-v2 (1024 dimensiones, similitud coseno) servidos de forma integrada por Pinecone y responde con Gemini 3.1 Flash-Lite a temperatura 0.1, citando fuente y pagina. El repositorio no contiene ningun archivo de pesos (tamano de 0.0 GB), por lo que no hay parametros, contexto ni cuantizaciones propias que reportar.

Su relevancia es practica: demuestra un patron completo de ingestion automatica de documentos regulatorios hacia una base vectorial y consulta agentica con citas trazables, un requisito habitual en entornos de calidad farmaceutica donde cada afirmacion debe poder auditarse contra el documento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de lenguaje propio: pipeline RAG agentico (extraccion PDF, chunking por encabezados, embeddings y agente sobre LLM externo) |
| Parametros totales | No disponible (el repo no publica pesos; tamano del repositorio: 0.0 GB) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible para el sistema; depende del modelo Gemini 3.1 Flash-Lite empleado como generador |
| Tipos de cuantizacion | No disponible (el LLM se consume via API, no se distribuye cuantizado) |
| Idiomas soportados | Indonesia (id) e ingles (en), segun los metadatos de la model card |
| Licencia | MIT |
| Formato de pesos | No disponible (no se distribuyen pesos; el codigo usa Python, requirements.txt y documentos PDF/Markdown) |

Configuracion tecnica del pipeline, segun la model card:

| Componente | Valor |
|---|---|
| Extraccion | pymupdf4llm, conversion de PDF a Markdown por pagina |
| Chunking | Por encabezado Markdown; corte adicional a 1500 caracteres con solapamiento de 150; secciones menores de 200 caracteres se fusionan con la siguiente; se conservan titulo de seccion y numero de pagina |
| Embedding | NVIDIA llama-text-embed-v2, 1024 dimensiones, metrica coseno, ejecutado por Pinecone |
| Indice | `pharmacopilot-knowledge-base` en Pinecone (debe existir previamente; el codigo no crea, modifica ni borra indices) |
| Metadatos almacenados | Nombre de archivo, tamano de archivo y tipo de archivo |
| Generador | Gemini 3.1 Flash-Lite, temperature 0.1 |
| Patron de recuperacion | Busqueda iterativa por parte del agente, con posibilidad de varias consultas |
| Interfaz | Aplicacion Gradio con dos pestanas: consulta y gestion de documentos |
| Corpus inicial | ICH Q1A(R2), 23 paginas, 82 chunks, 18 s; ICH Q2(R2), 35 paginas, 125 chunks, 22 s; total 207 vectores |

## Arquitectura y entrenamiento

La arquitectura es un flujo de dos procesos desacoplados. El primero, en `ingest.py`, convierte cada PDF a Markdown pagina a pagina, divide el texto respetando la jerarquia de encabezados con reglas de tamano (1500 caracteres maximos por fragmento con solapamiento de 150, fusion de fragmentos inferiores a 200 caracteres), genera embeddings de 1024 dimensiones mediante la integracion de Pinecone con llama-text-embed-v2 y hace upsert en el indice, omitiendo los archivos ya procesados. El segundo, en `agent.py`, expone una herramienta de busqueda en Pinecone a Gemini 3.1 Flash-Lite, que decide por si mismo cuantas consultas realizar y devuelve la respuesta con citas numeradas `[n]` y el numero de pagina asociado.

No hay entrenamiento ni ajuste fino: no se publican tokens de entrenamiento, composicion de dataset, RLHF ni DPO, porque el sistema delega toda la capacidad linguistica en el modelo Gemini servido como API. La innovacion tecnica destacable es de ingenieria mas que de modelado: la ingestion automatica disparada al subir un documento en la pestana de Gradio, la chunking guiada por estructura de encabezados (adecuada para guias regulatorias densamente seccionadas) y la inclusion de pagina y seccion como metadatos, lo que permite citar con precision. El repositorio incluye ademas `v1_faiss/`, un archivo de la primera version basada en FAISS con cinco documentos regulatorios.

Datos de evaluacion publicados: una prueba manual con la pregunta "Apa saja karakteristik validasi prosedur analitik menurut ICH Q2(R2)?" devolvio especificidad/selectividad, exactitud, precision, rango reportable, linealidad, DL y QL, con citas a ICH Q2(R2) paginas 5, 7, 8, 29 y 34. Hit@5 y MRR no se han recalculado para la version Pinecone porque el conjunto de 30 preguntas de evaluacion se construyo para la version FAISS.

## Capacidades

- Extraccion automatica de texto desde PDF regulatorios a Markdown estructurado por paginas.
- Troceado guiado por encabezados, pensado para guias ICH y documentos normativos.
- Ingestion incremental a Pinecone con omision de archivos ya cargados y metadatos de archivo.
- Recuperacion iterativa: el agente puede lanzar varias consultas de busqueda antes de responder.
- Respuesta citada con numero de fuente y pagina para cada afirmacion relevante.
- Interfaz web con pestana de consulta y pestana de carga de documentos con ingestion automatica.
- Vigilancia de carpeta local (`ingest.ingest_folder`) para procesar documentos nuevos por lotes.
- Multilingue en indonesio e ingles a nivel de corpus y metadatos.
- No dispone de tool calling generico fuera del buscador de Pinecone, ni de capacidades de vision, audio o ejecucion de codigo.

## Casos de uso

- Respuesta a preguntas de calidad farmaceutica: un analista del departamento de QC pregunta por los requisitos de validacion de procedimientos analiticos y recibe la lista de caracteristicas con citas a ICH Q2(R2) y pagina concreta, lo que acorta la busqueda manual en guias de decenas de paginas.
- Auditoria y trazabilidad documental: al devolver siempre `[n]` mas numero de pagina, las respuestas pueden verificarse contra el PDF original antes de incorporarse a un expediente.
- Onboarding de personal tecnico: sirve como asistente de consulta sobre CPOB/GMP e ICH para personal nuevo que necesita localizar requisitos sin conocer la estructura de las guias.
- Gestion documental incremental: cualquier documento regulatorio nuevo se sube desde la pestana de Gradio y se indexa automaticamente hasta quedar consultable, sin pasos manuales intermedios.
- Preparacion de expedientes de registro: recopilacion rapida de referencias a secciones concretas de guias ICH para respaldar apartados de documentacion tecnica.
- Prototipo academico de RAG agentico: el codigo separa ingestion, agente y aplicacion en tres archivos (`ingest.py`, `agent.py`, `app.py`), lo que facilita su uso como referencia para ensenar el patron agente-herramienta-base vectorial.
- Prototipado interno en entornos controlados: el pipeline puede apuntarse a un indice y una API de Gemini propios, de modo que el equipo mantiene el control sobre los documentos que se indexan y el proveedor del LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica evidencia experimental es cualitativa y consiste en la respuesta a una pregunta de prueba sobre ICH Q2(R2), descrita en la seccion anterior. La model card indica explicitamente que Hit@5 y MRR no se han recalculado para la version con Pinecone y que los resultados de FAISS archivados en `v1_faiss/` no son validos para esta version.

Metricas operativas declaradas en la ingestion inicial (Google Colab, 19 de diciembre de 2026):

| Documento | Paginas | Chunks | Tiempo de ingestion |
|---|---|---|---|
| ICH Q1A(R2) Stability Testing of New Drug Substances and Products | 23 | 82 | 18 s |
| ICH Q2(R2) Validation of Analytical Procedures | 35 | 125 | 22 s |
| Total | 58 | 207 | 40 s (suma de los dos procesos) |

## Requisitos de hardware

- No se necesita GPU local para la inferencia: Gemini 3.1 Flash-Lite se consume via API de Google y los embeddings se calculan dentro de Pinecone como embedding integrado.
- La ejecucion local se limita a Python, pymupdf4llm y Gradio; el procesamiento de PDFs y el chunking son ligeros en CPU y memoria. No se publican requisitos de RAM, VRAM ni version de Python mas alla de `requirements.txt`.
- Almacenamiento: el repositorio pesa 0.0 GB y el indice vectorial remoto aloja 207 vectores en el estado inicial, por lo que el espacio en disco es minimo.
- GPU recomendadas: no aplica. Si se quisiera sustituir el embedding integrado por un modelo local, los requisitos serian los de llama-text-embed-v2, no disponibles en la informacion proporcionada.
- Opciones de despliegue: ejecucion directa con `python app.py` y la interfaz Gradio; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado que no existen pesos del modelo en el repositorio.
- Latencia y throughput: no se publican mediciones de latencia ni de preguntas por segundo. Los unicos tiempos conocidos son los de ingestion (18 s y 22 s para los dos PDF).
- Dependencias de infraestructura: servicio de Pinecone con el indice `pharmacopilot-knowledge-base` creado previamente (1024 dimensiones, metrica coseno) y claves `GOOGLE_API_KEY` y `PINECONE_API_KEY`, mas la variable `PINECONE_NAMESPACE`. Si la configuracion del indice no coincide con la esperada, el codigo se detiene antes de escribir cualquier dato.

## Comparativa con modelos similares

El repositorio no distribuye un modelo de pesos, por lo que la comparacion se realiza frente a patrones equivalentes de RAG agentico sobre bases vectoriales gestionadas.

| Sistema | Modelo generador | Embedding | Base vectorial | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| suato/pharmacopilot | Gemini 3.1 Flash-Lite (API) | NVIDIA llama-text-embed-v2, 1024 dim, integrado | Pinecone gestionado | MIT | Hugging Face: https://huggingface.co/suato/pharmacopilot |
| suato/pharmacopilot v1_faiss (archivado) | No especificado en la informacion | No disponible | FAISS local | MIT (mismo repositorio) | Incluido en la carpeta `v1_faiss/` del mismo repositorio |
| Vector stores con embedding propio (clase generica: Pinecone con integraciones LLM) | Cualquiera compatible con API | Embeddings del proveedor del vector store | Gestionado | Variable segun proveedor | No disponible (no se cita un proyecto concreto) |
| Frameworks de agentes RAG en codigo abierto (clase generica: p. ej. agentes con herramienta de recuperacion sobre vector store) | Configurable por el usuario | Configurable por el usuario | Gestionado o local | Variable segun framework | No disponible (no se cita un proyecto concreto) |

Datos comparativos como parametros, longitud de contexto o rendimiento absoluto no aplican del mismo modo a un pipeline, y no hay cifras publicadas que permitan comparar PharmaCopilot con otros sistemas de asesoramiento regulatorio farmaceutico. No disponible.

## Limitaciones y advertencias

- Las respuestas deben comprobarse siempre contra el documento original y frente al SOP de la empresa antes de tomar decisiones de calidad; la model card lo advierte de forma explicita.
- Corpus reducido: el indice arranca con 207 vectores procedentes de solo dos guias ICH, lo que limita la cobertura de preguntas fuera de Q1A(R2) y Q2(R2).
- El propio autor indica que no se han recalculado Hit@5 y MRR para la version con Pinecone y que las metricas de FAISS no son representativas de esta version, por lo que la calidad de recuperacion no esta cuantificada.
- Farmakope Indonesia y USP no estan en el repositorio porque tienen licencia; las consultas que dependan de esas fuentes quedaran sin respuesta fundamentada.
- No hay informacion sobre sesgos del modelo generador ni sobre tasas de alucinacion medidas. El riesgo de alucinacion persiste porque el LLM se ejecuta a temperatura 0.1 pero sin mecanismo de verificacion automatica de las citas.
- El agente depende de dos servicios externos de pago y con limite de cuota: la API de Google (Gemini) y Pinecone; una caida o un error de credenciales deja el sistema inutilizable.
- La infraestructura del indice es un requisito previo rigido: el codigo no crea ni migra indices y aborta si la configuracion no coincide, lo que exige aprovisionamiento manual.
- El repo no fija versiones de modelos ni de dependencias mas alla de `requirements.txt`, de modo que cambios en la API de Gemini o en el modelo de embedding integrado pueden alterar el comportamiento en el futuro.
- La documentacion y los ejemplos estan redactados en indonesio; la interfaz y los flujos de ingestion estan pensados para ese idioma y para ingles, con corpus cargado de guias ICH.
- Uso comercial: la licencia del codigo es MIT, pero el uso de los modelos y servicios de terceros (Gemini y Pinecone) queda sujeto a sus propios terminos, no evaluados en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/suato/pharmacopilot
- Documentacion de Pinecone (vector store utilizado): https://docs.pinecone.io/
- Guia ICH Q1A(R2) (documento ingestado): https://www.ich.org/
- Guia ICH Q2(R2) (documento ingestado): https://www.ich.org/
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, demos ni repositorios independientes.
