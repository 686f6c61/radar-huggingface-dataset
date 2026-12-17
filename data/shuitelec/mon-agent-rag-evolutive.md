# shuitelec/Mon-agent-RAG-evolutive

## Resumen

`shuitelec/Mon-agent-RAG-evolutive` no es un modelo de lenguaje en sentido estricto, sino un repositorio que empaqueta una aplicación de demostración de RAG (retrieval-augmented generation) local. El autor, `shuitelec`, publica una versión 2.0 de una aplicación web que combina FastAPI, un agente en Python, SQLite como almacén vectorial y Ollama como runtime de inferencia local. El repositorio no contiene pesos de modelo: su tamaño es de 0,0 GB y el pipeline no está declarado.

La aplicación permite importar documentos (PDF textual, TXT UTF-8 y Markdown UTF-8, hasta 10 MiB), fragmentarlos, vectorizarlos con un modelo de embeddings y consultarlos mediante un LLM servido por Ollama. Por defecto emplea `qwen2.5:3b` como modelo de chat y `bge-m3` como modelo de embeddings, ambos descargados aparte mediante `ollama pull`. Los datos y el índice permanecen en local en un fichero SQLite (`memoire_rag.sqlite3`), sin dependencia de APIs externas.

Su relevancia es la de un ejemplo reproducible de arquitectura RAG completamente local y de bajo coste, útil como punto de partida para prototipos en un solo equipo. El autor advierte explícitamente de que está diseñado para un único usuario de confianza en `localhost`, sin autenticación ni control de acceso, y de que la búsqueda recorre los vectores en memoria Python, por lo que solo es adecuada para corpus modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de aplicación RAG (FastAPI + agente Python + SQLite + Ollama). No contiene pesos de modelo |
| Parametros totales | No disponible (el LLM por defecto es `qwen2.5:3b`, servido por Ollama; los pesos no forman parte del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del modelo de chat configurado en Ollama; por defecto `qwen2.5:3b`) |
| Tipos de cuantizacion | No disponible en el repo; depende de la cuantización con la que Ollama sirva el modelo (por defecto, la de la etiqueta `qwen2.5:3b`) |
| Idiomas soportados | No disponibles de forma explícita; la interfaz y la documentación están en francés y el ejemplo incluido (`documents/exemple.txt`) también |
| Licencia | No disponible |
| Formato de pesos | No aplica: el repo no distribuye pesos. El índice se almacena en SQLite (`memoire_rag.sqlite3`) |

## Arquitectura y entrenamiento

El repositorio no entrena ni distribuye un modelo. Lo que describe es una arquitectura de aplicación: `Navegador → FastAPI → AgentRAG → SQLite + Ollama → respuesta y fuentes`. El backend expone rutas `GET /api/status`, `GET /api/sources`, `POST /api/ask`, `POST /api/upload`, `POST /api/note` y `POST /api/remove`; las peticiones POST exigen la cabecera `X-RAG-Local: 1` y una longitud de contenido. El frontend es una landing page responsive con JavaScript nativo.

El flujo de ingesta extrae pasajes del documento, los vectoriza con el modelo de embeddings configurado (`bge-m3` por defecto) y los persiste en SQLite. La consulta recupera fragmentos por similitud vectorial y los pasa al modelo de chat (`qwen2.5:3b` por defecto) junto con la pregunta, devolviendo respuesta, extractos y referencias. El autor subraya que las puntuaciones son similitudes y no probabilidades de veracidad. La reindexación es incremental: un fichero sin cambios no se vectoriza de nuevo y una indexación fallida conserva la versión anterior. Existe también una CLI (`python agent_rag.py ingest|list|chat`) y variables de entorno `RAG_DB`, `OLLAMA_URL`, `RAG_CHAT_MODEL` y `RAG_EMBED_MODEL`.

## Capacidades

- Ingesta de documentos PDF textuales, TXT UTF-8 y Markdown UTF-8 con un límite de 10 MiB por fichero.
- Fragmentación y vectorización local de los documentos importados.
- Consulta en lenguaje natural con recuperación de pasajes y devolución de fuentes y referencias.
- Gestión de notas añadidas manualmente tras validación, con corrección por título.
- Reindexación incremental y conservación de la versión previa ante fallos de indexación.
- Eliminación de fuentes de la biblioteca (borra sus fragmentos del índice, no los ficheros originales).
- Persistencia de conocimiento en SQLite entre reinicios; el historial visual de la conversación no persiste.
- API HTTP local con rutas para estado, fuentes, pregunta, subida, nota y borrado.
- CLI para ingesta, listado y chat.
- No incluye visión, audio, tool calling, agentes multi-paso ni modo de razonamiento extendido.
- No se indica soporte multilingüe explícito más allá del modelo subyacente elegido en Ollama.

## Casos de uso

- Prototipo de asistente documental en un equipo pequeño: se importan manuales o notas internas y se consultan en lenguaje natural con referencias a los pasajes recuperados, todo en local sin coste de API.
- Búsqueda semántica sobre una base de conocimiento acotada: la búsqueda vectorial en SQLite en memoria Python es suficiente para corpus de decenas o cientos de documentos, según el propio autor.
- Demostración docente de una arquitectura RAG completa: el repositorio muestra de extremo a extremo ingesta, embeddings, recuperación, generación y trazabilidad de fuentes con FastAPI, SQLite y Ollama.
- Base para un asistente de consulta sobre normativa o documentación técnica: se sustituye el modelo de chat por uno mayor en Ollama y se mantiene el mismo pipeline de ingesta y recuperación.
- Punto de partida para añadir capas propias: la API HTTP documentada permite integrar el agente en un frontend o en un script interno sin tocar el núcleo del RAG.
- Evaluación comparativa de modelos de embeddings: al ser `RAG_EMBED_MODEL` configurable, permite probar `bge-m3` frente a alternativas sobre el mismo corpus, siempre creando una base nueva para no mezclar modelos.
- Migración desde la versión 1: el autor documenta cómo reutilizar una base SQLite de la V1 copiándola como `memoire_rag.sqlite3` y manteniendo las mismas URL y modelo de vectorización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene un modelo propio ni métricas de evaluación del pipeline RAG; los tests incluidos (`python -m unittest -v`) usan un motor simulado y no descargan modelos.

## Requisitos de hardware

- VRAM: no disponible en el repositorio. Depende del modelo servido por Ollama; con el valor por defecto `qwen2.5:3b` cuantizado, la inferencia cabe en GPUs de consumo, aunque el autor no publica cifras.
- GPU recomendadas: no disponible. El diseño es compatible con ejecución en CPU mediante Ollama, sin requisitos de GPU documentados.
- Cabe en GPU de consumo: previsiblemente sí con `qwen2.5:3b` cuantizado, pero no hay datos publicados en la información disponible.
- Despliegue: Ollama para los modelos, FastAPI con Uvicorn (`python -m uvicorn app:app --host 127.0.0.1 --port 8000`) para el servidor, SQLite para el índice. Un solo worker y un solo usuario de confianza en localhost.
- Latencia y throughput: no disponible. El autor advierte de que la búsqueda recorre los vectores en memoria Python, adecuada para corpus modestos y no para producción a gran escala.
- Requisitos de entorno: Python 3.10 o superior recomendado, entorno virtual con `requirements.txt`, y conexión a Internet solo para la instalación inicial y la descarga de modelos con `ollama pull`.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo y no se han proporcionado alternativas comparables en la información disponible. Como referencia interna, el propio autor cita la versión 1 del mismo proyecto (`mon-agent-rag-evolutive` V1), con la que la V2 mantiene compatibilidad de base SQLite si se conservan las mismas URL y modelo de vectorización.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, no se entrena y no tiene licencia declarada en la información disponible; cualquier uso comercial depende de los términos del repositorio y de los modelos descargados por separado (`qwen2.5:3b`, `bge-m3`).
- Diseñado para un único usuario de confianza en `localhost` y un solo worker; sin autenticación, sin control de acceso por usuario, sin cifrado de base y sin protección completa frente a ficheros hostiles.
- No debe exponerse a Internet ni a una red compartida.
- Riesgo de inyección de instrucciones y de errores del modelo: el autor advierte de que el LLM puede equivocarse o seguir instrucciones maliciosas contenidas en los documentos, y recomienda no confiarle acciones automáticas y usar solo documentos fiables.
- Los PDF escaneados sin capa de texto no se admiten.
- La búsqueda vectorial se hace en memoria Python sobre SQLite: no escala a grandes corpus ni a producción.
- La eliminación del índice no equivale a un borrado seguro de datos o copias de seguridad.
- Los ficheros importados se conservan como fragmentos y vectores, no como ficheros originales.
- Las preguntas son independientes y el historial visual desaparece al recargar; solo persisten las notas y el índice.
- No se debe cambiar el modelo de vectorización sobre una base existente: hay que crear una base nueva y reindexar.
- Conviene evitar operaciones CLI simultáneas al servidor.
- La integración real con Ollama y el uso gráfico en el equipo del usuario quedan por verificar según el propio autor; los tests usan un motor simulado.
- La "evolución" del nombre se refiere a las notas y conocimientos documentales, no a los pesos del modelo ni a un aprendizaje autónomo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/shuitelec/Mon-agent-RAG-evolutive
- Ollama (descarga): https://ollama.com/download
- Modelo de chat por defecto: `qwen2.5:3b` mediante `ollama pull qwen2.5:3b`
- Modelo de embeddings por defecto: `bge-m3` mediante `ollama pull bge-m3`
- Aplicación local de demostración: http://127.0.0.1:8000/ (tras ejecutar el servidor)
