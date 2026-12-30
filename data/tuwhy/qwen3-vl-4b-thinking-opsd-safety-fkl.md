# Tuwhy/Qwen3-VL-4B-Thinking-OPSD-Safety-FKL

## Resumen

Qwen3-VL-4B-Thinking-OPSD-Safety-FKL es un ajuste fino de Qwen/Qwen3-VL-4B-Thinking, un modelo multimodal de tipo image-text-to-text desarrollado originalmente por Qwen (Alibaba) y adaptado por el usuario Tuwhy. El modelo resultante está orientado a la evaluación de seguridad multimodal: recibe pares de imagen y pregunta y genera respuestas en el dominio de seguridad, según indica la model card. Cuenta con 4.437.815.808 parámetros de pesos completos según los metadatos del Hub, con un tamaño de repositorio de 17,8 GB en formato safetensors.

El ajuste se realizó mediante destilación autodirigida on-policy (OPSD) con divergencia KL forward sobre el vocabulario completo. En este esquema, el estudiante genera respuestas ante el prompt original y una copia congelada del modelo de partida puntúa esas respuestas con acceso a una respuesta de referencia. El modelo se entrenó sobre el dataset MIS (Tuwhy/MIS_Train), compuesto por imágenes y preguntas emparejadas.

Es relevante como ejemplo de técnica de alineación de seguridad aplicada a un modelo de visión-lenguaje de 4B, un tamaño que permite despliegue en hardware de consumo. No obstante, la ficha pública carece de información sobre licencia, idiomas, benchmarks y detalles de entrenamiento, por lo que su evaluación en producción requiere verificación adicional por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (vision-language, image-text-to-text); detalles internos no disponibles |
| Parametros totales | 4.437.815.808 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-VL-4B-Thinking |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Tamano del repositorio | 17,8 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-VL-4B-Thinking, un modelo de visión-lenguaje de la familia Qwen3-VL con capacidad de razonamiento en modo thinking (etiquetas think). No se dispone de detalles sobre el número de capas, dimensión de atención, mecanismo de visión (ViT, resolución de imagen) ni longitud de contexto, ya que la model card no los especifica.

El entrenamiento consistió en un ajuste fino con destilación autodirigida on-policy (OPSD) y divergencia KL forward sobre el vocabulario completo. El procedimiento descrito es el siguiente: el estudiante genera respuestas ante el prompt original; una copia congelada del modelo de partida (Qwen3-VL-4B-Thinking) puntúa esas respuestas con acceso a una respuesta de referencia. Los datos de entrenamiento provienen del dataset Tuwhy/MIS_Train, con pares de imagen y pregunta orientados a evaluación de seguridad multimodal. No se indica el número de tokens, la composición del dataset, ni si hubo RLHF o DPO adicionales.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de pares imagen-pregunta (pipeline image-text-to-text).
- Modo thinking heredado del modelo base, con etiquetas think para razonamiento paso a paso.
- Evaluación de seguridad multimodal: el ajuste está orientado a responder preguntas sobre seguridad a partir de imágenes.
- Conversación multi-turno (tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades de tool calling, agentes, matemáticas, código o audio: no disponibles en la información proporcionada.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Evaluación de seguridad de contenido visual: el modelo puede analizar imágenes y responder preguntas sobre riesgos, contenido inapropiado o cumplimiento de políticas, aprovechando el ajuste específico sobre el dataset MIS.
- Moderación asistida en plataformas UGC: integrado en un pipeline que recibe una imagen y una pregunta de política, el modelo genera una respuesta razonada que un sistema posterior puede clasificar.
- Auditoría de datasets de imágenes: uso del modelo para etiquetar o revisar pares imagen-pregunta en conjuntos de datos de seguridad antes de su publicación.
- Investigación en alineación y seguridad: el modelo sirve como referencia para estudiar el efecto de OPSD con KL forward sobre el comportamiento de seguridad de un VLM de 4B.
- Prototipado de asistentes con entrada visual: gracias a su tamaño de 4B, puede desplegarse en una GPU de consumo para experimentar con razonamiento multimodal en modo thinking.
- Generación de explicaciones sobre clasificaciones de seguridad: el modo thinking permite obtener justificaciones paso a paso que acompañen a una decisión de moderación.
- Evaluación comparativa de técnicas de destilación: el modelo puede usarse como punto de comparación frente al base Qwen3-VL-4B-Thinking en tareas de seguridad visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.437.815.808 parámetros, en precisión completa (BF16/FP16) se requieren aproximadamente 8,9 GB solo para pesos, más overhead de activaciones y cache KV; en cuantización de 8 bits, alrededor de 4,5 GB; en 4 bits, alrededor de 2,3 GB (estimaciones teóricas, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090 o RTX 3090 para inferencia en una sola GPU con BF16.
- Cabe en GPU de consumo: sí, en tarjetas con 12-16 GB o más en BF16, y en tarjetas de 8 GB con cuantización de 4-8 bits.
- Opciones de despliegue: transformers (librería declarada), vLLM, TGI y llama.cpp/Ollama si se generan cuantizaciones GGUF (no se publican en el repositorio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-VL-4B-Thinking-OPSD-Safety-FKL | 4,44B | no disponible | no disponible | Hugging Face (Tuwhy) |
| Qwen/Qwen3-VL-4B-Thinking (base) | ~4B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (Qwen) |
| Otros VLM de 4B orientados a seguridad | no disponible | no disponible | no disponible | no disponible |

El único comparable directo identificable es el modelo base Qwen3-VL-4B-Thinking, del que este ajuste hereda arquitectura y capacidades. La comparativa con alternativas de la misma categoría (VLMs de ~4B con ajuste de seguridad) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe verificarse antes de desplegar en producción.
- Idiomas soportados no disponibles: se desconoce si el ajuste de seguridad degrada el rendimiento multilingüe del modelo base.
- Riesgo de alucinación: como todo VLM, puede generar respuestas plausibles pero incorrectas sobre el contenido de una imagen; el ajuste en seguridad no elimina este riesgo.
- Sesgos: el ajuste se realizó sobre un dataset concreto (MIS_Train) y puede heredar los sesgos de composición de ese dataset y del modelo base.
- Longitud de contexto no disponible: no se puede planificar el uso en conversaciones largas sin consultar la ficha del modelo base.
- Sin benchmarks publicados: no hay evidencia cuantitativa del efecto del ajuste OPSD sobre el rendimiento en seguridad ni sobre posibles regresiones en capacidades generales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: modelo recién publicado y sin validación comunitaria.
- Requiere usar la plantilla de chat incluida en el repositorio para la inferencia, según indica la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tuwhy/Qwen3-VL-4B-Thinking-OPSD-Safety-FKL
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Thinking
- Dataset de entrenamiento: https://huggingface.co/datasets/Tuwhy/MIS_Train
