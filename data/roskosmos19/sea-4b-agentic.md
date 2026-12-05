# roskosmos19/Sea-4B-Agentic

## Resumen

Sea-4B-Agentic es un modelo vision-lenguaje de aproximadamente 4.700 millones de parámetros publicado por el usuario roskosmos19 en Hugging Face. Se trata de un ajuste sobre Qwen/Qwen3.5-4B, el modelo multimodal de Alibaba con arquitectura híbrida de atención lineal y atención completa. El modelo se presenta bajo la etiqueta "system-one" y "agentic", orientado a producir decisiones rápidas, tipificadas y con estimación de confianza, así como a planificar y usar herramientas cuando la tarea requiere varios pasos.

La model card incluye una corrección explícita del 23 de noviembre de 2026 que resulta crítica para evaluar el modelo: los pesos son exactamente los de Qwen3.5-4B sin modificar, y el comportamiento diferencial proviene únicamente del system prompt por defecto y de la plantilla de chat. Es decir, no existe un entrenamiento adicional verificable sobre el checkpoint base. El repositorio también documenta una corrección previa del 13 de noviembre de 2026 en la que se sustituyeron config.json, tokenizer y preprocesador, que eran inconsistentes con los pesos, por versiones correctas.

Por tanto, el interés práctico del modelo reside en el empaquetado: una configuración lista para usar con un prompt de sistema orientado a decisiones estructuradas, plantilla oficial de Qwen3.5 con soporte de herramientas, thinking e imágenes/vídeo, y licencia Apache 2.0. El contexto declarado es de 262.144 tokens y el vocabulario de 248.320 entradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (atencion lineal Gated DeltaNet + atencion completa, proporcion 3:1), con encoder de vision |
| Parametros totales | 4.659.865.088 (~4,7B incluyendo encoder de vision; modelo de texto ~4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | en, de, zh, fr, es, it |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3.5, que combina capas de atención lineal Gated DeltaNet con capas de atención completa en una proporción 3:1, más un encoder de vision para entrada de imagen y vídeo. Consta de 32 capas más una capa MTP (multi-token prediction), con un vocabulario de 248.320 tokens y precisión bfloat16. El pipeline declarado es image-text-to-text, por lo que acepta texto, imagen y vídeo como entrada y genera texto.

No se documenta ningún proceso de entrenamiento adicional, RLHF, DPO ni composición de dataset por parte del autor. La corrección de la model card indica que los pesos son los de Qwen3.5-4B sin cambios y que el comportamiento "system-one" y "agentic" se obtiene exclusivamente mediante el system prompt por defecto y la plantilla de chat. La innovación efectiva del repositorio es de empaquetado: configuración coherente con los pesos, plantilla oficial de Qwen3.5 con soporte de herramientas, thinking e imágenes/vídeo, y generation_config.json que detiene la generación en el token de fin de turno. El autor advierte que se requiere una versión reciente de transformers con soporte de model_type qwen3_5.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Qwen3.5-4B.
- Comprensión de imágenes y vídeo (pipeline image-text-to-text), útil para preguntas sobre capturas de pantalla o contenido visual.
- Decisiones tipificadas con el formato Choice / Score / Noul y estimación de confianza, guiadas por el system prompt por defecto.
- Modo thinking: por defecto el modelo razona antes de responder usando etiquetas think; con enable_thinking=False responde de forma directa, adecuado para decisiones rápidas.
- Soporte de tool calling / function calling mediante la plantilla oficial de Qwen3.5.
- Planificación y uso de herramientas en tareas de varios pasos (orientación agentic declarada).
- Capacidades multilingües en inglés, alemán, chino, francés, español e italiano.
- Salidas estructuradas y concisas orientadas a integración en software, aunque sin garantía formal sin decodificación restringida.

## Casos de uso

- Enrutamiento de tickets y clasificación: el modelo puede recibir el texto de un ticket y devolver una etiqueta del conjunto Choice junto con una confianza entre 0 y 1, lo que permite derivar casos ambiguos a revisión humana.
- Guardrails y moderación en aplicaciones: con enable_thinking=False produce decisiones rápidas y tipificadas sobre si una entrada es aceptable, con un score de confianza que puede usarse como umbral configurable.
- Agentes con uso de herramientas: la plantilla de chat oficial soporta tool calling, de modo que el modelo puede encadenar llamadas a funciones en flujos de varios pasos, como consultas a APIs internas o recuperación de datos.
- Análisis de capturas de pantalla: al ser multimodal, puede responder preguntas sobre imágenes de interfaz, mensajes de error o documentación visual, útil en soporte técnico y QA.
- Extracción de scores en pipelines de datos: para tareas de puntuación (relevancia, calidad, similitud), el formato Score con confianza facilita la integración en procesos de filtrado y ranking.
- Asistente de desarrollo en local: con ~4,7B parámetros en bfloat16 y licencia Apache 2.0, puede desplegarse en infraestructura propia para autocompletado, explicación de código o consultas sobre fragmentos de vídeo e imagen.
- Evaluación de documentos con contexto largo: su ventana de 262.144 tokens permite procesar informes extensos o transcripciones completas sin trocear en exceso, combinando texto e imágenes embebidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 9,3 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda un mínimo de 12-16 GB para secuencias cortas.
- Cuantización: no se documentan versiones GGUF, AWQ ni GPTQ oficiales; sería necesario generarlas a partir de los safetensors. En cuantización de 8 bits cabría en torno a 5-6 GB y en 4 bits en torno a 3 GB, aunque estos valores son estimaciones y no datos publicados.
- GPU recomendadas: A100 40/80 GB o H100 para contexto completo de 262.144 tokens y cargas concurrentes; RTX 4090 (24 GB) para inferencia en bfloat16 con contextos moderados; RTX 3090/4080 (16-24 GB) para uso individual.
- GPU de consumo: sí cabe en RTX 4090 y, con cuantización, potencialmente en GPUs de 8-12 GB, siempre que se genere una versión cuantizada.
- Opciones de despliegue: transformers con AutoModelForImageTextToText y AutoProcessor (ruta documentada por el autor); vLLM, TGI o llama.cpp no están confirmados para este model_type y requerirían verificar soporte de qwen3_5.
- Latencia y throughput: no se han publicado mediciones en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Notas |
|---|---|---|---|---|---|
| Sea-4B-Agentic | ~4,7B | 262.144 | texto, imagen, video | Apache 2.0 | Pesos de Qwen3.5-4B sin cambios; comportamiento via system prompt |
| Qwen/Qwen3.5-4B | ~4,7B | 262.144 | texto, imagen, video | Apache 2.0 | Modelo base oficial; mismo rendimiento subyacente |
| Modelos dense de ~4B de la familia Qwen3 | ~4B | no disponible | texto | Apache 2.0 | Alternativa solo texto, sin encoder de vision |

La comparación con otras alternativas de la misma categoría (modelos vision-lenguaje de 3-5B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Los pesos no han sido modificados respecto a Qwen3.5-4B; no debe esperarse una mejora de rendimiento atribuible a fine-tuning, solo al prompt y la plantilla.
- Los valores de confianza los genera el propio modelo y no están formalmente calibrados; deben validarse sobre datos propios antes de usarlos como umbrales en producción.
- La salida estructurada no está garantizada sin decodificación restringida (constrained decoding); conviene imponer esquemas o validación posterior.
- Riesgo de alucinación inherente a un modelo de 4B, especialmente en razonamiento matemático complejo o contextos muy largos.
- Aunque declara soporte de seis idiomas, el rendimiento relativo por idioma no está documentado; el español podría ser más débil que el inglés o el chino.
- El historial del repositorio incluye correcciones de configuración y tokenizer, lo que indica riesgo de inconsistencias si se usan revisiones antiguas; conviene fijar una revisión concreta.
- Requiere una versión reciente de transformers con soporte de model_type qwen3_5; herramientas de inferencia habituales pueden no estar adaptadas.
- Licencia Apache 2.0 permite uso comercial, pero el autor enlaza el texto de licencia a un repositorio distinto (Orca-4B-flash), lo que conviene verificar.
- El modelo tiene muy poca tracción (166 descargas, 1 like) y no hay validación independiente de su comportamiento agentic.

## Enlaces

- Hugging Face: https://huggingface.co/roskosmos19/Sea-4B-Agentic
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia referenciada: https://huggingface.co/roskosmos19/Orca-4B-flash/blob/main/LICENSE
