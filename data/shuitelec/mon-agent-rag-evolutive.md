# shuitelec/Mon-agent-RAG-evolutive

## Resumen

`shuitelec/Mon-agent-RAG-evolutive` no es un modelo de lenguaje en el sentido estricto, sino un repositorio de código que implementa un prototipo de sistema RAG (Retrieval-Augmented Generation) local escrito en Python 3.10+. El autor lo publica bajo el identificador `shuitelec` y lo describe como un agente RAG evolutivo que combina SQLite como almacén de texto y vectores, y Ollama como motor de inferencia local, sin depender de frameworks RAG externos (LangChain, LlamaIndex, etc.).

El sistema se apoya en dos modelos servidos por Ollama: `bge-m3` para la generación de embeddings y `qwen2.5:3b` como modelo de chat por defecto (configurable a `qwen2.5:7b` u otros). El repositorio tiene un tamaño de 0,0 GB, lo que indica que no contiene pesos de modelo, sino únicamente scripts, dependencias y documentación. La fecha de creación y actualización (diciembre de 2026) y el contador de descargas (0) sugieren un proyecto recién publicado y sin tracción.

La relevancia de este repositorio es práctica más que arquitectónica: ofrece un ejemplo mínimo y autocontenido de cómo montar un pipeline RAG con indexación incremental, notas manuales, búsqueda por similitud coseno y un modo chat, todo ello sin salir del entorno local. Es útil como referencia didáctica o como base para prototipos pequeños, aunque sus propias limitaciones declaradas lo alejan de un uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (sistema RAG orquestado; el LLM subyacente es Qwen2.5, transformer decoder-only, servido vía Ollama) |
| Parametros totales | No disponible (depende del modelo Ollama elegido; por defecto `qwen2.5:3b`, ~3.000 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo Ollama configurado; no documentada en la model card) |
| Tipos de cuantizacion | No disponible (gestionada por Ollama según la etiqueta del modelo, p. ej. Q4_K_M por defecto) |
| Idiomas soportados | No disponible (los ejemplos de la documentación están en francés; el modelo Qwen2.5 soporta multilingüe, pero no se declara en la ficha) |
| Licencia | No disponible |
| Formato de pesos | No aplica (el repo no contiene pesos; los modelos se descargan vía `ollama pull`) |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo. Implementa un pipeline RAG con las siguientes piezas: un ingestador de documentos (TXT/MD en UTF-8 y PDF con extracción de texto, requiriendo OCR externo para PDFs de imagen), un vectorizador que llama al endpoint `/api/embed` de Ollama con `bge-m3`, un almacén SQLite que guarda texto y vectores en claro, y un recuperador que realiza búsqueda coseno exhaustiva sobre todos los vectores almacenados. El módulo de generación invoca `/api/chat` de Ollama con el modelo configurado (por defecto `qwen2.5:3b`).

La indexación es incremental: los documentos no modificados no se re-vectorizan, y una nota con el mismo título reemplaza la versión anterior. El sistema incorpora consignas de protección contra inyección documental en el prompt, aunque el autor reconoce que reducen el riesgo sin eliminarlo. No hay fine-tuning, RLHF ni DPO asociados al repositorio; toda la capacidad generativa proviene del modelo Ollama subyacente. La configuración se controla por flags globales (`--db`, `--chat-model`) y variables de entorno (`OLLAMA_URL`, `RAG_EMBED_MODEL`, `RAG_CHAT_MODEL`), y `ask`/`chat` aceptan `--top-k` (1 a 10) y `--min-score` (por defecto 0,30).

## Capacidades

- Ingesta de documentos locales en TXT y MD (UTF-8) y PDF con capa de texto; PDFs de imagen requieren OCR externo.
- Indexación incremental con detección de documentos sin cambios para evitar re-vectorización.
- Búsqueda por similitud coseno exhaustiva sobre el corpus indexado, con umbral de puntuación configurable (`--min-score`, por defecto 0,30) y número de fragmentos recuperados (`--top-k`, 1 a 10).
- Generación de respuestas aumentadas con los fragmentos recuperados, usando el endpoint `/api/chat` de Ollama.
- Modo `ask` para una pregunta puntual y modo `chat` interactivo; cada pregunta del modo chat se procesa de forma independiente, sin memoria conversacional.
- Gestión de notas manuales mediante `note`, `list` y `remove`, con reemplazo automático por título.
- Configuración de modelo de embeddings y de chat por variables de entorno o flags.
- Sin soporte declarado de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking.
- Pruebas unitarias con `python -m unittest -v` contra un motor simulado.

## Casos de uso

- Base de conocimiento interna de pequeño tamaño: indexar manuales, políticas o documentación de proyecto en TXT/MD y consultarlos en lenguaje natural mediante `ask`, aprovechando la indexación incremental para mantener el corpus actualizado sin re-vectorizar todo.
- Asistente de consulta sobre documentación técnica local: un equipo puede ingerir READMEs y guías en PDF con capa de texto y lanzar preguntas puntuales sin enviar datos a servicios externos, ya que todo el pipeline corre contra un servidor Ollama local.
- Prototipo didáctico de RAG: el repositorio sirve como referencia mínima para entender las piezas de un pipeline RAG (ingesta, embeddings, almacén vectorial, recuperación, generación) sin la complejidad de un framework completo.
- Anotación y recuperación de notas operativas: usar `note` para registrar procedimientos (por ejemplo, calendarios de copias de seguridad) y recuperarlos después con `ask`, con reemplazo automático de versiones obsoletas por título.
- Entorno de pruebas aislado o air-gapped: al no requerir conexión externa cuando el servidor Ollama es local, encaja en escenarios con restricciones de red donde no se permite enviar documentos a APIs en la nube.
- Validación de umbrales de recuperación: calibrar `--min-score` y `--top-k` sobre un corpus concreto antes de migrar a una solución con índice vectorial especializado, usando este prototipo como banco de pruebas.
- Automatización de consultas puntuales en scripts: el modo `ask` no interactivo permite invocarlo desde tareas programadas o scripts de shell para responder preguntas sobre un corpus fijo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; depende del modelo Ollama. Con `qwen2.5:3b` cuantizado a Q4, el consumo típico ronda los 2-3 GB de VRAM, pero este dato no está confirmado en la documentación del repositorio.
- GPU recomendadas: no disponibles en la información proporcionada. Al delegar la inferencia en Ollama, el modelo puede ejecutarse en CPU o en GPU compatibles con Ollama.
- Cabe en GPU de consumo: previsiblemente sí con `qwen2.5:3b` en configuraciones cuantizadas, pero no se documenta en la ficha.
- Opciones de despliegue: Ollama (obligatorio, endpoints `/api/embed` y `/api/chat`), Python 3.10+ y SQLite. No se mencionan vLLM, llama.cpp directo, TGI ni Ollama alternativo.
- Latencia y throughput: no disponibles. El autor advierte que los modelos y el contexto consumen recursos variables.
- Almacenamiento: SQLite guarda texto y vectores en claro; el tamaño del repo es 0,0 GB porque no incluye pesos.

## Comparativa con modelos similares

| Sistema | Tipo | Modelo subyacente | Almacén vectorial | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shuitelec/Mon-agent-RAG-evolutive | Prototipo RAG local | Ollama (`qwen2.5:3b` por defecto, `bge-m3` para embeddings) | SQLite con búsqueda coseno exhaustiva | No disponible | Hugging Face, 0 descargas |
| LangChain + Chroma/FAISS | Framework RAG | Cualquiera vía integración | Índice vectorial especializado | Apache 2.0 (LangChain) | Amplia adopción |
| LlamaIndex | Framework RAG | Cualquiera vía integración | Múltiples backends | MIT | Amplia adopción |
| PrivateGPT | Aplicación RAG local | Modelos locales vía llama.cpp | Chroma/FAISS | Apache 2.0 | Repositorio público |

La comparativa se limita a alternativas de la misma categoría (sistemas RAG locales). No se dispone de datos de rendimiento comparables para este repositorio.

## Limitaciones y advertencias

- Prototipo mono-usuario, sin interfaz web y sin conexión a la landing page; no apto para despliegues multiusuario.
- El modo chat procesa cada pregunta de forma independiente: no hay memoria conversacional multi-turno.
- Búsqueda coseno exhaustiva sobre todos los vectores; adecuada solo para corpus pequeños o medianos. Para corpus grandes se recomienda un índice vectorial especializado.
- SQLite almacena texto y vectores en claro: es necesario restringir el acceso al directorio y realizar copias de seguridad de la base.
- Solo debe usarse un servidor Ollama de confianza; un servidor remoto recibirá los extractos y las preguntas. Con servidor y modelos locales no hay envío externo.
- El umbral de puntuación y las referencias recuperadas no garantizan la veracidad: hay que verificar las fuentes. Las consignas contra inyección documental reducen el riesgo sin eliminarlo.
- El modelo no ejecuta comandos ni aprende de sus respuestas.
- Las notas se consideran validadas por el usuario que las añade; no hay validación factual automática. Una corrección debe reemplazar o eliminar también las fuentes obsoletas.
- Cambiar el modelo de embeddings, su URL o la segmentación exige crear una base nueva y reindexar; si el modelo de embeddings se actualiza bajo el mismo nombre, también hay que reindexar manualmente.
- Los PDFs de imagen requieren extracción OCR externa; solo se admiten TXT/MD en UTF-8.
- El funcionamiento con un modelo Ollama real no fue probado en el entorno de creación; las pruebas unitarias usan un motor simulado.
- Licencia no disponible: no se puede confirmar si se permite uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/shuitelec/Mon-agent-RAG-evolutive
- Descarga de Ollama: https://ollama.com/download
- Documentación API de embeddings de Ollama: https://docs.ollama.com/api/embed
- Documentación API de chat de Ollama: https://docs.ollama.com/api/chat
