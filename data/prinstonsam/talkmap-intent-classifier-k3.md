# prinstonsam/talkmap-intent-classifier-k3

## Resumen

Talkmap-intent-classifier-k3 es un adaptador LoRA de clasificación de texto multi-etiqueta publicado por el usuario prinstonsam en Hugging Face. Se trata de un fine-tuning del modelo base Qwen/Qwen3.5-4B, orientado a la clasificación de intenciones (intent classification) en el contexto de la plataforma Talkmap. El adaptador se distribuye en formato PEFT con pesos safetensors y licencia Apache 2.0, aunque el acceso al repositorio está restringido y requiere aceptar condiciones en Hugging Face.

El modelo resuelve el problema de asignar una o varias etiquetas de intención a un texto de entrada, una tarea habitual en sistemas de enrutamiento de conversaciones, análisis de tickets de soporte y clasificación de consultas de clientes. Al estar construido sobre un modelo de 4B parámetros, ofrece un equilibrio entre capacidad de comprensión semántica y coste de inferencia moderado, lo que lo hace adecuado para despliegues en producción con requisitos de latencia razonables.

La relevancia actual del modelo radica en su especialización: en lugar de emplear un LLM generalista para clasificación, el adaptador LoRA permite reutilizar la base Qwen3.5-4B con un ajuste ligero y eficiente en parámetros, reduciendo el coste de entrenamiento y almacenamiento. No obstante, la información pública disponible es muy limitada: no se han publicado resultados de benchmarks, detalles del dataset de entrenamiento ni documentación técnica extensa en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen3.5-4B) |
| Parametros totales | 4B (modelo base); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-4B, valor no confirmado en la informacion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) aplicado sobre Qwen/Qwen3.5-4B, un transformer decoder-only de 4.000 millones de parámetros. La técnica LoRA congela los pesos del modelo base e introduce matrices de baja dimensión entrenables en las capas de atención y feed-forward, lo que reduce drásticamente el número de parámetros actualizados durante el fine-tuning y el tamaño del artefacto resultante. El adaptador se carga mediante la librería PEFT y se combina con el modelo base en tiempo de inferencia.

La tarea de ajuste es clasificación multi-etiqueta de texto (multi-label classification), según los tags del repositorio. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, el número de tokens vistos ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. El repositorio tiene un tamaño de 0.0 GB, lo que sugiere que los pesos del adaptador son muy ligeros o que el contenido aún no se ha publicado completamente.

## Capacidades

- Clasificación de texto multi-etiqueta: asignación de una o varias intenciones a un texto de entrada.
- Comprensión semántica heredada del modelo base Qwen3.5-4B para textos en inglés.
- Especialización en dominios de conversación e intenciones, presumiblemente orientada a la plataforma Talkmap.
- Soporte de tool calling / function calling: no confirmado para este adaptador (depende del modelo base y del fine-tuning).
- Soporte de agentes y razonamiento multi-paso: no confirmado; el adaptador está especializado en clasificación, no en generación abierta.
- Capacidades multilingües: limitadas al inglés según el tag de idioma del repositorio.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Enrutamiento de tickets de soporte: el adaptador clasifica cada ticket entrante en una o varias categorías de intención, permitiendo dirigirlo automáticamente al equipo o cola correspondiente. Su naturaleza multi-etiqueta es útil cuando un ticket aborda varios temas a la vez.
- Análisis de conversaciones de atención al cliente: sobre transcripciones o mensajes en inglés, el modelo etiqueta las intenciones de cada turno para generar métricas de motivos de contacto y detectar patrones recurrentes.
- Moderación y triaje de consultas: clasificación previa de mensajes para separar consultas comerciales, incidencias técnicas, reclamaciones y solicitudes de información antes de pasarlas a un agente humano o a un LLM generativo.
- Clasificación de correos y formularios web: integración en pipelines de ingestión para etiquetar automáticamente comunicaciones entrantes según su intención, facilitando la priorización y el análisis posterior.
- Etiquetado asistido para anotación humana: el adaptador puede pre-etiquetar grandes volúmenes de texto en inglés, reduciendo el esfuerzo de anotadores humanos en la construcción de datasets de intenciones.
- Análisis de voz del cliente (VoC): clasificación de encuestas, reseñas y comentarios en inglés por intención para alimentar dashboards de experiencia de cliente y detectar áreas de mejora.
- Investigación en clasificación multi-etiqueta: al ser un adaptador LoRA ligero y con licencia Apache 2.0, sirve como punto de partida para experimentos académicos sobre fine-tuning eficiente en tareas de clasificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3.5-4B requiere aproximadamente 8 GB en FP16 (4B parámetros × 2 bytes), más el overhead del adaptador LoRA (muy reducido, típicamente decenas de MB). En cuantización de 8 bits se estiman unos 4-5 GB; en 4 bits, alrededor de 2,5-3 GB. Estas cifras son estimaciones basadas en el tamaño del modelo base, no en datos publicados del adaptador.
- GPU recomendadas: A100, H100 o L40S para despliegues de alta concurrencia; RTX 4090, RTX 3090 o RTX A6000 para entornos de desarrollo y producción de baja latencia.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB de VRAM en FP16 (RTX 3070/4060 Ti o superiores) y en tarjetas con 4-6 GB si se emplea cuantización.
- Opciones de despliegue: vLLM, TGI (Text Generation Inference), llama.cpp (si se convierte el modelo base a GGUF y se aplica el adaptador), Ollama (mediante conversión) y Hugging Face Transformers con PEFT para cargar el adaptador.
- Latencia y throughput estimados: no disponibles. Al ser una tarea de clasificación sobre un modelo de 4B, la latencia dependerá del hardware y del número de etiquetas; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| prinstonsam/talkmap-intent-classifier-k3 | 4B (base) + LoRA | No disponible | Clasificación multi-etiqueta | Apache 2.0 | Gated en Hugging Face |
| Qwen/Qwen3.5-4B (modelo base) | 4B | No disponible en la informacion | Generación y comprensión general | Apache 2.0 (según repositorio base) | Público en Hugging Face |
| Adaptadores LoRA de clasificación genéricos (p. ej. sobre BERT/RoBERTa) | 100M-400M | 512-4096 tokens típicamente | Clasificación de texto | Variable | Públicos en Hugging Face |

La comparativa con alternativas específicas de clasificación de intenciones no está disponible en la información proporcionada. El modelo base Qwen3.5-4B es la referencia directa más relevante, ya que el adaptador hereda su arquitectura, contexto y capacidades lingüísticas, añadiendo la especialización en clasificación multi-etiqueta.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso en pipelines automatizados o entornos corporativos con políticas de acceso estrictas.
- Idiomas: el tag de idioma indica únicamente inglés; el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Sesgos: no se ha publicado información sobre sesgos del adaptador ni sobre la composición del dataset de entrenamiento, por lo que no es posible evaluar sesgos de dominio, género o culturales.
- Riesgo de alucinación: al ser un modelo de clasificación, el riesgo principal no es la alucinación generativa sino la asignación incorrecta de etiquetas, especialmente en textos ambiguos o fuera de la distribución de entrenamiento.
- Limitaciones de contexto: se desconoce la longitud máxima de entrada soportada; textos largos pueden truncarse o degradar la clasificación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso gated puede imponer condiciones adicionales que deben revisarse antes de su uso en producción.
- Falta de documentación: no hay model card detallada, benchmarks ni ejemplos de uso publicados, lo que dificulta la validación técnica previa a su adopción.
- Tamaño del repositorio de 0.0 GB: sugiere que los pesos pueden no estar completamente disponibles o que el adaptador es extremadamente ligero; conviene verificar la integridad del artefacto tras aceptar el acceso.

## Enlaces

- Hugging Face: https://huggingface.co/prinstonsam/talkmap-intent-classifier-k3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Librería PEFT: https://huggingface.co/docs/peft
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
