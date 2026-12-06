# onemira/community-1-diarization-coreml

## Resumen

Community-1 Core ML assets for OneMira es un repositorio de artefactos de diarización de hablantes (speaker diarization) convertidos a formato Core ML, publicados por OneMira. No se trata de un modelo de lenguaje ni de un modelo entrenado desde cero: es un espejo ("mirror") de bytes preservados de los pesos y grafos empleados por el worker offline de etiquetado de hablantes de OneMira. La fuente original es el modelo pyannote/speaker-diarization-community-1, de los contribuidores de pyannote, bajo licencia CC BY 4.0, y la conversión a Core ML procede de FluidInference/speaker-diarization-coreml en una revisión concreta (`1ed7a662fdc7109e36d822db793ee6eebdaf8594`).

El propósito del repositorio es servir como dependencia fijada y verificable (con `SOURCE.json` que registra procedencia, tamaños y SHA-256 de cada artefacto) para ejecutar diarización de hablantes de forma local y nativa en macOS mediante Apple Core ML. Según la model card, el grafo de embeddings convertido expone características crudas antes de la normalización L2, de modo que OneMira puede preservar la semántica de centrado PLDA del pipeline original. No incluye entrenamiento ni actualización de pesos.

Es relevante para desarrolladores que necesiten identificar quién habla en grabaciones de audio sin subir el material a la nube, aprovechando la eficiencia energética de Core ML en hardware Apple. El repositorio no contiene un modelo generativo, no tiene parámetros de lenguaje ni ventana de contexto textual, y su tamaño es de 0,0 GB según los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de diarización de hablantes (pyannote community-1) convertido a Core ML; incluye grafo de embeddings y componentes de segmentación/clustering según el pipeline upstream |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; procesa audio) |
| Tipos de cuantizacion | no disponible (artefactos Core ML; no se documentan variantes de cuantización) |
| Idiomas soportados | no disponible en el repo; la model card menciona 99 idiomas soportados por el producto OneMira C1, no por el artefacto en sí |
| Licencia | cc-by-4.0 |
| Formato de pesos | Core ML (`.mlmodel`/`.mlpackage` según artefactos); no se listan safetensors ni GGUF |

## Arquitectura y entrenamiento

El artefacto no entrena nada: es una conversión de un pipeline de diarización de hablantes a Core ML. La cadena de procedencia es pyannote/speaker-diarization-community-1 (modelo original, CC BY 4.0) → FluidInference/speaker-diarization-coreml (conversión Core ML en revisión fija) → este repositorio de OneMira (espejo byte a byte). La model card indica que la conversión del grafo de embeddings expone características crudas antes de la normalización L2 para preservar la semántica de centrado PLDA del pipeline upstream, y que el `NOTICE.txt` incluye la atribución, el texto de licencia y el aviso Apache-2.0 del pipeline nativo FluidAudio.

No se documentan en la información disponible el número de tokens ni la composición del dataset de entrenamiento, ni si hubo RLHF/DPO (no aplica a un modelo de diarización). Tampoco se detalla la arquitectura interna exacta del modelo pyannote subyacente (segmentación, embeddings, clustering) más allá de su función. El repositorio declara explícitamente limitaciones de procedencia de la conversión histórica, tal como las describe FluidInference, y no afirma que la conversión upstream sea reproducible.

## Capacidades

- Diarización de hablantes: separación y etiquetado de múltiples hablantes en audio, ejecutada localmente en macOS mediante Core ML.
- Procesamiento offline: funciona en el dispositivo tras la descarga inicial del modelo, sin subida obligatoria a la nube ni límite recurrente de minutos.
- Eficiencia energética: ejecución nativa en Apple Core ML, orientada a bajo consumo en hardware Apple.
- Preservación de semántica PLDA: el grafo de embeddings expone características crudas antes de la normalización L2 para mantener el centrado PLDA upstream.
- Integración en pipeline: actúa como etapa de diarización dentro del worker de etiquetado de hablantes de OneMira.
- No incluye generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo thinking; no es un LLM.
- Capacidades multilingües: no documentadas para el artefacto; la mención de 99 idiomas corresponde al producto OneMira C1, no al modelo.

## Casos de uso

- Transcripción de reuniones con etiquetado de hablantes: el artefacto se inserta como etapa de diarización tras la transcripción para atribuir cada segmento a un hablante, ejecutándose en local en macOS y evitando subir el audio a la nube.
- Entrevistas y periodismo: separar entrevistador y entrevistado en grabaciones largas sin conexión, preservando la privacidad de las fuentes al no salir el audio del dispositivo.
- Notas de voz personales: etiquetar hablantes en grabaciones de un dispositivo como OneMira C1 para generar resúmenes y actas con atribución correcta de intervenciones.
- Análisis de llamadas de atención al cliente: identificar turnos de agente y cliente en grabaciones almacenadas localmente, útil para auditoría de calidad sin cumplimiento cloud.
- Investigación cualitativa: procesar corpus de entrevistas o grupos focales en un Mac, generando etiquetas de hablante reproducibles y verificables gracias a los SHA-256 registrados en `SOURCE.json`.
- Pipelines de accesibilidad: generar subtítulos o transcripciones con identificación de hablante para vídeos y podcasts procesados en local.
- Prototipado de aplicaciones macOS: integrar la diarización en apps nativas mediante Core ML, aprovechando la eficiencia energética en portátiles Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser Core ML en macOS, el cómputo se reparte entre CPU, GPU y Neural Engine con memoria unificada, no con VRAM dedicada.
- GPU recomendadas: hardware Apple con soporte Core ML (chips de la familia Apple Silicon); no se documentan requisitos mínimos ni modelos concretos.
- ¿Cabe en consumer GPU? El artefacto está pensado para ejecutarse en Macs de consumo con Apple Silicon; no se especifican requisitos de memoria.
- Opciones de despliegue: Apple Core ML en macOS (runtime nativo). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Contexto | Disponibilidad | Notas |
|---|---|---|---|---|---|
| onemira/community-1-diarization-coreml | Diarización de hablantes en Core ML | CC BY 4.0 | no aplica (audio) | Hugging Face, 111 descargas | Espejo de pyannote community-1 convertido a Core ML |
| pyannote/speaker-diarization-community-1 | Diarización de hablantes (upstream) | CC BY 4.0 | no aplica (audio) | Hugging Face | Modelo original del que deriva este artefacto |
| FluidInference/speaker-diarization-coreml | Conversión Core ML de diarización | no disponible en la información | no aplica (audio) | Hugging Face | Fuente directa de la conversión usada aquí |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona ni responde preguntas; cualquier expectativa de LLM es incorrecta.
- Procedencia: la conversión histórica tiene limitaciones de procedencia descritas por FluidInference; el repositorio no garantiza que la conversión upstream sea reproducible.
- Sesgos: no documentados en la información disponible; los sesgos del modelo pyannote subyacente (por ejemplo, en acentos o calidad de audio) no se detallan aquí.
- Alucinación: no aplica en el sentido de generación de texto, pero la diarización puede producir errores de asignación de hablante en audio solapado o ruidoso; no se documentan tasas de error.
- Limitaciones de idioma: no documentadas para el artefacto; la afirmación de 99 idiomas corresponde al producto comercial, no al modelo.
- Licencia: CC BY 4.0 permite uso comercial con atribución; es necesario conservar la atribución a pyannote y a FluidInference, y revisar el `NOTICE.txt` (incluye aviso Apache-2.0 del pipeline FluidAudio).
- Plataforma: depende de Apple Core ML en macOS; no es portable a Linux o Windows sin conversión adicional.
- Producción: al ser un espejo de artefactos y no una aplicación ni un servicio en la nube, la integración, el versionado y la verificación de integridad (SHA-256) corren a cargo del usuario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/onemira/community-1-diarization-coreml
- Modelo original pyannote: https://huggingface.co/pyannote/speaker-diarization-community-1
- Conversión Core ML de FluidInference: https://huggingface.co/FluidInference/speaker-diarization-coreml
- Producto OneMira C1: https://onemira.com/products/c1
- OneMira C1 en Amazon US: https://www.amazon.com/dp/B0HM6YDLJ4
- Comparativas OneMira: https://onemira.com/compare
- Guía de grabadora sin suscripción: https://onemira.com/ai-voice-recorder-without-subscription
- Dataset TCO de grabadoras de voz: https://huggingface.co/datasets/onemira/ai-voice-recorder-without-subscription-2026
- Servidor MCP OKF Wiki: https://github.com/onemira-space/okf-wiki-mcp
- Registro MCP: https://registry.modelcontextprotocol.io/v0.1/servers?search=okf-wiki-mcp
- Validador OKF Markdown: https://www.npmjs.com/package/okf-markdown
- Tarjeta del servidor MCP: https://onemira.com/.well-known/mcp/server-card.json
- Plantillas de actas de reunión: https://onemira.com/meeting-minutes-templates
