# Valen-Team/Valen-Decision-1.5-2B

## Resumen

Valen-Decision-1.5-2B es un modelo de decisión multimodal desarrollado por Valen-Team, afinado a partir de Qwen/Qwen3.5-2B. No es un modelo generativo de texto al uso: su propósito es responder preguntas estructuradas sobre entradas de texto, imagen o vídeo, devolviendo probabilidades para predicados, elecciones y puntuaciones, así como cajas delimitadoras (bbox) cuando la pregunta lo requiere. Todo ello en un único forward pass.

El modelo resuelve tareas de clasificación y verificación que normalmente obligan a encadenar un VLM generativo con un parser posterior: enrutado de tickets de soporte, validación de imágenes de producto, etiquetado de acciones en vídeo o control de calidad automatizado. Al emitir salidas tipadas y estructuradas directamente, elimina la fragilidad del parseo de texto libre y reduce la latencia.

Con 2.220.085.357 parámetros, licencia Apache 2.0 y pesos en safetensors (backbone en BF16, cabezas de decisión y grounding en FP32), se publica junto a variantes de 0.8B, 4B, 9B y 27B, y en formatos ONNX y GGUF para el runtime Valen llama.cpp 0.2.0. La familia se presenta en el paper arXiv:2612.19976.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.5-2B, con atención bidireccional por bloques y cabeza de grounding bbox |
| Parametros totales | 2.220.085.357 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (backbone) y FP32 (cabezas) en pesos nativos; GGUF para runtime Valen llama.cpp 0.2.0; ONNX |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (nativo), ONNX, GGUF |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.5-2B |
| Tamano del repositorio | 4.5 GB |

## Arquitectura y entrenamiento

Valen-Decision-1.5 se construye sobre el backbone Qwen3.5-2B y sustituye la cabeza generativa por cabezas de decisión especializadas. La innovación principal declarada en la model card es la atención bidireccional por bloques (block-bidirectional attention), que permite que las preguntas del protocolo atiendan al contexto de entrada y entre sí dentro de un mismo bloque, en lugar de generar tokens autoregresivamente. Sobre esa representación se añade una cabeza de grounding que produce una caja delimitadora por cada pregunta de tipo bbox.

En un solo forward pass el modelo devuelve probabilidades para preguntas de tipo predicate, choice y score, además de las cajas para las preguntas bbox. Soporta dos formatos de protocolo de decisión: SystemOne (formato Jev) y Decisions (formato OpenAI), ambos sobre el mismo modelo. Los pesos nativos almacenan el backbone en BF16 y las cabezas de decisión y grounding en FP32, lo que explica parte del tamaño del repositorio.

Los datos de entrenamiento de Valen-Decision-1.5 no son públicos según la model card, y no se detalla el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO. El código de entrenamiento sí está publicado en el repositorio GitHub de Valen-Team para permitir el ajuste fino con datos propios.

## Capacidades

- Clasificación de mensajes y texto mediante preguntas de tipo predicate, choice y score con salida probabilística.
- Verificación de imágenes frente a requisitos definidos por el usuario (por ejemplo, cribado de imágenes de producto).
- Identificación de acciones en vídeo mediante preguntas estructuradas sobre la secuencia.
- Grounding visual: devuelve una caja delimitadora (bbox) por cada pregunta de tipo bbox en el mismo forward pass.
- Salida estructurada y tipada (image-text-to-typed-output), sin necesidad de parsear texto generado.
- Soporte de dos protocolos de decisión: SystemOne (Jev) y Decisions (OpenAI).
- Procesamiento conjunto de texto, imagen y vídeo como entrada.
- No es un modelo conversacional generativo: no produce texto libre, sino respuestas tipadas a preguntas del protocolo.

## Casos de uso

- Enrutado de tickets de soporte: el modelo recibe el mensaje del cliente y un conjunto de preguntas predicate/choice (categoría, urgencia, intención) y devuelve probabilidades que alimentan directamente un enrutador. La salida estructurada evita el parseo de texto libre y permite aplicar umbrales de confianza.
- Cribado de imágenes de producto: se envían la imagen y las preguntas de verificación (presencia del producto, fondo correcto, calidad mínima) y el modelo devuelve probabilidades y, si procede, la caja del objeto detectado en una sola pasada.
- Etiquetado de acciones en vídeo: preguntas de tipo predicate sobre la secuencia devuelven la probabilidad de cada acción, útil para indexación automática de archivos audiovisuales.
- Control de calidad en pipelines de contenido: verificación automática de que una imagen cumple requisitos de marca o formato antes de publicarse, con la bbox como evidencia para revisión humana.
- Moderación y triaje multimodal: clasificación de publicaciones con imagen y texto en categorías de riesgo mediante preguntas choice, con umbral configurable según la política del servicio.
- Evaluación de candidatos en procesos de selección o revisión documental: preguntas score sobre documentos e imágenes para asignar puntuaciones normalizadas sin generar texto.
- Integración en sistemas de agentes: el modelo actúa como componente de decisión dentro de un pipeline mayor, donde otro componente genera las preguntas y consume las probabilidades y cajas devueltas.

## Benchmarks y rendimiento

La model card hace referencia a un "Decision Index" como métrica propia de la familia, indicando que los tamaños mayores obtienen puntuaciones superiores, pero no se incluyen cifras concretas en la información disponible. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 4.5 GB con backbone en BF16 y cabezas en FP32; en BF16 se estima un consumo en torno a 5-6 GB de VRAM incluyendo overhead de activaciones, y menos en cuantizaciones GGUF (no se publican cifras exactas).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16; para producción con mayor concurrencia, A100 o H100.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más (RTX 3060 Ti, RTX 4070, RTX 4090) usando la variante GGUF o BF16 según el margen de memoria.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y `attn_implementation="sdpa"`; ONNX para inferencia optimizada; GGUF con el runtime Valen llama.cpp 0.2.0. No se menciona soporte de vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponibles. La model card destaca que la salida se obtiene en un único forward pass, lo que reduce la latencia frente a esquemas generativos con parseo posterior, pero no publica medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Valen-Decision-1.5-2B | 2,22B | no disponible | Decisión multimodal estructurada (texto/imagen/vídeo) | Apache 2.0 | HF, ONNX, GGUF |
| Valen-Decision-1.5-0.8B | no disponible | no disponible | Igual, menor tamaño | Apache 2.0 | HF |
| Valen-Decision-1.5-4B | no disponible | no disponible | Igual, mayor tamaño | Apache 2.0 | HF |
| Qwen3.5-2B (modelo base) | ~2B | no disponible | Generación de texto multimodal | no disponible | HF |

La comparación más directa es dentro de la propia familia Valen: 0.8B, 2B, 4B, 9B y 27B comparten arquitectura y protocolo, y el 2B se sitúa en el punto medio de coste y capacidad. Frente al Qwen3.5-2B base, Valen-Decision-1.5-2B sacrifica la generación libre a cambio de salidas tipadas y grounding bbox en un solo forward pass. No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a modelos de decisión alternativos.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para conversación abierta ni generación de texto libre. Las entradas deben seguir el protocolo de preguntas de Valen.
- Los datos de entrenamiento no son públicos, por lo que no es posible auditar la composición del dataset ni los sesgos potenciales derivados de él.
- No se publican resultados de benchmarks ni cifras de contexto máximo, lo que dificulta estimar el rendimiento en producción y el límite de longitud de las entradas.
- No se especifican los idiomas soportados; conviene validar el comportamiento en castellano antes de desplegar en producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo requiere `trust_remote_code=True` y carga código personalizado del repositorio, lo que implica revisar dicho código antes de ejecutarlo en entornos sensibles.
- Al devolver probabilidades, las decisiones automáticas dependen de umbrales que el usuario debe calibrar; no se documentan políticas de incertidumbre por defecto más allá de las notas del Cookbook.
- El soporte de cuantización GGUF está ligado al runtime Valen llama.cpp 0.2.0, no a llama.cpp estándar, lo que limita la portabilidad del despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B
- Variante 0.8B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B
- Variante 4B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B
- Variante 9B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-9B
- Variante 27B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-27B
- Variante ONNX: https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B-ONNX
- Variante GGUF: https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B-GGUF
- Paper: https://arxiv.org/abs/2612.19976
- Página del paper en Hugging Face: https://huggingface.co/papers/2612.19976
- Repositorio GitHub (código de entrenamiento): https://github.com/Valen-Team/Valen
- Demo web y API gratuita: https://valen-team.github.io/
- Space (playground): https://huggingface.co/spaces/Valen-Team/Valen-API
- Cookbook: https://valen-team.github.io/cookbook/
- Documentación de Transformers de Valen: https://valen-team.github.io/docs/valen/quickstart/
- Documentación de SystemOne (Jev): https://docs.typesafe.ai/api/system-one
- Documentación de Decisions (OpenAI): https://developers.openai.com/api/docs/guides/decisions
