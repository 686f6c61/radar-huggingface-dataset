# Thesuwannews/CODA

## Resumen

CODA (Clever Office Desking Assistant) es un sistema de generacion aumentada por recuperacion (RAG) extractivo en coreano, publicado por el usuario Thesuwannews bajo el identificador `Thesuwannews/CODA` en Hugging Face. Mas que un modelo neuronal aislado, el repositorio documenta un asistente conversacional completo que combina busqueda semantica con embeddings SBERT (`jhgan/ko-sbert-nli`, 768 dimensiones) y fusion de rangos con BM25 para construir respuestas seleccionando y ensamblando frases literales de un corpus entrenado.

Su principio de diseno es explicito: "nunca inventar sin evidencia". La ruta de generacion neuronal libre (un modelo de lenguaje LSTM+Attention a nivel de palabra, `swnews_model.onnx`) esta desactivada por defecto, de modo que cuando no se supera un umbral de similitud coseno (0,30 para evidencia general, 0,60 para resumenes de noticias, 0,75 para chit-chat extractivo) el sistema responde que no dispone de evidencia en lugar de alucinar.

Es relevante ahora porque representa un patron de despliegue RAG totalmente en CPU (sin GPU), con ingestion incremental de material nuevo sin reentrenar el modelo, y con trazabilidad paso a paso de cada respuesta. Se publica con licencia LGPL-2.1 y esta orientado exclusivamente al idioma coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline RAG extractivo: SBERT para embeddings, BM25 para recuperacion lexica, rank fusion RRF, cross-encoder para reordenacion; LSTM+Attention a nivel de palabra como ruta generativa desactivada por defecto |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones; los modelos se ejecutan con ONNX Runtime en CPU) |
| Idiomas soportados | coreano (ko) |
| Licencia | LGPL-2.1 |
| Formato de pesos | ONNX (`swnews_model.onnx`), pickle para corpus y embeddings (`sbert_corpus.pickle`, `sbert_embeddings.pickle`); LM Studio/Ollama como respaldo local |

## Arquitectura y entrenamiento

La arquitectura no es la de un transformer generativo convencional, sino la de un sistema de recuperacion y ensamblaje: el modelo de embeddings empleado es `jhgan/ko-sbert-nli` (768 dimensiones) sobre sentence-transformers 5.3.0, combinado con busqueda BM25 sobre tokens sin particulas coreanas y fusion mediante Reciprocal Rank Fusion (RRF). Los 10 mejores candidatos se reordenan con un cross-encoder propio (`reranker/coda-rerank-current`) y, para preguntas parafraseadas, se mezcla `bge-reranker-v2-m3`. Las frases casi duplicadas (contencion de trigramas de caracteres >= 0,8) se colapsan antes del ensamblaje de la respuesta.

El corpus de entrenamiento es una lista de frases (`sbert_corpus.pickle`) con sus embeddings alineados por indice (`sbert_embeddings.pickle`), compuesto por noticias, datos publicos, literatura, articulos academicos y preguntas de chit-chat. El numero de tokens de entrenamiento no esta disponible. La ingestion de material nuevo no reentrena el modelo: pasa por limpieza HTML, segmentacion de frases, filtro higienico, restauracion de espaciado y deduplicacion, y solo las frases nuevas se codifican en el momento del volcado. Existe un job nocturno (`coda_nightly_retrain.sh`, 00:00, limitado a 6 nucleos) y entrada automatica desde plugins de WordPress y GnuBoard. El analisis morfologico usa Kiwi (`kiwipiepy`, Apache-2.0) y el OCR EasyOCR 1.7.2 como proceso residente aparte.

## Capacidades

- Recuperacion semantica y lexica hibrida sobre un corpus de frases en coreano.
- Generacion de respuestas extractivas: ensambla frases originales del corpus en una frase clave mas una lista de evidencia, sin generacion libre.
- Deteccion de ausencia de evidencia: cuando la similitud coseno es inferior al umbral, devuelve un aviso explicito de "sin evidencia".
- Reescritura de consulta con contexto de dialogo: si la pregunta se refiere a una anterior, arrastra las palabras tematicas de la pregunta previa.
- Deteccion de nivel de habla (honorifico frente a informal) y ajuste de las terminaciones de la respuesta.
- Enrutado multi-etapa: FAQ estatica, apps integradas (indicadores economicos, seguro de comercio), musica y busqueda web, ensamblaje de codigo, modo creativo, briefing de noticias y chit-chat extractivo.
- Trazabilidad en pantalla: cada paso del pipeline se dibuja en tiempo real y se pliega en una linea tras la respuesta (`core/trace`).
- Modo creativo etiquetado explicitamente como "creative".
- Ingestion incremental de material nuevo sin reentrenamiento, con API de embeddings precalculados (`/v1/ingest/precomputed`).
- OCR de imagenes y manejo de marcadores de voz y archivos adjuntos en la entrada.

## Casos de uso

- Atencion al cliente en coreano sobre una base documental controlada: el sistema solo responde con frases presentes en el corpus y declara la ausencia de evidencia cuando no la encuentra, lo que reduce el riesgo de respuestas inventadas en dominios regulados.
- Asistente de noticias con citas verificables: el briefing de noticias usa un umbral de coseno de 0,60 y devuelve la lista de frases originales empleadas, permitiendo auditar cada afirmacion frente al articulo de origen.
- Busqueda documental interna en organismos publicos: la ingestion automatica desde plugins de WordPress y GnuBoard permite incorporar nuevos documentos al indice sin reentrenar ni desplegar nuevos pesos.
- Chit-chat y preguntas frecuentes de atencion al publico: el umbral de 0,75 para chit-chat extractivo filtra coincidencias debiles y exige alta confianza antes de responder con una frase preexistente.
- Analisis de imagenes y documentos escaneados: EasyOCR como proceso residente permite extraer texto de capturas y fotos enviadas por el usuario e incorporarlo a la consulta.
- Despliegue en servidores sin GPU: todo el pipeline (SBERT, BM25, cross-encoder, ONNX Runtime) corre en CPU con Python 3.10, lo que permite operar el servicio en hardware modesto con pm2 y nginx.
- Prediccion de resultados de beisbol KBO mediante el motor MARCH, expuesto a traves de la misma API REST que CODA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU exclusivamente: el entorno documentado no dispone de GPU y usa `onnxruntime 1.23.2` en CPU.
- VRAM estimada: no disponible (no se requiere GPU).
- GPU recomendadas: no disponibles; el sistema esta disenado para ejecutarse sin GPU.
- Modelos locales opcionales: LM Studio en `127.0.0.1:1234` con API compatible con OpenAI y Ollama como respaldo, usados solo por el agente y el estudio de columnas.
- Despliegue: Streamlit 1.56.0 para la interfaz (puerto 8503), Tornado 6.5.5 para la API (puerto 8510), pm2 como gestor de procesos, nginx como proxy inverso con certificado comodin `*.swn.kr` y DNS en Cloudflare.
- Entorno: Python 3.10.12 en `/home/robots/www/modules/venv`, TensorFlow 2.21.0 y torch 2.11.0 con torchvision 0.26.0 (fijados porque la version 2.12.x produce segmentation fault junto a TensorFlow).
- Latencia y throughput: no disponibles.
- Job de mantenimiento nocturno limitado a 6 nucleos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thesuwannews/CODA | RAG extractivo + SBERT + BM25 + cross-encoder | no disponible | no disponible | LGPL-2.1 | Hugging Face, 0 descargas, 0 likes |
| jhgan/ko-sbert-nli | Modelo de embeddings coreano (dependencia de CODA) | no disponible | no disponible | no disponible | Hugging Face |
| bge-reranker-v2-m3 | Cross-encoder multilingue (usado en parafraseo) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de parametros de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Solo cubre coreano: el corpus, el analisis morfologico (Kiwi) y la deteccion de nivel de habla estan disenados para coreano; no hay soporte documentado para otros idiomas.
- Al ser un sistema extractivo, la calidad de la respuesta depende por completo de la cobertura del corpus: si la evidencia no esta en `sbert_corpus.pickle`, el sistema responde "sin evidencia" aunque el conocimiento exista en otra fuente.
- Riesgo de alucinacion bajo en la ruta por defecto (no hay generacion libre), pero el modo creativo, explicitamente etiquetado como "creative", si genera texto y debe tratarse como no verificado.
- La ruta generativa LSTM+Attention (`swnews_model.onnx`) existe en el repositorio aunque este desactivada por defecto: cualquier reactivacion reintroduce riesgo de invencion.
- Uso comercial: la licencia LGPL-2.1 impone obligaciones de copyleft sobre la biblioteca y de redistribucion de la licencia; conviene revisar el cumplimiento antes de integrarlo en productos propietarios.
- Dependencias fijadas por compatibilidad (torch 2.11.0 frente a 2.12.x, que provoca segmentation fault junto a TensorFlow): actualizar sin validar puede romper el despliegue.
- El modelo tiene 0 descargas y 0 likes en Hugging Face y fue creado el 4 de diciembre de 2026: no hay evidencia publica de validacion por terceros.
- La documentacion operativa autoritativa del proyecto reside en `/home/robots/www/CLAUDE.md`, fuera del repositorio de Hugging Face, por lo que parte de los detalles de despliegue no son verificables desde la model card.
- No se publican resultados de benchmarks ni metricas de recuperacion (recall, precision, MRR): la evaluacion de calidad queda pendiente.

## Enlaces

- Hugging Face: https://huggingface.co/Thesuwannews/CODA
- Interfaz CODA: trycoda.kr (anteriormente coda.swn.kr)
- API CODA: coda-api.swn.kr
- Interfaz MARCH: march.swn.kr
- Modelo de embeddings base: `jhgan/ko-sbert-nli` en Hugging Face
- Cross-encoder de reordenacion: `bge-reranker-v2-m3` en Hugging Face
- Kiwi (analisis morfologico coreano): `kiwipiepy`, Apache-2.0
- EasyOCR: https://github.com/JaidedAI/EasyOCR
- Suwan News: swn.kr
