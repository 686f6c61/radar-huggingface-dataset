# Thesuwannews/CODA

## Resumen

CODA (Clever Office Desking Assistant) es un sistema de recuperación y respuesta extractiva en coreano desarrollado por Thesuwannews para el servidor de noticias swn.kr. No se trata de un modelo generativo al uso: su principio de diseño es explícito, "no inventar sin fundamento", de modo que las respuestas se construyen seleccionando y ensamblando fragmentos literales de un corpus de oraciones previamente indexado, y cuando no se encuentra evidencia el sistema responde que no la ha encontrado. La ruta de generación neuronal libre está desactivada por defecto.

El repositorio publicado en Hugging Face bajo el identificador `Thesuwannews/CODA` se etiqueta como `sentence-transformers` con los tags `korean`, `retrieval`, `rag` y `extractive`, y emplea como base de embeddings el modelo `jhgan/ko-sbert-nli` de 768 dimensiones. El paquete incluye además un motor de predicción de béisbol de la KBO llamado MARCH y una API REST que expone ambos servicios.

La relevancia del proyecto reside en su enfoque de despliegue en CPU sin GPU, con una arquitectura de recuperación híbrida (SBERT más BM25 fusionados por RRF y reordenados por un cross-encoder propio), pensada para un dominio periodístico coreano concreto y con un mecanismo de inyección de conocimiento que evita reentrenar el modelo. Es un caso práctico de sistema RAG extractivo orientado a la trazabilidad de fuentes más que a la fluidez generativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Recuperación híbrida SBERT + BM25 con fusión RRF y cross-encoder de reordenación; LSTM + Attention opcional para generación (desactivada) |
| Parametros totales | no disponible (el encoder base es `jhgan/ko-sbert-nli`, 768 dimensiones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (inferencia en CPU con onnxruntime; el modelo ONNX propio es el LSTM) |
| Idiomas soportados | coreano (ko) |
| Licencia | LGPL-2.1 |
| Formato de pesos | pickle (corpus y embeddings SBERT), Keras/ONNX (LSTM), cross-encoder propio en `reranker/coda-rerank-current` |

## Arquitectura y entrenamiento

El sistema no es un transformer generativo monolítico sino un pipeline de recuperación y ensamblaje. La recuperación combina una búsqueda por similitud coseno sobre embeddings SBERT (codificando conjuntamente el texto original, la consulta normalizada y variantes de escritura coreano/inglés, tomando la mejor puntuación por oración) con una búsqueda léxica BM25 sobre tokens sin partículas, fusionadas mediante Reciprocal Rank Fusion. Los diez mejores candidatos se reordenan con un cross-encoder entrenado por el propio equipo, con mezcla de `bge-reranker-v2-m3` para consultas parafraseadas, y se colapsan oraciones casi idénticas (similitud de trigramas de caracteres superior a 0,8). Los umbrales de coseno son 0,30 para adopción de evidencia, 0,60 para briefing de noticias y 0,75 para extracción de charla informal.

El corpus de entrenamiento es un archivo `sbert_corpus.pickle` con oraciones de noticias, datos públicos, literatura, artículos académicos y preguntas de conversación, emparejado índice a índice con `sbert_embeddings.pickle`. La actualización de conocimiento no requiere reentrenar: se añaden oraciones nuevas al corpus, se calculan sus embeddings y se incorporan al índice, con un proceso nocturno de limpieza y filtrado de calidad (eliminación de HTML, separación de oraciones, filtros de primera persona y tablas residuales, restauración de espaciado, deduplicación). Existe también un modelo de lenguaje LSTM con atención a nivel de palabra entrenado sobre el mismo dominio, pero su ruta está desactivada salvo en el modo creativo, cuyas salidas se marcan explícitamente como "creación".

## Capacidades

- Recuperación extractiva de respuestas con cita de las oraciones fuente, sin generación libre por defecto.
- Detección del nivel de habla coreano (formal/informal) y adaptación de tratamientos y terminaciones verbales.
- Resolución de referencias anafóricas dentro del diálogo: reformula la consulta añadiendo el tema de la pregunta anterior.
- Enrutado multi-etapa: FAQ estática, apps integradas (indicadores económicos, seguro de comercio), búsqueda web y musical, ensamblaje de código, modo creativo, briefing de noticias, charla informal y aviso de ausencia de evidencia.
- Ingesta incremental de conocimiento vía API (`/v1/ingest/precomputed`) y plugins de WordPress y Gnuboard.
- OCR de imágenes y lectura de texto mediante EasyOCR en proceso residente separado.
- Reconocimiento de imágenes zero-shot con CLIP y comparación de fotografías de medicamentos.
- Asistente de voz con palabra de activación ("코다"), integrable en app Android vía webview.
- API REST con autenticación Bearer y soporte de historial de conversación multi-turno.
- Generación de scripts Python y recetas de código validadas por tests.

## Casos de uso

- Atención al cliente sobre base documental cerrada: el sistema responde únicamente con fragmentos verificados del corpus y señala cuando no dispone de evidencia, lo que encaja en entornos donde una respuesta inventada es inaceptable.
- Búsqueda interna en redacciones periodísticas: indexación de notas propias, comunicados y datos públicos para recuperar antecedentes y citar la fuente literal en el briefing de noticias.
- Asistente de consulta normativa o administrativa: con umbral de coseno de 0,30 para adoptar evidencia, devuelve la frase exacta del documento en lugar de una paráfrasis.
- Chatbot de soporte en coreano con registro adaptativo: la detección de nivel de habla permite alternar entre tratamiento formal e informal según el usuario y el contexto de la conversación.
- Extracción de respuestas en FAQ y charla informal: el umbral específico de 0,75 para `chitchat_qa.json` separa preguntas frecuentes de conversación trivial sin contaminar la recuperación documental.
- Digitalización de documentos con OCR: lectura de texto en imágenes y comparación visual de medicamentos mediante CLIP y la base de e약은요.
- Predicción deportiva: el motor MARCH, incluido en el mismo paquete, estima resultados de partidos de la KBO y predicciones de lanzadores.
- Integración en pipelines de datos: la API de ingesta precalculada permite añadir lotes de oraciones ya vectorizadas desde sistemas externos sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU exclusivamente: el sistema declara "CPU 전용 (GPU 없음)", sin GPU en el servidor de producción.
- Entorno de ejecución: Python 3.10.12, TensorFlow 2.21.0, torch 2.11.0 con torchvision 0.26.0 (fijadas por un segfault conocido al cargar junto a TF 2.12.x), onnxruntime 1.23.2 en CPU.
- Memoria: no disponible; el consumo vendrá dominado por el corpus de embeddings SBERT de 768 dimensiones y el cross-encoder de reordenación.
- GPU recomendadas: no aplica para el despliegue de referencia; no se documenta soporte GPU.
- Cabe en cualquier máquina de consumo, dado que el diseño es CPU-only, aunque el tamaño de RAM necesario no se especifica.
- Opciones de despliegue: Streamlit 1.56.0 para la interfaz (puerto 8503), tornado 6.5.5 para la API REST (puerto 8510), gestión de procesos con pm2, nginx como proxy inverso y Cloudflare para DNS.
- LLM local opcional: LM Studio con API compatible OpenAI en 127.0.0.1:1234 y Ollama como alternativa, reservados al agente y al estudio de columnas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CODA (Thesuwannews) | Recuperación extractiva + RAG híbrido, coreano | no disponible | no disponible | LGPL-2.1 | Hugging Face, 0 descargas |
| `jhgan/ko-sbert-nli` | Sentence-transformer coreano | no disponible | no disponible | no disponible | Hugging Face (usado como encoder base por CODA) |
| `BAAI/bge-reranker-v2-m3` | Cross-encoder multilingüe de reordenación | no disponible | no disponible | no disponible | Hugging Face (usado como mezcla en el reordenador de CODA) |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en coreano; no hay soporte multilingüe documentado.
- El repositorio registra 0 descargas y 0 likes, y las fechas de creación y actualización (diciembre de 2026) son posteriores a la fecha actual, lo que sugiere metadatos inconsistentes o un artefacto de publicación; conviene verificar la integridad antes de usarlo en producción.
- La licencia LGPL-2.1 impone obligaciones de copyleft sobre la biblioteca: las modificaciones al código cubierto deben distribuirse bajo la misma licencia, lo que condiciona su integración en productos propietarios.
- El modo de generación libre está desactivado por defecto y, cuando se activa, sus salidas se marcan como creación; no debe tratarse como un modelo generativo fiable.
- La calidad de las respuestas depende por completo de la cobertura y limpieza del corpus; los umbrales fijos de coseno (0,30, 0,60, 0,75) pueden producir falsos negativos en consultas formuladas de forma atípica.
- El sistema depende de componentes externos no incluidos en el repositorio de Hugging Face: corpus pickle, embeddings, cross-encoder propio, claves de API y rutas absolutas del servidor (`/home/robots/www/`), lo que dificulta su reproducción fuera de ese entorno.
- La documentación de referencia apunta a un archivo interno (`CLAUDE.md`) no publicado como fuente canónica de detalles operativos.
- Riesgo de alucinación bajo en la ruta extractiva por diseño, pero el enrutado a búsqueda web y a LLM local (LM Studio/Ollama) introduce componentes generativos fuera del control de evidencia del núcleo.
- No se documentan sesgos lingüísticos, demográficos ni de dominio más allá de la limitación al coreano y a la línea editorial del corpus de noticias de origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thesuwannews/CODA
- Interfaz CODA: https://coda.swn.kr
- Motor MARCH: https://march.swn.kr
- API CODA: https://coda-api.swn.kr
- Sitio de noticias de origen: https://swn.kr
- Encoder base: https://huggingface.co/jhgan/ko-sbert-nli
- Cross-encoder de mezcla: https://huggingface.co/BAAI/bge-reranker-v2-m3
