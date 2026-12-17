# Thesuwannews/CODA

## Resumen

CODA (Clever Office Desking Assistant) es un sistema de recuperacion y respuesta extractiva en coreano desarrollado por Thesuwannews (suwannews, swn.kr) para su servidor de noticias. Se publica en Hugging Face bajo la etiqueta `sentence-transformers` y la libreria asociada, orientado a tareas de retrieval y RAG en coreano. Su principio de diseno explicito es "no inventar sin evidencia": las respuestas se construyen seleccionando y ensamblando oraciones originales de un corpus aprendido, y cuando no se encuentra evidencia el sistema responde que no la ha encontrado.

El componente publicado en Hugging Face corresponde al modelo de embeddings/reranking del pipeline de CODA, no a un modelo generativo autonomo. El sistema completo combina busqueda hibrida (SBERT + BM25 con fusion RRF), un cross-encoder propio de reordenacion (`coda-rerank-current`), filtros de calidad de corpus y un ensamblador extractivo. La generacion neuronal libre esta desactivada por defecto; solo se activa en un "modo creativo" marcado explicitamente.

Es relevante ahora porque ejemplifica un patron de despliegue RAG en produccion sobre CPU exclusivamente, con ingesta incremental de corpus sin reentrenamiento, y porque su enfoque extractivo con umbrales de confianza explicitos (0,30 para adopcion de evidencia, 0,60 para briefing de noticias, 0,75 para extraccion de chitchat) es un caso practico de control de alucinaciones en un asistente de noticias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sentence-transformers (encoder para embeddings) con cross-encoder de reordenacion; el sistema incluye ademas un LSTM+Attention a nivel de palabra para la ruta generativa (desactivada por defecto) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (inferencia en CPU con onnxruntime 1.23.2) |
| Idiomas soportados | coreano (ko) |
| Licencia | LGPL-2.1 |
| Formato de pesos | no disponible en la informacion proporcionada (la model card menciona `.keras`/`.onnx` para el LM generativo y pickles para corpus/embeddings, no pesos del encoder publicado) |

## Arquitectura y entrenamiento

El pipeline de respuesta de CODA procesa cada consulta en siete etapas: interpretacion de entrada (marcas de voz, adjuntos, fotos de camara), deteccion del nivel de habla (formal/informal), reescritura de la consulta usando el contexto de la conversacion previa, seleccion de ruta (FAQ estatica, apps integradas, busqueda web, ensamblado de codigo, modo creativo, briefing con evidencia de noticias, chitchat extractivo, saludo o aviso de ausencia de evidencia), recuperacion hibrida, ensamblado de la respuesta y traza en tiempo real.

La recuperacion hibrida combina busqueda por coseno con SBERT (codificando simultaneamente el texto original, la consulta normalizada y variantes de notacion coreano/ingles, tomando la mejor puntuacion por oracion), BM25 sobre tokens con las particulas coreanas eliminadas, y fusion RRF. Los diez mejores candidatos se reordenan con un cross-encoder propio; para preguntas parafraseadas se mezcla con `bge-reranker-v2-m3`. Las oraciones casi identicas (similitud de trigramas de caracteres >= 0,8) se colapsan. La respuesta se ensambla a partir de las oraciones encontradas, sin generacion.

El entrenamiento del cross-encoder se realiza con scripts propios (`reranker_train/`) y existe un arnes de evaluacion con gold set (`eval/`). La ingesta de nuevo material no requiere reentrenar: se anaden oraciones y sus embeddings al corpus, con un pipeline de limpieza (eliminacion de HTML, separacion de oraciones, filtros de higiene, restauracion de espaciado, deduplicacion) y una rutina nocturna a las 00:00 con limite de 6 nucleos. El modelo de embeddings base citado en la model card es `jhgan/ko-sbert-nli` (768 dimensiones), y el analisis morfologico usa kiwipiepy (Kiwi, Apache-2.0).

## Capacidades

- Recuperacion semantica y lexica en coreano para RAG y busqueda documental.
- Respuestas extractivas basadas en evidencia, con umbral de confianza configurable y aviso explicito cuando no hay evidencia.
- Reordenacion de candidatos mediante cross-encoder propio, con mezcla opcional de `bge-reranker-v2-m3` para parafrasis.
- Ingesta incremental de corpus sin reentrenamiento, incluyendo endpoint `/v1/ingest/precomputed` para embeddings calculados externamente.
- Deteccion y adaptacion del nivel de habla coreano (formal/informal) y correccion de particulas (josa) segun el batchim.
- Continuidad conversacional: reescritura de consultas que referencian turnos previos.
- Capacidades auxiliares del sistema: OCR con EasyOCR 1.7.2, reconocimiento de imagenes zero-shot con CLIP, vision de pastillas (e약은요), busqueda web, busqueda de musica y ejecucion de apps integradas (indicadores economicos del Banco de Corea, seguro de comercio, Kia, YouTube).
- Modo creativo explicito (unica ruta generativa activa, marcada como "창작" en el resultado).
- API REST con autenticacion Bearer (`/v1/chat`), con soporte de historial.
- Prediccion de beisbol KBO mediante el motor MARCH (componente separado del mismo repositorio).

## Casos de uso

- Asistente de noticias con respuestas trazables: CODA responde a preguntas de actualidad ensamblando oraciones originales del corpus de noticias y mostrando la lista de evidencia; el umbral de 0,60 para briefings de noticias evita respuestas con soporte debil. Es adecuado porque cada afirmacion es verificable contra el texto fuente.
- Busqueda documental interna en coreano: el pipeline hibrido SBERT + BM25 + RRF + cross-encoder supera a la busqueda puramente lexica en consultas parafraseadas, y la reordenacion con `bge-reranker-v2-m3` cubre reformulaciones que el cross-encoder propio no captura.
- Atencion al ciudadano sobre datos publicos: la ingesta de datos publicos (`*_ingest.py`) y las apps integradas (indicadores del Banco de Corea, seguro de comercio) permiten responder consultas factuales sin generacion libre, reduciendo el riesgo de cifras inventadas.
- Asistente de voz en movil: la arquitectura soporta wake word ("코다"), reconocimiento de fotos y lectura de texto mediante OCR; el despliegue en CPU con onnxruntime facilita la ejecucion en servidor sin GPU.
- Generacion de borradores de articulos a partir de notas de prensa: la opcion "보도자료로 기사 작성" del menu usa el modo creativo marcado, de modo que el usuario distingue el contenido generado del extractivo.
- Evaluacion de sistemas RAG: el arnes `eval/` con gold set y los umbrales documentados permiten reproducir experimentos de recuperacion y medir el impacto de cada etapa (BM25, RRF, rerank, deduplicacion).
- Prediccion deportiva: el motor MARCH, integrado en el mismo sistema, realiza predicciones de partidos y pitchers de la KBO; puede exponerse por la misma API REST.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU exclusivamente: el entorno de produccion documentado no tiene GPU y usa onnxruntime 1.23.2 en CPU.
- VRAM estimada: no disponible (no se requiere GPU en el despliegue descrito).
- GPU recomendadas: no disponibles; el sistema esta disenado para CPU.
- Despliegue: Streamlit 1.56.0 para la interfaz, tornado 6.5.5 para la API REST, pm2 como gestor de procesos, nginx como proxy inverso. Para la ruta generativa opcional se usa LM Studio (compatible con OpenAI, 127.0.0.1:1234) con Ollama como respaldo.
- Entorno de ejecucion: Python 3.10.12, TensorFlow 2.21.0, torch 2.11.0 + torchvision 0.26.0 (fijados: 2.12.x provoca segfault al cargar con TF), sentence-transformers 5.3.0.
- Latencia y throughput: no disponibles. La rutina nocturna de reentrenamiento se limita a 6 nucleos.
- Hardware de referencia del servidor: CPU sin GPU, zona horaria Asia/Seoul.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CODA (Thesuwannews) | Encoder de embeddings + cross-encoder en pipeline RAG | Coreano | no disponible | no disponible | LGPL-2.1 | Hugging Face (0 descargas, 0 likes) |
| jhgan/ko-sbert-nli | Sentence-transformer | Coreano | no disponible | no disponible | no disponible en la informacion | Hugging Face (usado como base por CODA) |
| bge-reranker-v2-m3 | Cross-encoder de reordenacion | Multilingue | no disponible | no disponible | no disponible en la informacion | Hugging Face (usado como mezcla en CODA) |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en coreano; no hay soporte documentado para otros idiomas.
- La ruta generativa neuronal esta desactivada por defecto; el modo creativo produce contenido marcado como generado y no debe tratarse como factual.
- Riesgo de respuestas vacias o de "no encontrado" cuando la similitud coseno no alcanza los umbrales (0,30 / 0,60 / 0,75), especialmente con consultas fuera del dominio del corpus.
- La calidad depende criticamente del corpus: la model card documenta filtros de higiene (1a persona, restos de tablas, oraciones muy largas) que implican que material mal formateado puede quedar excluido.
- Licencia LGPL-2.1: permite uso comercial pero impone obligaciones de copyleft debiles sobre la biblioteca; conviene revisar el cumplimiento si se distribuye el software enlazado.
- Dependencias de version fijadas (torch 2.11.0, TF 2.21.0) por un segfault conocido con torch 2.12.x; actualizar sin validar puede romper el despliegue.
- El repositorio tiene 0 descargas y 0 likes en Hugging Face y fue creado en diciembre de 2026; no hay evidencia publica de validacion externa.
- La model card incluye rutas absolutas del servidor del autor (`/home/robots/www/...`) y detalles operativos internos; parte de la documentacion no es portable.
- No se publican parametros, contexto, cuantizaciones ni benchmarks, lo que impide estimar coste y rendimiento antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Thesuwannews/CODA
- Interfaz CODA: https://trycoda.kr
- API CODA: https://coda-api.swn.kr
- MARCH: https://march.swn.kr
- Sitio del autor: https://swn.kr
- Modelo base de embeddings citado: https://huggingface.co/jhgan/ko-sbert-nli
- Reranker de mezcla citado: https://huggingface.co/BAAI/bge-reranker-v2-m3
