# suwannews/CODA

## Resumen

CODA (Clever Office Desking Assistant) es una aplicación de chat generativa de tipo RAG extractivo, publicada por el autor `suwannews` bajo el identificador `suwannews/CODA` en Hugging Face. El repositorio contiene el código fuente del asistente que se ejecuta en el servidor de Suwan News (swn.kr), junto con MARCH, un motor de predicción de béisbol de la KBO, y la API REST que expone ambos servicios. La librería declarada es `sentence-transformers` y el idioma soportado es únicamente coreano (ko).

Su principio de diseño es "no inventar nada sin evidencia": las respuestas se construyen seleccionando y combinando frases originales del corpus de entrenamiento y, cuando no se encuentra evidencia, el sistema lo indica explícitamente. La ruta de generación neuronal libre está desactivada por defecto, salvo en el modo creativo, cuya salida se etiqueta como tal. El pipeline combina búsqueda híbrida SBERT (768 dimensiones, modelo `jhgan/ko-sbert-nli`) con BM25 mediante fusión RRF, reranking con un cross-encoder propio y umbrales de coseno definidos (0,30 para evidencia general, 0,60 para resúmenes de noticias y 0,75 para chit-chat extractivo).

Es relevante ahora porque ejemplifica un patrón de despliegue RAG puramente en CPU, sin GPU, con ingesta incremental de material de entrenamiento sin reentrenar el modelo de lenguaje, trazabilidad visual de cada paso del pipeline y una arquitectura de servicios separados (UI, API y motor de predicción) expuesta mediante proxy inverso nginx y DNS en Cloudflare. Los pesos y artefactos principales son un corpus de frases en pickle con sus embeddings, un modelo de lenguaje LSTM + Attention a nivel de palabra en Keras/ONNX (desactivado por defecto) y un reranker cross-encoder entrenado internamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline RAG extractivo híbrido: SBERT (768 dim) + BM25 con fusión RRF + cross-encoder reranker; modelo de lenguaje auxiliar LSTM + Attention a nivel de palabra (desactivado por defecto) |
| Parámetros totales | No disponible para el pipeline completo; el modelo de embeddings referenciado (`jhgan/ko-sbert-nli`) tiene 768 dimensiones de salida |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible; la ventana efectiva depende del modelo de embeddings y del tamaño del corpus recuperado |
| Tipos de cuantización | No disponible; inferencia en CPU con onnxruntime 1.23.2 |
| Idiomas soportados | Coreano (ko) |
| Licencia | LGPL-2.1 |
| Formato de pesos | No disponible de forma explícita; artefactos en pickle (corpus y embeddings), Keras `.keras` y ONNX `.onnx` para el modelo de lenguaje |

## Arquitectura y entrenamiento

CODA no es un transformer generativo monolítico, sino un sistema de recuperación y ensamblaje de respuestas. El pipeline, invocado tanto desde el manejador de chat de `coda.py` como desde `coda_api.do_chat`, procesa cada pregunta en siete etapas: análisis de entrada (eliminación de marcadores de voz, adjuntos y fotos), detección del nivel de habla (honorífico frente a casual, con correspondencia de formas de tratamiento y terminaciones), reescritura de la consulta con los términos temáticos de la pregunta anterior cuando hay referencia anafórica, selección de ruta (FAQ estática, aplicaciones integradas, búsqueda web o de música, ensamblaje de código, modo creativo, resumen de noticias basado en evidencia, chit-chat extractivo, saludo o aviso de ausencia de evidencia), búsqueda híbrida, ensamblaje de la respuesta y diagrama de flujo en tiempo real (`core/trace`).

La búsqueda híbrida codifica conjuntamente la consulta original, una consulta normalizada y variantes ortográficas en coreano e inglés, tomando la mejor puntuación por frase; combina SBERT con BM25 (tokens sin partículas) mediante RRF, reordena las diez mejores con un cross-encoder propio (`reranker/coda-rerank-current`) y, en preguntas parafraseadas, integra `bge-reranker-v2-m3`; además colapsa frases casi duplicadas con contención de 3-gramas de caracteres igual o superior a 0,8. El ensamblaje de la respuesta teje las frases originales recuperadas en una frase clave más una lista de evidencias, sin generación libre. El corpus de entrenamiento (`sbert_corpus.pickle`) contiene noticias, datos públicos, literatura, artículos y preguntas de chit-chat, con sus embeddings correspondientes en `sbert_embeddings.pickle`. La ingesta incrementa el corpus sin reentrenar: limpieza de HTML, segmentación de frases, filtro de higiene (primera persona, restos de tablas, frases excesivamente largas), restauración de espaciado, deduplicación, staging y codificación únicamente de las frases nuevas en el volcado. El análisis morfológico usa kiwipiepy (Kiwi, Apache-2.0) mediante el adaptador `nlp/morph.py`, y el OCR usa EasyOCR 1.7.2 en un proceso residente aparte con torch 2.10.

## Capacidades

- Generación de respuestas extractivas en coreano basadas exclusivamente en evidencia del corpus, con aviso explícito cuando no hay evidencia.
- Búsqueda híbrida léxica (BM25) y semántica (SBERT de 768 dimensiones) con reranking por cross-encoder.
- Reescritura de consultas con contexto de turnos anteriores para resolver referencias anafóricas.
- Detección automática del nivel de habla (honorífico o casual) y adecuación de la forma de tratamiento y de la terminación de las respuestas.
- Recuperación de las diez mejores candidatas y colapso de frases casi duplicadas para evitar redundancia.
- Chit-chat extractivo con umbral de coseno de 0,75 y tabla `chitchat_qa.json` de pregunta a lista de respuestas.
- Resúmenes de noticias basados en evidencia con umbral de coseno de 0,60.
- Modo creativo mediante generación neuronal libre, etiquetado explícitamente como "creative".
- Integración con FAQ estática y aplicaciones internas (indicadores económicos, seguro de comercio, música, búsqueda web, ensamblaje de código).
- OCR de imágenes mediante EasyOCR para procesar adjuntos y fotos de cámara.
- Exposición de servicios mediante API REST (tornado 6.5.5) en el puerto 8510 y dominio coda-api.swn.kr.
- MARCH: motor de predicción de béisbol de la KBO servido en el puerto 8502 y dominio march.swn.kr.
- Autenticación mediante OAuth2 de WordPress (`wp_oauth.py`) con sesiones en disco y cookies.
- Ingesta automática desde WordPress (plugin `sw-coda-ingest`) y GnuBoard (maru.or.kr), además de la ruta `/v1/ingest/precomputed` para embeddings precalculados.
- Limpieza nocturna programada a las 00:00 mediante `coda_nightly_retrain.sh`, limitada a 6 núcleos.

## Casos de uso

- Atención al cliente en coreano sobre noticias y datos públicos: el sistema responde citando frases literales del corpus y declara la ausencia de evidencia cuando la consulta queda por debajo del umbral de coseno de 0,30, lo que reduce el riesgo de afirmaciones inventadas en entornos informativos.
- Resúmenes de actualidad para redacción periodística: con un umbral de 0,60, CODA reúne las frases más relevantes del corpus de noticias y las devuelve como lista de evidencias que el redactor puede verificar manualmente.
- Sistemas RAG sobre corpus propios en coreano: el servidor expone endpoints para ingerir material desde WordPress o GnuBoard, además de `/v1/ingest/precomputed` para volúmenes grandes, de modo que un equipo puede añadir documentación sin reentrenar ningún modelo.
- Asistente de mesa de ayuda con autenticación corporativa: la combinación de OAuth2 de WordPress, sesiones persistidas en `data/oauth_sessions/` y carpetas por miembro (`user_data/<member key>`) permite separar historiales y cuadernos de informes por usuario.
- Extracción de texto de documentos escaneados y fotos de cámara: EasyOCR 1.7.2 procesa las imágenes adjuntas antes de la recuperación, de modo que las consultas originadas en fotos entran en el mismo pipeline de búsqueda híbrida.
- Despliegue en servidores sin GPU: todo el pipeline (SBERT, BM25, cross-encoder, OCR y el modelo LSTM auxiliar) se ejecuta en CPU con onnxruntime 1.23.2 y TensorFlow 2.21.0, lo que abarata la operación en entornos de baja carga.
- Predicción deportiva de la KBO: el servicio MARCH, en el puerto 8502, expone el motor de predicción de béisbol coreano como interfaz Streamlit separada de CODA.
- Trazabilidad y auditoría de respuestas: `core/trace` dibuja cada paso del pipeline en pantalla y lo pliega en una línea tras la respuesta, lo que permite revisar qué fase generó cada respuesta en casos de error.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB. El entorno de ejecución declarado es exclusivamente CPU, sin GPU.
- GPU recomendadas: no aplica; el sistema está diseñado y desplegado en CPU.
- Cabe en hardware consumer: sí, cualquier CPU con capacidad suficiente para el conjunto de dependencias (TensorFlow 2.21.0, torch 2.11.0, onnxruntime 1.23.2).
- Interpretador y dependencias fijadas: Python 3.10.12 en `/home/robots/www/modules/venv`; torch 2.11.0 + torchvision 0.26.0 (la versión 2.12.x provoca fallos de segmentación al cargarse junto con TensorFlow); Streamlit 1.56.0; tornado 6.5.5.
- Opciones de despliegue: los procesos se gestionan con pm2 (`coda` para la UI en el puerto 8503, `coda-api` para la API en el 8510 y `march-ai-engine` en el 8502), detrás de un proxy inverso nginx con certificado comodín `*.swn.kr` y DNS en Cloudflare.
- Modelos locales opcionales: LM Studio en `127.0.0.1:1234` (compatible con la API de OpenAI) con respaldo en Ollama, usados únicamente por el agente y el estudio de columnas.
- Procesos auxiliares: EasyOCR se ejecuta como proceso residente aparte bajo el Python del sistema (`/usr/bin/python3` con torch 2.10).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| suwannews/CODA | RAG extractivo híbrido (SBERT + BM25 + reranker) | No disponible | No disponible | LGPL-2.1 | Hugging Face, código del servidor `chatbot/` |
| Modelos de embeddings coreanos tipo SBERT (p. ej. `jhgan/ko-sbert-nli`, usado como dependencia) | Modelo de embeddings | No disponible en la información | No disponible | No disponible en la información | Hugging Face (dependencia declarada) |
| `bge-reranker-v2-m3` (integrado en la ruta de reranking de CODA) | Cross-encoder reranker | No disponible en la información | No disponible | No disponible en la información | Usado como componente dentro de CODA |

No se dispone de datos de rendimiento cuantitativos de CODA ni de alternativas comparables en la información proporcionada, por lo que la comparativa se limita a tipo, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. El corpus mezcla noticias, datos públicos, literatura y chit-chat, lo que puede sesgar las respuestas hacia el registro periodístico y la agenda editorial de suwannews.
- Riesgo de alucinación: reducido por diseño en la ruta extractiva, pero el modo creativo produce generación neuronal libre y su salida solo se distingue por la etiqueta "creative"; conviene evitar ese modo en contextos donde la exactitud sea crítica.
- Idioma: solo coreano (ko). El pipeline no declara soporte multilingüe, aunque normaliza variantes ortográficas en inglés para la búsqueda.
- Dependencia del corpus: la calidad de las respuestas está acotada por los umbrales de coseno (0,30, 0,60 y 0,75); preguntas legítimas fuera de esos umbrales reciben un aviso de ausencia de evidencia.
- Licencia LGPL-2.1: permite uso comercial, pero impone obligaciones de copyleft sobre la biblioteca y de redistribución del código modificado; conviene revisar el cumplimiento antes de integrarla en productos distribuidos.
- Despliegue acoplado al servidor del autor: la documentación describe rutas absolutas (`/home/robots/www/...`), dominios (`*.swn.kr`, `trycoda.kr`) y una referencia autoritativa a `/home/robots/www/CLAUDE.md`; la ficha completa del sistema depende de ese documento y no está publicada en el repositorio.
- Estado del repositorio: 0 descargas y 0 likes en Hugging Face; el perfil es reciente (creado el 2026-12-04) y no hay evidencias de validación externa.
- Model card truncada en la información disponible: la sección de estructura de carpetas aparece cortada, por lo que no es posible confirmar los detalles completos del empaquetado de los artefactos.
- Restricciones de producción: la versión de torch es un pin crítico (2.12.x provoca fallo de segmentación junto con TensorFlow 2.21.0); la limpieza nocturna se limita a 6 núcleos, lo que puede retrasar la ingesta en picos de carga.

## Enlaces

- Hugging Face: https://huggingface.co/suwannews/CODA
- Sitio de la UI de CODA: https://trycoda.kr
- API de CODA: https://coda-api.swn.kr
- MARCH (predicción KBO): https://march.swn.kr
- Suwan News: https://swn.kr
- Modelo de embeddings de referencia: https://huggingface.co/jhgan/ko-sbert-nli (dependencia declarada en la model card)
