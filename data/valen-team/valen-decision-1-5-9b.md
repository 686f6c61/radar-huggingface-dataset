# Valen-Team/Valen-Decision-1.5-9B

## Resumen

Valen-Decision-1.5-9B es un modelo de decisión multimodal desarrollado por Valen-Team, afinado a partir de Qwen/Qwen3.5-9B. A diferencia de un LLM generativo convencional, su propósito es responder preguntas estructuradas sobre entradas de texto e imagen: clasificar mensajes de cliente, comprobar si una imagen cumple requisitos o identificar acciones en vídeo, devolviendo en una sola pasada probabilidades para preguntas de tipo predicado, elección y puntuación, además de cajas delimitadoras (bbox) para preguntas de localización.

El modelo incorpora dos innovaciones técnicas destacadas: atención bidireccional por bloques (block-bidirectional attention) y una cabeza de grounding de bbox. Con 8.404.269.597 parámetros (~8,4B) y pesos en safetensors, se distribuye bajo licencia Apache 2.0 y forma parte de una familia de cinco tamaños (0,8B, 2B, 4B, 9B y 27B) publicados también en ONNX y GGUF.

Su relevancia actual radica en que ofrece una alternativa especializada y ligera frente a pipelines de clasificación con LLMs generativos: en lugar de generar texto y parsearlo, produce salidas tipadas y estructuradas directamente, lo que simplifica la integración en sistemas de enrutamiento de tickets, moderación de imágenes o etiquetado de vídeo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5) con atención bidireccional por bloques y cabeza de grounding de bbox; código personalizado (`valen_qwen`) |
| Parámetros totales | 8.404.269.597 (~8,4B) |
| Parámetros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (se mencionan formatos BF16 para el backbone y FP32 para las cabezas en los pesos nativos; existe versión GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (nativo), ONNX y GGUF (variantes publicadas por separado) |

## Arquitectura y entrenamiento

Valen-Decision-1.5-9B se construye sobre el backbone Qwen/Qwen3.5-9B y añade dos componentes propios: atención bidireccional por bloques y una cabeza de grounding de bbox. El modelo está orientado a la extracción de características y a la toma de decisiones estructurada (pipeline `image-text-to-text`), no a la generación libre de texto. En los pesos nativos, el backbone se almacena en BF16 y las cabezas de decisión y grounding en FP32.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; los datos de entrenamiento de Valen-Decision-1.5 no son públicos. Sí se libera el código de entrenamiento en el repositorio de GitHub del proyecto, lo que permite afinar el modelo con datos propios. El modelo está asociado al paper arXiv:2612.19976.

## Capacidades

- Clasificación de mensajes de cliente mediante preguntas de tipo predicado, elección y puntuación.
- Verificación de requisitos en imágenes (screening de producto).
- Identificación de acciones en vídeo.
- Localización visual mediante cajas delimitadoras (bbox grounding) en una sola pasada hacia adelante.
- Salidas estructuradas y tipadas (probabilidades, elecciones, puntuaciones y cajas) en lugar de texto generativo.
- Soporte de dos formatos de API de decisión: SystemOne (Jev) y Decisions (OpenAI), ambos compatibles con el mismo modelo.
- Inferencia multimodal de texto e imagen (pipeline `image-text-to-text`).
- Capacidad de ajuste fino con datos propios gracias a la liberación del código de entrenamiento.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo evalúa el mensaje del cliente con preguntas de tipo predicado y elección y devuelve probabilidades por categoría, lo que permite asignar el ticket al equipo adecuado sin parsear texto generado. El Cookbook oficial incluye un tutorial específico de ticket routing.
- Screening de imágenes de producto: se formulan preguntas sobre si la imagen cumple requisitos (fondo, presencia del producto, calidad) y el modelo devuelve probabilidades y, si procede, la caja delimitadora del objeto relevante. El Cookbook incluye un tutorial de product-image screening.
- Etiquetado de vídeo: identificación de acciones en vídeo mediante preguntas estructuradas, con tutorial oficial de video tagging en el Cookbook.
- Moderación de contenido visual: comprobación automática de imágenes subidas por usuarios contra políticas definidas como preguntas de predicado, con umbral de probabilidad configurable.
- Clasificación de documentos con imagen: extracción de decisiones sobre capturas, formularios o facturas combinando texto e imagen en una única llamada.
- Integración en pipelines de decisión existentes: el soporte de los formatos SystemOne y Decisions permite sustituir o complementar servicios de decisión ya desplegados sin reescribir el protocolo de llamada.
- Prototipado sin GPU: la API gratuita y el playground sirven los tamaños 0,8B, 2B y 4B, lo que permite validar flujos de decisión antes de desplegar el 9B en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona un "Decision Index" en el que los tamaños mayores obtienen puntuaciones superiores, pero no se proporcionan cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 8,4B parámetros en BF16, el peso ronda los 16,9 GB (el repositorio ocupa 16,9 GB), por lo que se necesita al menos ~17 GB de VRAM más overhead de activaciones; en cuantizaciones GGUF de 8 o 4 bits el requisito sería sustancialmente menor, aunque no se publican cifras.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, cabría esperar GPUs de 24 GB o más (por ejemplo, RTX 4090, A10, L4) para BF16, y GPUs de datacenter (A100, H100) para mayor throughput; esto es una estimación basada en el tamaño, no un dato del autor.
- ¿Cabe en consumer GPU?: no confirmado. En BF16 no cabría en GPUs de 16 GB; en GGUF cuantizado probablemente sí en GPUs de 24 GB, pero no hay datos publicados.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (ejemplo oficial con `attn_implementation="sdpa"`), variante ONNX y variante GGUF para el runtime Valen llama.cpp 0.2.0. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento de modelos comparables de la misma categoría (modelos de decisión multimodal estructurada).

## Limitaciones y advertencias

- Los datos de entrenamiento no son públicos, por lo que no se pueden evaluar sesgos de composición del dataset.
- El modelo está diseñado para responder preguntas estructuradas, no para generación libre de texto; usarlo como LLM conversacional general no es su propósito.
- Riesgo de alucinación en probabilidades: al devolver puntuaciones calibradas para preguntas definidas por el usuario, la calidad depende de la formulación de las instrucciones; no hay datos publicados sobre calibración.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento con entradas largas.
- Idiomas soportados no disponibles: no se confirma el rendimiento multilingüe.
- Requiere `trust_remote_code=True` y código personalizado (`valen_qwen`), lo que implica revisar el código antes de ejecutarlo en producción.
- La API gratuita solo sirve 0,8B, 2B y 4B; el 9B requiere descarga e inferencia local.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las notas de licencia de medios y procedencia que menciona el Cookbook.
- El modelo base es Qwen/Qwen3.5-9B; hereda las limitaciones y sesgos de dicho backbone, no detalladas en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Valen-Team/Valen-Decision-1.5-9B
- Variante ONNX: https://huggingface.co/Valen-Team/Valen-Decision-1.5-9B-ONNX
- Variante GGUF: https://huggingface.co/Valen-Team/Valen-Decision-1.5-9B-GGUF
- Tamaño 0.8B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B
- Tamaño 2B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B
- Tamaño 4B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B
- Tamaño 27B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-27B
- Repositorio de código y entrenamiento: https://github.com/Valen-Team/Valen
- Demo web y API gratuita: https://valen-team.github.io/
- Playground Space: https://huggingface.co/spaces/Valen-Team/Valen-API
- Cookbook: https://valen-team.github.io/cookbook/
- Documentación de inferencia local: https://valen-team.github.io/cookbook/local-inference/
- Documentación de la API: https://valen-team.github.io/docs/valen/api/
- Quickstart de Transformers: https://valen-team.github.io/docs/valen/quickstart/
- Paper: arXiv:2612.19976
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
