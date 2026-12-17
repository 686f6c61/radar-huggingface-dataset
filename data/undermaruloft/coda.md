# Undermaruloft/CODA

## Resumen

CODA (Clever Office Desking Assistant) es un asistente conversacional en coreano desarrollado por Undermaruloft para el servidor de noticias suwannews (swn.kr). A diferencia de un LLM generativo convencional, CODA es un sistema de recuperacion extractiva: selecciona y ensambla frases originales de un corpus de noticias, datos publicos, literatura y articulos academicos, y responde explicitamente que no encuentra evidencia cuando no la hay. Su principio rector es no inventar sin fundamento.

El sistema se publica en Hugging Face bajo la libreria `sentence-transformers` con etiquetas de recuperacion, RAG y extraccion en coreano. No es un modelo de pesos unicos, sino un pipeline completo que combina busqueda hibrida (SBERT + BM25 con fusion RRF), re-ranking con un cross-encoder propio (`coda-rerank-current`) y un modelo de embeddings `jhgan/ko-sbert-nli` de 768 dimensiones. La generacion neuronal libre esta desactivada por defecto; solo se activa en un modo creativo marcado como tal.

Su relevancia actual radica en que ejemplifica una arquitectura RAG extractiva orientada a trazabilidad y verificabilidad, ejecutandose en CPU sin GPU, con un mecanismo de ingesta incremental que anade documentos sin reentrenar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline RAG extractivo: embeddings SBERT (768 dim) + BM25 + re-ranking con cross-encoder; LSTM+Attention opcional para generacion (desactivado por defecto) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo de embeddings subyacente, `jhgan/ko-sbert-nli`) |
| Tipos de cuantizacion | no disponible (inferencia en CPU via onnxruntime 1.23.2; modelo Keras/ONNX propio) |
| Idiomas soportados | Coreano (`ko`) |
| Licencia | LGPL-2.1 |
| Formato de pesos | no disponible (corpus en pickle, embeddings en pickle, modelo en Keras/ONNX) |

## Arquitectura y entrenamiento

CODA no es un transformer generativo unico, sino un sistema de recuperacion y ensamblaje. El nucleo de recuperacion usa `sentence-transformers` 5.3.0 con el modelo `jhgan/ko-sbert-nli` (768 dimensiones) para busqueda semantica por coseno, combinado con BM25 sobre tokens sin particulas coreanas y fusion RRF. Los 10 mejores candidatos se reordenan con un cross-encoder entrenado internamente (`reranker/coda-rerank-current`), con mezcla de `bge-reranker-v2-m3` para preguntas parafraseadas. La deduplicacion colapsa frases con similitud de trigramas de caracteres superior a 0,8.

El corpus de entrenamiento (`sbert_corpus.pickle` y `sbert_embeddings.pickle`) contiene noticias, datos publicos, literatura, articulos academicos y preguntas conversacionales. La ingesta es incremental: se anaden frases y sus embeddings sin reentrenar, con un pipeline de limpieza (eliminacion de HTML, separacion de frases, filtros de higiene, restauracion de espaciado, deduplicacion) y un proceso nocturno programado. Existe tambien un modelo LSTM+Attention a nivel de palabra (`swnews_model.keras`/`.onnx`) para la ruta generativa, desactivada por defecto. No se documentan cifras de tokens de entrenamiento ni uso de RLHF/DPO.

## Capacidades

- Generacion de respuestas extractivas en coreano a partir de frases del corpus, con citacion de la evidencia encontrada.
- Busqueda hibrida semantica y lexica con re-ranking mediante cross-encoder.
- Deteccion de nivel de habla (formal/informal) y ajuste de tratamiento y terminaciones.
- Resolucion de contexto conversacional: reescritura de consultas que referencian preguntas previas.
- Soporte de multiples rutas: FAQ estatico, aplicaciones integradas (indicadores economicos, seguro de comercio), busqueda web, ensamblaje de codigo, briefing de noticias, chat conversacional extraido.
- Capacidades multimodales auxiliares: OCR con EasyOCR, reconocimiento de imagenes zero-shot con CLIP y comparacion de pastillas.
- Entrada y salida por voz con palabra de activacion ("코다").
- API REST (Tornado) con autenticacion Bearer y endpoint de ingesta precalculada (`/v1/ingest/precomputed`).
- Modo creativo opcional con etiqueta explicita "창작" (creativo) en la salida.
- No se documenta soporte de tool calling ni de agentes multi-paso en el sentido de function calling estandar.

## Casos de uso

- Atencion informativa en medios de comunicacion: CODA responde consultas sobre noticias de swn.kr citando frases originales del corpus, lo que permite verificar cada afirmacion contra la fuente.
- Briefing de noticias por voz: el asistente con palabra de activacion y OCR puede leer y resumir noticias, util en contextos de conduccion o movilidad.
- Busqueda documental en coreano con evidencia trazable: la combinacion SBERT + BM25 + cross-encoder sirve para recuperar pasajes relevantes en corpus tecnicos o academicos donde la alucinacion es inaceptable.
- Ingesta incremental de conocimiento sin reentrenamiento: medios o empresas pueden anadir articulos y documentos al corpus via `/v1/ingest/precomputed` y reflejarlos en la siguiente sesion.
- Asistente de redaccion con modo creativo marcado: para generar borradores de articulos o guiones, con la salida etiquetada como creativa para distinguirla de la extractiva.
- Integracion en flujos de datos economicos: las rutas de aplicaciones integradas permiten consultar indicadores del Banco de Corea o seguros de comercio desde la misma interfaz conversacional.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con onnxruntime, es viable en servidores modestos o entornos de borde donde no hay acelerador disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU unicamente; el autor indica explicitamente "CPU 전용(GPU 없음)" (solo CPU, sin GPU).
- Entorno de ejecucion documentado: Python 3.10.12, TensorFlow 2.21.0, torch 2.11.0, onnxruntime 1.23.2, Streamlit 1.56.0, Tornado 6.5.5.
- Proceso nocturno de reentrenamiento limitado a 6 nucleos (`coda_nightly_retrain.sh`).
- No se documenta VRAM ni GPU recomendada porque el sistema no usa GPU.
- Opciones de despliegue: servidor propio con pm2 (procesos `coda`, `coda-api`, `march-ai-engine`), nginx como proxy inverso, Cloudflare para DNS. No se mencionan vLLM, llama.cpp, Ollama ni TGI para el modelo principal; Ollama y LM Studio se usan solo como respaldo para el modo creativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (RAG extractivo en coreano) ni datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en coreano; no se documenta soporte multilingue.
- La generacion neuronal libre esta desactivada por defecto; el modo creativo produce salidas etiquetadas como creativas y no debe tratarse como factual.
- Riesgo de alucinacion reducido por diseno (respuesta explicita de "no encontrado"), pero la calidad depende de la cobertura del corpus; consultas fuera del corpus devuelven ausencia de evidencia.
- La licencia LGPL-2.1 impone obligaciones de copyleft debiles: las modificaciones al propio modelo deben distribuirse bajo la misma licencia; el uso comercial es posible pero requiere revision legal.
- El proyecto depende de rutas absolutas del servidor del autor (`/home/robots/www/...`) y de infraestructura especifica (WordPress OAuth2, plugins de ingesta), lo que complica su reutilizacion directa.
- No se documentan sesgos conocidos ni evaluaciones de robustez.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopcion externa.
- Los umbrales de aceptacion de evidencia (0,30 coseno para evidencia general, 0,60 para briefing de noticias, 0,75 para chat extraido) son heuristicos y pueden requerir recalibracion en otros dominios.

## Enlaces

- Hugging Face: https://huggingface.co/Undermaruloft/CODA
- Interfaz web: https://trycoda.kr
- API: https://coda-api.swn.kr
- MARCH: https://march.swn.kr
- Modelo de embeddings subyacente: `jhgan/ko-sbert-nli`
- Reranker de mezcla: `bge-reranker-v2-m3`
