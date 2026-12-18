# Valen-Team/Valen-Decision-1.5-4B

## Resumen

Valen-Decision-1.5-4B es un modelo de decisión multimodal desarrollado por Valen-Team, ajustado a partir de Qwen/Qwen3.5-4B. No es un modelo generativo de texto al uso: su función es responder preguntas estructuradas sobre entradas de texto, imagen y vídeo, devolviendo probabilidades para predicados, elecciones y puntuaciones, así como cajas delimitadoras (bounding boxes) para preguntas de tipo grounding, todo en un único forward pass.

El modelo incorpora dos innovaciones técnicas destacables: atención bidireccional por bloques (block-bidirectional attention) y una cabeza de grounding de bounding boxes. Esto lo posiciona como una alternativa especializada frente a pipelines que combinan un VLM genérico con post-procesado para tareas de clasificación y verificación.

Con 4.547.291.949 parámetros y licencia Apache 2.0, se publica en formato nativo (safetensors), ONNX y GGUF, y forma parte de una familia de cinco tamaños (0.8B, 2B, 4B, 9B y 27B). Su relevancia actual radica en que cubre un nicho concreto —decisión estructurada sobre texto, imagen y vídeo— con un protocolo de API propio y compatible con formatos tipo Decisions/SystemOne.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con block-bidirectional attention y cabeza de grounding (base: Qwen/Qwen3.5-4B) |
| Parámetros totales | 4.547.291.949 |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (se publican variantes nativa, ONNX y GGUF; cuantizaciones concretas no detalladas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (nativo, backbone en BF16 y cabezas en FP32), ONNX, GGUF |

## Arquitectura y entrenamiento

El modelo se construye sobre el backbone Qwen/Qwen3.5-4B y añade dos componentes propios: atención bidireccional por bloques y una cabeza de grounding de bounding boxes. La atención bidireccional por bloques permite que el modelo procese la pregunta y la entrada de forma conjunta en lugar de generar token a token, lo que encaja con su objetivo de clasificación y decisión estructurada. La cabeza de grounding devuelve una caja delimitadora para cada pregunta de tipo bbox.

El modelo base fue ajustado (finetune) por Valen-Team. Los datos de entrenamiento de Valen-Decision-1.5 no son públicos, y no se detalla en la información disponible el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El repositorio incluye código de entrenamiento en GitHub, lo que permite reajustar el modelo con datos propios.

## Capacidades

- Clasificación de mensajes de cliente mediante preguntas de tipo predicado, elección y puntuación, devolviendo probabilidades.
- Verificación de imágenes contra requisitos definidos en lenguaje natural (predicados y elecciones).
- Identificación de acciones en vídeo.
- Grounding visual: devolución de bounding boxes para preguntas de tipo bbox en una sola pasada.
- Entrada multimodal de texto, imagen y vídeo (pipeline image-text-to-text).
- Salida estructurada tipada (image-text-to-typed-output) con probabilidades, elecciones, puntuaciones y cajas.
- Soporte de dos formatos de API de decisión: SystemOne (Jev) y Decisions (OpenAI), ambos sobre el mismo modelo.
- Estado compartido (shared-state) entre preguntas de una misma llamada.
- No se documenta soporte de tool calling, agentes multi-paso ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Enrutado de tickets de atención al cliente: el modelo clasifica el mensaje entrante con preguntas de tipo elección (por ejemplo, categoría del ticket) y devuelve la probabilidad de cada opción, permitiendo asignar el ticket a la cola adecuada con umbrales de confianza.
- Cribado de imágenes de producto en marketplaces: se formulan predicados como "el producto aparece sobre fondo blanco" o "la etiqueta es legible" y el modelo devuelve la probabilidad de cumplimiento, integrándose en un pipeline de moderación previo a la publicación.
- Etiquetado de acciones en vídeo: el modelo identifica acciones presentes en un clip mediante preguntas de elección y predicado, útil para indexación y búsqueda de vídeo.
- Verificación de requisitos documentales con grounding: las preguntas de tipo bbox devuelven la caja del elemento verificado (por ejemplo, un sello o una firma), lo que permite auditar visualmente la decisión.
- Sistemas de recomendación con criterios estructurados: el modelo puntúa ítems frente a criterios definidos (score questions) en una sola pasada, sustituyendo pipelines de reranking basados en LLM generativo.
- Moderación de contenido multimodal: combinando predicados sobre texto e imagen en una misma llamada con estado compartido, se evalúan múltiples criterios de política de contenido de forma coherente.
- Despliegue en entornos con recursos limitados: las variantes GGUF y ONNX permiten ejecutar el modelo en CPU o GPUs de gama media para tareas de decisión de baja latencia, sin necesidad de un VLM generativo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona un "Decision Index" como métrica propia en la que los tamaños mayores obtienen puntuaciones superiores, pero no se incluyen valores numéricos ni comparaciones en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 4.547.291.949 parámetros, en BF16 el peso ronda los 9,1 GB (tamaño del repo), por lo que se requiere aproximadamente 10-12 GB de VRAM en BF16 contando overhead; las variantes GGUF/ONNX permiten reducir este requisito según la cuantización elegida.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en GPUs de consumo de gama alta (RTX 4090, 24 GB) en BF16, y en GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 y modelos con 12 GB o más en BF16; con cuantización, en GPUs de 8 GB.
- Opciones de despliegue: Transformers (carga nativa con `trust_remote_code=True`), ONNX, y runtime Valen llama.cpp 0.2.0 para los pesos GGUF. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Valen-Decision-1.5-4B | 4,55B | No disponible | Decisión estructurada multimodal (texto/imagen/vídeo) | Apache 2.0 | HF, ONNX, GGUF, API gratuita |
| Valen-Decision-1.5-2B | No disponible | No disponible | Igual, menor tamaño | Apache 2.0 | HF |
| Valen-Decision-1.5-9B | No disponible | No disponible | Igual, mayor tamaño | Apache 2.0 | HF |
| Qwen/Qwen3.5-4B (base) | No disponible | No disponible | LLM generativo multimodal | No disponible | HF |

No se dispone de datos de benchmarks ni de modelos comparables de otras familias especializados en decisión estructurada multimodal en la información proporcionada.

## Limitaciones y advertencias

- Los datos de entrenamiento no son públicos, lo que dificulta evaluar sesgos y cobertura.
- No se documentan idiomas soportados; el comportamiento multilingüe no está garantizado.
- La longitud de contexto no está especificada, lo que limita la planificación de entradas largas.
- Al devolver probabilidades, existe riesgo de calibración deficiente; se recomienda validar umbrales de confianza en el dominio de aplicación.
- Requiere `trust_remote_code=True` y código personalizado, lo que implica revisar el código antes de ejecutarlo en producción.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-4B.
- El modelo está orientado a decisión estructurada, no a generación de texto libre; no debe emplearse como chatbot generativo.
- No se documentan salvaguardas de contenido ni políticas de uso responsable en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B
- Paper (arXiv): https://arxiv.org/abs/2612.19976
- HF Daily Paper: https://huggingface.co/papers/2612.19976
- Repositorio GitHub: https://github.com/Valen-Team/Valen
- Demo web y API gratuita: https://valen-team.github.io/
- Playground Space: https://huggingface.co/spaces/Valen-Team/Valen-API
- Cookbook: https://valen-team.github.io/cookbook/
- Documentación Transformers: https://valen-team.github.io/docs/valen/quickstart/
- Variante 0.8B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B
- Variante 2B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B
- Variante 9B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-9B
- Variante 27B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-27B
- Variante ONNX: https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B-ONNX
- Variante GGUF: https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B-GGUF
