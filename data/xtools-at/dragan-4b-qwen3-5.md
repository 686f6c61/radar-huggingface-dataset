# xtools-at/Dragan-4B-Qwen3.5

## Resumen

Dragan-4B-Qwen3.5 es un ajuste fino supervisado (SFT) del modelo xtools-at/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic, desarrollado por el usuario xtools-at y publicado como versión experimental de pre-lanzamiento en diciembre de 2026. Su objetivo es especializar un modelo Qwen3.5 de 4.000 millones de parámetros en croata estándar, corrigiendo los sesgos típicos de los modelos multilingües genéricos cuando operan en ese idioma: calcos del inglés, orden de clíticos incorrecto y deriva hacia vocabulario ekaviano o serbio.

El modelo mantiene las capacidades de razonamiento y generación de código de su base mientras incorpora trazas de pensamiento en croata mediante etiquetas think, de modo que el modelo razona directamente en el idioma objetivo en lugar de traducir al vuelo. Según la model card se ha entrenado con un conjunto de 7.500 entradas que combina datos sintéticos propios con subconjuntos filtrados de la colección croguana y búferes de repetición en inglés procedentes de trazas de DeepSeek-V4, Claude Opus 4.6/4.7 y Hermes-agent.

El pipeline declarado es image-text-to-text, aunque la información disponible no detalla capacidades de visión, y el modelo se distribuye en formato safetensors con licencia "other". Su relevancia inmediata es que cubre un nicho poco atendido: modelos pequeños, desplegables en hardware modesto, con competencia real en croata para instrumentos, atención al cliente y extracción estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (basada en Qwen3.5-4B) |
| Parametros totales | 4B (según nombre y base; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | 8.192 tokens en entrenamiento (máximo declarado en hiperparámetros) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | hr, en, zh, es, ru, ja |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Dragan parte de la arquitectura Qwen3.5-4B a través del modelo base xtools-at/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic, un merge de tipo SLERP 2x que a su vez fusiona linajes derivados de Claude Opus y DeepSeek. Sobre esa base se aplicó un ajuste fino LoRA en bf16 con enmascaramiento de pérdida solo en turnos del asistente. Los hiperparámetros declarados son r=16, alpha=32, tasa de aprendizaje 2e-4, 1,3 épocas y longitud máxima de secuencia de 8.192 tokens. La pérdida de entrenamiento registrada es de 0,699 y la de evaluación de 0,787 sobre un holdout proporcional del 5 %.

El conjunto de entrenamiento suma 7.500 entradas. La parte croata (5.500 entradas) proviene de 2.100 ejemplos propios de xtools-at centrados en redacción práctica, lektura, extracción, STEM, RAG, dialectos, tutoría y uso de herramientas, más subconjuntos de croguana (850 entradas por dataset) que cubren conversación sintética, Wikipedia instructiva, reconocimiento de entidades y aritmética. Los 2.000 ejemplos restantes son búferes de repetición en inglés extraídos de trazas de DeepSeek-V4, Claude Opus 4.6, Claude Opus 4.7 y hermes-agent para preservar calidad de razonamiento, escritura y flujos agénticos. El modelo incluye trazas de razonamiento en croata mediante etiquetas think y está marcado como uncensored/decensored ("heretic") en el linaje base, lo que implica una reducción deliberada de los rechazos en el ajuste.

## Capacidades

- Generación de texto en croata estándar con corrección de declinaciones, distinción č/ć, ije/je y colocación de clíticos (lek­tura).
- Razonamiento paso a paso en croata mediante trazas internas con etiquetas think, evitando el razonamiento en inglés traducido.
- Generación y depuración de código, incluidos flujos de depuración asistida en terminal.
- Uso de herramientas y function calling, con flujos de tipo web_search de varios pasos y recuperación tras fallos.
- Comportamiento agéntico multi-paso y diálogos RAG fundamentados en contexto.
- Reconocimiento de entidades nombradas y extracción estructurada en croata.
- Comprensión de entradas ruidosas: prompts sin diacríticos, dialectos kajkavski y čakavski, y mezcla de croata con jerga técnica en inglés (Cro-English).
- Tutoría y explicación didáctica en croata, decodificación de textos legales y administrativos, y localización de interfaces.
- Anti-sycophancy: está entrenado para no dar la razón por defecto en discusiones.
- Multilingüe en hr, en, zh, es, ru, ja, aunque la especialización declarada es exclusivamente el croata.
- Capacidad de visión no confirmada: el pipeline se declara image-text-to-text pero la información disponible no detalla tareas de imagen.

## Casos de uso

- Corrección y edición profesional en croata: es el caso de uso mejor cubierto. El modelo puede recibir textos con calcos del inglés, declinaciones incorrectas o clíticos mal colocados y devolver una versión en estándar, útil en editoriales, agencias de marketing o comunicación institucional que producen contenido en hr.
- Localización de interfaces y software: traducción de cadenas de UI hacia croata estándar, respetando terminología técnica en inglés cuando corresponde, para equipos que traducen aplicaciones al croata sin un traductor nativo dedicado.
- Atención al cliente en croata: conversaciones multi-turno con contexto de hasta 8.000 tokens, comprensión de prompts escritos sin diacríticos (habitual en móvil) y respuesta en estándar, adecuado para chat de soporte de operadores croatas.
- Extracción de entidades y datos estructurados: sobre documentos croatas (facturas, notificaciones administrativas, contratos), el modelo puede transformar texto libre en JSON o tablas. Está entrenado específicamente con hr-ner-chat.
- Asistente para desarrolladores croatas con uso de herramientas: integración en pipelines donde el modelo decide llamadas a herramientas (búsqueda web, consola) y depura errores; reforzado con trazas de hermes-agent y datos propios de tool use.
- Tutoría educativa y explicación STEM en croata: razonamiento paso a paso en el idioma del estudiante, con especial cobertura de aritmética y problemas cuantitativos, útil en plataformas educativas locales.
- Decodificación de lengua administrativa y legal: simplificación de documentos burocráticos croatas o extracción de campos clave, un caso entrenado explícitamente en el dataset sintético.
- Asistencia en redacción multilingüe para equipos que trabajan con hr, en y es: el modelo conserva competencia en inglés, chino, español, ruso y japonés, lo que permite mantener una misma instancia para varios idiomas con sesgo favorable al croata.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta pérdida de entrenamiento de 0,699 y pérdida de evaluación de 0,787 sobre un holdout del 5 %. No hay MMLU, HumanEval, GSM8K ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia (no confirmada por el autor): aproximadamente 9,4 GB en bf16 (tamaño del repositorio), unos 2,5-3 GB en cuantizaciones de 4 bits y 5-6 GB en 8 bits, siempre que el modelo tenga realmente 4B de parámetros efectivos.
- GPU recomendadas: H100, A100, L40S o L4 para despliegue en producción en bf16; también RTX 4090 y RTX A6000.
- Consumer GPU: cabe en GPUs de 12 GB o más en cuantización 8 bits, y en GPUs de 8 GB en cuantización 4 bits; en bf16 requiere al menos 12 GB de VRAM reales para poder gestionar el KV cache dentro de 8.192 tokens.
- Opciones de despliegue: transformers (formato oficial), vLLM, TGI y llama.cpp/Ollama si el autor convierte a GGUF (no confirmado; el repo solo distribuye safetensors).
- Latencia y throughput: no disponibles públicamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dragan-4B-Qwen3.5 | 4B (sin verificar) | 8.192 tokens | Croata nativo, coding, tool use | other | Hugging Face, 138 descargas, 3 likes |
| Base: Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic | 4B (sin verificar) | No disponible | Merge general multilingüe | other | Hugging Face |
| Qwen3.5-4B (original) | 4B | No disponible en la información | Modelo general multilingüe | Según licencia Qwen (no confirmada) | Hugging Face |
| Croguana (colección de datasets croatas) | No aplica | No aplica | Datos croatas para SFT | Múltiples | Hugging Face |

No se dispone de comparativas numéricas publicadas entre Dragan y otros modelos croatas de tamaño similar; la única referencia indirecta es que la model card afirma que el modelo base "ya sabe algo de croata" pero incurre en calcos y deriva serbia.

## Limitaciones y advertencias

- Es una versión preliminar en evaluación interna según la propia model card; no hay benchmarks publicados que avalen calidad en producción.
- Licencia "other" sin texto completo en la información disponible: es imprescindible que el usuario la revise antes de un uso comercial, especialmente teniendo en cuenta la dependencia de datasets con licencias diversas (Apache-2.0, MIT, CC BY-SA 4.0, CC BY 4.0, Tencent Hy License 1.0).
- El linaje base está marcado como "heretic" y el modelo como "decensored": los filtros de seguridad son más laxos de lo habitual, lo que aumenta el riesgo de respuestas problemáticas y exige moderación en producción.
- El modelo declara capacidades image-text-to-text en el pipeline pero la información no detalla tareas de visión; no conviene asumir que funciona como modelo multimodal.
- Riesgo de alucinación: es un SFT a 4B con 1,3 épocas, con dataset sintético en parte generado por otro modelo (Dragan-HR-Croatian-Synthetic-Reasoning-Gemini4-Neon-2200x); no hay evaluación de factualidad.
- El contexto declarado de 8.192 tokens es el de entrenamiento, no necesariamente el máximo nativo de la arquitectura; contextos superiores no están validados.
- El entrenamiento con búferes en inglés (DeepSeek-V4, Claude Opus) supone que el modelo puede presentar deriva hacia vocabulario técnico en inglés o trazas de razonamiento en inglés en prompts ambiguos.
- No hay resultados de evaluación en idiomas distintos del croata, por lo que su calidad en es, ru, ja, zh o en fuera del búfer de repetición no está verificada.
- El identificador en el snippet de quickstart (xtools-at/Dragan-4B-Croatian-Qwen3.5) no coincide con el ID del repo (xtools-at/Dragan-4B-Qwen3.5); conviene verificar el nombre antes de utilizar el snippet.
- El tamaño del repositorio (9,4 GB) con un modelo de 4B en safetensors sugiere que puede contener varios pesos o precisiones; el usuario debe inspeccionar el repo antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xtools-at/Dragan-4B-Qwen3.5
- Modelo base: https://huggingface.co/xtools-at/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic
- Perfil del autor: https://huggingface.co/xtools-at
- Dataset propio del autor: https://huggingface.co/datasets/xtools-at/Dragan-HR-Croatian-Synthetic-Reasoning-Gemini4-Neon-2200x
- Colección croguana: https://huggingface.co/croguana
- Dataset croguana hy4-croatian-synthetic-v1: https://huggingface.co/datasets/croguana/hy4-croatian-synthetic-v1
- Dataset croguana hr-wiki-instruct: https://huggingface.co/datasets/croguana/hr-wiki-instruct
- Dataset croguana hr-ner-chat: https://huggingface.co/datasets/croguana/hr-ner-chat
- Dataset croguana hr-arithmetic: https://huggingface.co/datasets/croguana/hr-arithmetic
- Dataset Jackrong DeepSeek-V4-Distill-8000x: https://huggingface.co/datasets/Jackrong/DeepSeek-V4-Distill-8000x
- Dataset Jackrong Claude-opus-4.6-TraceInversion-9000x: https://huggingface.co/datasets/Jackrong/Claude-opus-4.6-TraceInversion-9000x
- Dataset Jackrong Claude-opus-4.7-TraceInversion-5000x: https://huggingface.co/datasets/Jackrong/Claude-opus-4.7-TraceInversion-5000x
- Dataset lambda hermes-agent-reasoning-traces: https://huggingface.co/datasets/lambda/hermes-agent-reasoning-traces
