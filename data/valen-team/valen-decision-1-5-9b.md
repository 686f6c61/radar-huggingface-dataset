# Valen-Team/Valen-Decision-1.5-9B

## Resumen

Valen-Decision-1.5-9B es un modelo de decisión multimodal desarrollado por Valen-Team, afinado a partir del modelo base Qwen/Qwen3.5-9B. No es un modelo generativo de texto al uso: su propósito es clasificar y puntuar entradas multimodales (texto, imagen y vídeo) devolviendo salidas tipadas estructuradas, como probabilidades para preguntas de tipo predicado, elecciones (choice) y puntuaciones (score), además de cajas delimitadoras (bounding boxes) para preguntas de tipo bbox. Resuelve tareas de enrutamiento de tickets, verificación de requisitos en imágenes y etiquetado de acciones en vídeo mediante una única pasada hacia delante.

El modelo tiene 8.404.269.597 parámetros (aproximadamente 8,4 mil millones), se publica bajo licencia Apache 2.0 y forma parte de una familia de cinco tamaños (0.8B, 2B, 4B, 9B y 27B). La versión 1.5 incorpora atención bidireccional por bloques (block-bidirectional attention) y una cabeza de grounding para bounding boxes. Es relevante ahora porque propone un paradigma distinto al de los LLM conversacionales: en lugar de generar texto libre, produce decisiones calibradas y estructuradas en una sola pasada, lo que facilita su integración en pipelines de producción con salidas deterministas y verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención bidireccional por bloques y cabezas de decisión y grounding (base: Qwen/Qwen3.5-9B) |
| Parametros totales | 8.404.269.597 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (backbone) y FP32 (cabezas de decisión y grounding) en pesos nativos; versiones ONNX y GGUF publicadas por separado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (nativo), ONNX y GGUF (variantes separadas) |

## Arquitectura y entrenamiento

Valen-Decision-1.5-9B se construye sobre el backbone Qwen/Qwen3.5-9B, un transformer multimodal, al que se añaden dos innovaciones técnicas destacadas: atención bidireccional por bloques, que permite que las preguntas de decisión atiendan a la información relevante de forma no causal, y una cabeza de grounding que devuelve una caja delimitadora para cada pregunta de tipo bbox. Los pesos nativos almacenan el backbone en BF16 y las cabezas de decisión y grounding en FP32, lo que sugiere que estas últimas se entrenaron o mantienen con mayor precisión para preservar la calibración de las probabilidades.

El modelo se entrenó mediante ajuste fino del modelo base, pero los datos de entrenamiento de Valen-Decision-1.5 no son públicos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El código de entrenamiento sí está publicado en el repositorio de GitHub de Valen-Team, lo que permite reproducir el proceso de ajuste fino con datos propios. La model card referencia el artículo arXiv:2612.19976, que probablemente detalla la metodología, aunque su contenido no está incluido en la información disponible.

## Capacidades

- Clasificación de mensajes de cliente mediante preguntas de tipo predicado, choice y score con salidas de probabilidad calibrada.
- Verificación de requisitos en imágenes (por ejemplo, comprobar si un producto cumple ciertas condiciones visuales).
- Identificación de acciones en vídeo mediante preguntas estructuradas sobre el contenido.
- Localización visual con bounding boxes (preguntas de tipo bbox) gracias a la cabeza de grounding.
- Salidas tipadas y estructuradas en una sola pasada hacia delante, sin generación de texto libre.
- Soporte de dos formatos de API de decisión: SystemOne (Jev) y Decisions (OpenAI).
- Capacidad multimodal de entrada: texto, imagen y vídeo (pipeline image-text-to-text).
- No se documenta soporte de tool calling, agentes o modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Enrutamiento de tickets de atención al cliente: el modelo recibe el mensaje del cliente y una batería de preguntas de tipo predicado o choice (por ejemplo, "¿es una reclamación de facturación?", "¿es una solicitud de cancelación?") y devuelve probabilidades que permiten asignar el ticket a la cola o al agente adecuado. Al ser una única pasada, la latencia es baja y las salidas son deterministas y auditables.
- Cribado de imágenes de producto en comercio electrónico: con preguntas de tipo predicate y bbox, el modelo verifica si la imagen cumple requisitos (fondo blanco, producto centrado, ausencia de marcas de agua) y localiza el producto, integrándose en un pipeline de validación previo a la publicación.
- Etiquetado automático de vídeo: el modelo identifica acciones y eventos en vídeos mediante preguntas estructuradas, útil para moderación de contenido o generación de metadatos para motores de búsqueda.
- Moderación de contenido multimodal: clasificación de publicaciones con texto e imagen para detectar incumplimientos de políticas, con probabilidades que permiten fijar umbrales de revisión humana.
- Control de calidad en inspección visual: en entornos industriales, el modelo comprueba si una imagen de una pieza cumple criterios definidos y devuelve la localización del defecto mediante bbox.
- Sistemas de decisión con umbrales calibrados: al devolver probabilidades en lugar de texto, el modelo se integra en lógicas de negocio con umbrales de confianza y políticas de incertidumbre documentadas en el Cookbook oficial.
- Fine-tuning para dominios específicos: el código de entrenamiento publicado permite ajustar el modelo con datos propios para tareas de clasificación y grounding adaptadas a un vertical concreto.

## Benchmarks y rendimiento

La model card menciona un "Decision Index" como métrica de evaluación en la que los tamaños mayores obtienen puntuaciones superiores, pero no se han publicado resultados numéricos de benchmarks en la información disponible. No se dispone de cifras de MMLU, HumanEval, GSM8K ni de comparativas cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 17 GB para los pesos (8,4 mil millones de parámetros en BF16), más overhead de activaciones y del codificador visual; se recomienda al menos 24 GB de VRAM para trabajar con comodidad.
- GPU recomendadas: A100, H100 o L40S para producción; en consumer, RTX 4090 (24 GB) puede alojar el modelo en BF16 con margen ajustado.
- Versiones cuantizadas: la variante GGUF para el runtime Valen llama.cpp 0.2.0 permite reducir la huella de memoria y ejecutar en GPUs consumer de gama alta (RTX 3090, RTX 4090) o incluso en configuraciones con menos VRAM según la cuantización elegida.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y `attn_implementation="sdpa"`; ONNX para inferencia optimizada; GGUF con el runtime Valen llama.cpp 0.2.0; API HTTP gratuita y demo web para pruebas sin descarga.
- Latencia y throughput: no disponibles en la información proporcionada. Al tratarse de una única pasada hacia delante sin generación autoregresiva, la latencia debería ser sustancialmente menor que la de un LLM generativo de tamaño similar, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Valen-Decision-1.5-9B | 8,4B | No disponible | Decisión multimodal estructurada (predicados, choice, score, bbox) | Apache 2.0 | Pesos nativos, ONNX, GGUF, API gratuita |
| Qwen/Qwen3.5-9B | ~9B (base) | No disponible | Generación multimodal general | No disponible en la informacion | Hugging Face |
| Valen-Decision-1.5-4B | ~4B | No disponible | Decisión multimodal estructurada | Apache 2.0 | Pesos nativos, ONNX, GGUF, API gratuita |
| Valen-Decision-1.5-27B | ~27B | No disponible | Decisión multimodal estructurada | Apache 2.0 | Pesos nativos, ONNX, GGUF |

La comparativa más directa es con el propio modelo base Qwen/Qwen3.5-9B: Valen-Decision-1.5-9B sacrifica la generación de texto libre para especializarse en salidas de decisión estructuradas y localización visual. Frente a los otros tamaños de la familia Valen, el 9B ofrece un equilibrio entre puntuación en el Decision Index y requisitos de memoria, situándose entre el 4B (más ligero) y el 27B (mayor precisión pero con requisitos de hardware muy superiores). No se dispone de datos de benchmarks que permitan comparar numéricamente con modelos de decisión de otros fabricantes.

## Limitaciones y advertencias

- Los datos de entrenamiento no son públicos, lo que impide auditar la composición del dataset y los posibles sesgos heredados del mismo.
- Al derivar de Qwen/Qwen3.5-9B, el modelo puede heredar sesgos del backbone y de los datos de ajuste fino; no se documentan análisis de sesgo en la información disponible.
- Riesgo de alucinación: aunque el modelo no genera texto libre, las probabilidades de decisión pueden estar mal calibradas en dominios alejados de los datos de entrenamiento; se recomienda validar umbrales con datos propios.
- La longitud de contexto no está documentada, lo que dificulta planificar entradas largas o vídeos extensos.
- Los idiomas soportados no están documentados; la model card está en inglés y no se especifica cobertura multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero el modelo requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor y revisar su contenido antes de desplegarlo en producción.
- El modelo está especializado en decisiones estructuradas: no es adecuado para generación de texto, razonamiento abierto ni conversación multi-turno.
- Las versiones GGUF dependen del runtime Valen llama.cpp 0.2.0, no del ecosistema estándar de llama.cpp, lo que puede limitar la portabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Valen-Team/Valen-Decision-1.5-9B
- Versión ONNX: https://huggingface.co/Valen-Team/Valen-Decision-1.5-9B-ONNX
- Versión GGUF: https://huggingface.co/Valen-Team/Valen-Decision-1.5-9B-GGUF
- Versión 0.8B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B
- Versión 2B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B
- Versión 4B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B
- Versión 27B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-27B
- Artículo arXiv: https://arxiv.org/abs/2612.19976
- Página del artículo en Hugging Face Papers: https://huggingface.co/papers/2612.19976
- Repositorio de código y entrenamiento: https://github.com/Valen-Team/Valen
- API gratuita y demo web: https://valen-team.github.io/
- Space de playground: https://huggingface.co/spaces/Valen-Team/Valen-API
- Cookbook oficial: https://valen-team.github.io/cookbook/
- Documentación de Transformers: https://valen-team.github.io/docs/valen/quickstart/
- Documentación de la API SystemOne (Jev): https://docs.typesafe.ai/api/system-one
- Documentación de la API Decisions (OpenAI): https://developers.openai.com/api/docs/guides/decisions
