# xtools-at/Dragan-4B-Croatian-Qwen3.5

## Resumen
Dragan 4B Croatian Qwen3.5 es un ajuste fino supervisado (SFT) en croata desarrollado por xtools-at sobre el modelo base `xtools-at/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic`, que a su vez deriva de la arquitectura Qwen3.5-4B. El modelo está diseñado para razonar, conversar y usar herramientas de forma nativa en croata estándar, evitando problemas típicos de los modelos Qwen de base en este idioma: calcos rígidos del inglés, orden de clíticos incorrecto, deriva hacia vocabulario serbio/ekavo y pérdida de calidad cuando se razona en croata.

Se trata de una versión experimental de pre-lanzamiento, bajo evaluación interna, entrenada con un mix de SFT de 7.500 entradas que combina datos sintéticos en croata con trazas de razonamiento en inglés como buffer de repetición. El pipeline declarado es `image-text-to-text`, aunque la model card describe el modelo como un LLM conversacional con capacidades de razonamiento y tool-use; las capacidades multimodales no se detallan más allá de la etiqueta del pipeline.

Es relevante porque cubre un nicho poco atendido (croata nativo con razonamiento en cadena de pensamiento) y porque su licencia `other` y sus etiquetas `uncensored`/`decensored`/`heretic` lo sitúan en el espacio de modelos sin filtros de seguridad, lo que exige evaluar con cuidado antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5-4B, segun model card) |
| Parametros totales | 4B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (max_seq_len de entrenamiento: 8192) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, probablemente bf16) |
| Idiomas soportados | hr, en, zh, es, ru, ja |
| Licencia | other |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo parte de la arquitectura Qwen3.5-4B y se ha ajustado mediante LoRA SFT en bf16 con enmascaramiento de pérdida solo en turnos del asistente. Los hiperparámetros documentados son r=16, alpha=32, learning rate 2e-4, 1,3 épocas y longitud máxima de secuencia 8192. La pérdida de entrenamiento reportada es 0,699 y la de evaluación 0,787 sobre un holdout proporcional del 5 %.

El mix de entrenamiento suma 7.500 entradas: 2.100 del dataset sintético propio `Dragan-HR-Croatian-Synthetic-Reasoning-Gemini4-Neon-2200x` (escritura práctica, lektura, extracción, STEM, RAG, dialectos, decodificación legal/administrativa, tutoría, localización de UI, antisycophancy y uso agéntico de herramientas) y 5.400 de subconjuntos de datasets abiertos (croguana para chat, wiki, NER y aritmética en croata; Jackrong y lambda como buffer de razonamiento y trazas agénticas en inglés). No se documenta RLHF ni DPO. La innovación destacable es el entrenamiento explícito con trazas de razonamiento en croata (etiquetas think) para que el modelo no piense en inglés y traduzca al vuelo.

## Capacidades
- Generación de texto y conversación multi-turno en croata estándar y en inglés, con soporte adicional declarado para chino, español, ruso y japonés.
- Razonamiento en cadena de pensamiento en croata nativo (etiquetas think).
- Generación y depuración de código, incluyendo flujos de depuración en terminal.
- Tool calling y uso de herramientas multi-paso, con flujos de `web_search` y recuperación tras fallos.
- Flujos agénticos con razonamiento multi-paso y workflows de agente.
- RAG fundamentado y diálogos antisycophancy.
- Comprensión de entradas "sucias": prompts sin diacríticos, dialectos regionales (kajkavski, čakavski) y code-switching Cro-English, respondiendo en croata estándar.
- Lektura y corrección ortotipográfica: declinaciones, č/ć, ije/je, colocación de clíticos y desanglicanización de traducciones rígidas.
- Extracción estructurada y reconocimiento de entidades nombradas (NER) en croata.
- Razonamiento aritmético y cuantitativo paso a paso.
- Capacidad multimodal declarada por el pipeline `image-text-to-text`, aunque no se detalla en la model card.

## Casos de uso
- Lektura y corrección editorial en croata: el modelo se entrenó específicamente en declinaciones, č/ć, ije/je y colocación de clíticos, por lo que puede revisar textos administrativos, legales o periodísticos y devolver versiones en croata estándar limpio.
- Atención al cliente en croata: gestiona conversaciones multi-turno con entradas sin diacríticos o con dialectos regionales y responde en estándar, lo que encaja con usuarios reales que escriben rápido desde el móvil.
- Generación de código en producción: soporta tool calling y flujos de depuración en terminal, por lo que puede integrarse en pipelines de CI/CD para tareas de corrección y razonamiento sobre errores.
- Agentes con búsqueda web: los flujos `web_search` multi-paso y de recuperación tras fallos permiten construir agentes de investigación que razonen en croata y citen fuentes.
- RAG sobre documentación croata: con entrenamiento en RAG fundamentado y QA sobre wiki croata, es adecuado para asistentes internos sobre normativa, manuales o bases de conocimiento locales.
- Extracción estructurada y NER: el subconjunto `hr-ner-chat` lo entrena para extraer entidades y estructuras de documentos en croata, útil en digitalización de archivos administrativos.
- Tutoría y razonamiento matemático en croata: el subconjunto `hr-arithmetic` y las trazas de razonamiento permiten usarlo como tutor paso a paso en colegios o plataformas educativas croatas.
- Localización de interfaces: entrenado en localización de UI, puede traducir y adaptar cadenas de producto al croata estándar evitando calcos del inglés.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta pérdidas de entrenamiento (0,699) y evaluación (0,787) sobre un holdout del 5 %, sin métricas de MMLU, HumanEval, GSM8K ni comparativas con otros modelos.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 4B en bf16 se sitúa en torno a 8-10 GB, y en cuantización de 4 bits alrededor de 3-4 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría en GPUs de consumo como RTX 4090, RTX 3090 o RTX 4080 en bf16, y en GPUs de gama media con cuantización.
- Cabe en consumer GPU: sí, previsiblemente en RTX 4090/3090 en bf16 y en GPUs de 8 GB con cuantización de 4 bits (estimación no confirmada).
- Opciones de despliegue: transformers (documentado en la model card); vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dragan 4B Croatian Qwen3.5 | 4B | no disponible | Croata nativo, razonamiento y tool-use | other | Hugging Face (49 descargas, 3 likes) |
| xtools-at/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic | 4B | no disponible | Modelo base del que deriva Dragan | other | Hugging Face |
| Qwen3.5-4B (familia base) | 4B | no disponible | LLM generalista multilingüe | no disponible | Hugging Face |

La comparativa se limita al modelo base y a su merge predecesor, ya que no se han proporcionado datos de benchmarks ni de otros modelos comparables en croata. No disponible información sobre alternativas específicas en croata con las que comparar parámetros, contexto y rendimiento.

## Limitaciones y advertencias
- Versión experimental de pre-lanzamiento bajo evaluación interna: no debe asumirse estabilidad para producción.
- Etiquetas `uncensored`, `decensored` y `heretic`: el modelo ha sido deliberadamente despurificado, por lo que puede generar contenido sensible o inapropiado sin filtros; requiere moderación externa en aplicaciones expuestas a usuarios.
- Riesgo de alucinación: no hay benchmarks publicados que cuantifiquen la fiabilidad factual; el entrenamiento con trazas sintéticas puede favorecer respuestas plausibles pero incorrectas.
- Licencia `other`: no se especifican los términos exactos en la información disponible; es imprescindible revisar el archivo de licencia antes de cualquier uso comercial.
- Longitud de contexto: no documentada; el entrenamiento usó max_seq_len de 8192, por lo que contextos mayores no están garantizados.
- Idiomas: el foco es croata e inglés; el soporte de zh, es, ru y ja es declarado pero no evaluado en la model card.
- Recuento de parámetros no verificado: el tamaño de 4B proviene del nombre del modelo y no de un recuento oficial.
- Capacidad multimodal declarada por el pipeline (`image-text-to-text`) sin documentación de cómo se activa ni qué tareas de visión cubre.
- El modelo base incorpora merges SLERP de otros modelos (Claude Opus, DeepSeek) cuyas licencias pueden imponer restricciones adicionales no detalladas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/xtools-at/Dragan-4B-Croatian-Qwen3.5
- Modelo base: https://huggingface.co/xtools-at/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic
- Perfil del autor: https://huggingface.co/xtools-at
- Dataset sintético propio: https://huggingface.co/datasets/xtools-at/Dragan-HR-Croatian-Synthetic-Reasoning-Gemini4-Neon-2200x
- Colección croguana: https://huggingface.co/croguana
- Dataset croguana/hy4-croatian-synthetic-v1: https://huggingface.co/datasets/croguana/hy4-croatian-synthetic-v1
- Dataset croguana/hr-wiki-instruct: https://huggingface.co/datasets/croguana/hr-wiki-instruct
- Dataset croguana/hr-ner-chat: https://huggingface.co/datasets/croguana/hr-ner-chat
- Dataset croguana/hr-arithmetic: https://huggingface.co/datasets/croguana/hr-arithmetic
- Dataset Jackrong/DeepSeek-V4-Distill-8000x: https://huggingface.co/datasets/Jackrong/DeepSeek-V4-Distill-8000x
- Dataset Jackrong/Claude-opus-4.6-TraceInversion-9000x: https://huggingface.co/datasets/Jackrong/Claude-opus-4.6-TraceInversion-9000x
- Dataset Jackrong/Claude-opus-4.7-TraceInversion-5000x: https://huggingface.co/datasets/Jackrong/Claude-opus-4.7-TraceInversion-5000x
- Dataset lambda/hermes-agent-reasoning-traces: https://huggingface.co/datasets/lambda/hermes-agent-reasoning-traces
