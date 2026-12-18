# Valen-Team/Valen-Decision-1.5-27B

## Resumen

Valen-Decision-1.5-27B es un modelo de decisión multimodal desarrollado por Valen-Team, afinado a partir de Qwen/Qwen3.8-27B. No es un generador de texto al uso: su propósito es responder preguntas tipadas sobre entradas de texto, imagen y vídeo, devolviendo probabilidades para preguntas de tipo predicado, elección y puntuación, y cajas delimitadoras (bbox) para preguntas de localización, todo en un único forward pass.

La versión 1.5 incorpora atención bidireccional por bloques y una cabeza de grounding bbox, lo que permite combinar clasificación estructurada y localización espacial en la misma inferencia. El modelo se publica en cinco tamaños (0.8B, 2B, 4B, 9B y 27B) y en tres formatos (pesos nativos para Transformers, ONNX y GGUF para el runtime Valen llama.cpp 0.2.0), con licencia Apache 2.0.

Su relevancia actual radica en que cubre un nicho poco servido: la toma de decisiones estructurada y verificable sobre contenido multimodal (enrutado de tickets, cribado de imágenes de producto, etiquetado de vídeo) con salidas tipadas y probabilísticas en lugar de texto libre, lo que facilita su integración en pipelines de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención bidireccional por bloques y cabeza de grounding bbox (backbone Qwen3.8) |
| Parametros totales | 26.099.270.173 (26,1B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 para el backbone y FP32 para las cabezas de decisión y grounding en pesos nativos; GGUF disponible para llama.cpp; ONNX disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers), ONNX, GGUF |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen/Qwen3.8-27B y añade dos componentes propios: atención bidireccional por bloques y una cabeza de grounding bbox. La atención bidireccional por bloques permite que las preguntas de decisión atiendan a información posterior dentro del bloque, algo necesario para tareas de clasificación y verificación donde la respuesta depende de la totalidad de la entrada y no de una generación autoregresiva. La cabeza de grounding devuelve una caja delimitadora por cada pregunta de tipo bbox, de modo que una sola pasada hacia delante produce simultáneamente probabilidades (predicado, elección, puntuación) y coordenadas espaciales.

Los pesos nativos almacenan el backbone en BF16 y las cabezas de decisión y grounding en FP32. El modelo se distribuye con código personalizado (`trust_remote_code=True`) y expone dos formatos de API de decisión: SystemOne (usado por Jev) y Decisions (usado por OpenAI), ambos compatibles con el mismo modelo. Los datos de entrenamiento de Valen-Decision-1.5 no son públicos, y no se detalla en la información disponible el volumen de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El código de entrenamiento sí está publicado en el repositorio de GitHub de Valen-Team para permitir el ajuste fino con datos propios.

## Capacidades

- Clasificación de mensajes de cliente mediante preguntas de tipo predicado con salida probabilística.
- Verificación de requisitos sobre imágenes (por ejemplo, cribado de imágenes de producto) con preguntas tipadas.
- Identificación de acciones en vídeos, con soporte de entrada de vídeo.
- Localización espacial mediante cabeza de grounding bbox: devuelve una caja delimitadora por pregunta bbox.
- Preguntas de elección (choice) y de puntuación (score) además de predicado.
- Salida estructurada y tipada en un único forward pass, sin generación autoregresiva de texto libre.
- Soporte de dos protocolos de decisión: SystemOne (Jev) y Decisions (OpenAI).
- Entrada multimodal texto-imagen y texto-vídeo (pipeline `image-text-to-text`).
- Ajuste fino disponible mediante el código de entrenamiento publicado.
- No se documentan en la información disponible capacidades de tool calling, agentes multi-paso ni modo de razonamiento extendido.

## Casos de uso

- Enrutado de tickets de soporte: el modelo recibe el texto del ticket y un conjunto de preguntas de tipo predicado o elección ("¿es una incidencia de facturación?", "¿qué categoría aplica?") y devuelve probabilidades que alimentan la cola de destino. Es adecuado porque la salida es estructurada y calibrada, sin necesidad de parsear texto generado.
- Cribado de imágenes de producto: se envían la imagen y preguntas de verificación ("¿el producto aparece centrado?", "¿se cumple el requisito de fondo blanco?") y el modelo devuelve probabilidades por requisito, además de cajas bbox para localizar el producto.
- Etiquetado de vídeo: identificación de acciones y eventos en vídeo mediante preguntas tipadas, con localización espacial cuando se requiere bbox, en una sola pasada por fotograma o clip.
- Moderación de contenido multimodal: combinación de preguntas de predicado sobre texto e imagen para decidir si una publicación cumple las políticas, con umbral de probabilidad configurable.
- Automatización de control de calidad visual: verificación de atributos (color, presencia de elementos, encuadre) en líneas de inspección, usando la cabeza bbox para comprobar que el objeto detectado está dentro de la región esperada.
- Sistemas de decisión con umbral de incertidumbre: al devolver probabilidades en lugar de texto, el modelo permite políticas de abstención (por ejemplo, derivar a revisión humana cuando la probabilidad queda por debajo de un umbral), algo que la documentación del Cookbook menciona explícitamente como "uncertainty policies".
- Integración en pipelines existentes con protocolo Decisions o SystemOne: si la aplicación ya usa el formato de OpenAI Decisions o el de Jev SystemOne, el modelo se conecta sin adaptadores adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un "Decision Index" como métrica de evaluación en la que los tamaños mayores obtienen puntuaciones superiores, pero no se incluyen valores numéricos ni comparaciones en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 52 GB solo para pesos (26,1B parámetros a 2 bytes), más overhead de activaciones y KV cache; el tamaño del repositorio es de 52,2 GB.
- En cuantización GGUF (runtime Valen llama.cpp 0.2.0): no se especifican niveles de cuantización ni VRAM resultante en la información disponible; a 4 bits los pesos rondarían los 13-14 GB, pero es una estimación no confirmada por el autor.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, el modelo en BF16 requiere GPUs de 80 GB (A100, H100) o reparto multi-GPU.
- Cabe en GPU de consumo: no en BF16; en GGUF cuantizado podría caber en GPUs de 24 GB (RTX 4090) según el nivel de cuantización, aunque no está confirmado por el autor.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y `attn_implementation="sdpa"`; ONNX; GGUF mediante el runtime Valen llama.cpp 0.2.0. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponible.
- Nota de precisión: la model card recomienda `torch.set_float32_matmul_precision("highest")` y `torch.backends.cudnn.allow_tf32 = False` para la inferencia local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Valen-Decision-1.5-27B | 26,1B | no disponible | Decisión multimodal tipada + bbox grounding | Apache 2.0 | Pesos nativos, ONNX, GGUF; API gratuita |
| Valen-Decision-1.5-9B | no disponible | no disponible | Igual, menor tamaño | Apache 2.0 | Pesos nativos, ONNX, GGUF |
| Valen-Decision-1.5-4B | no disponible | no disponible | Igual, menor tamaño | Apache 2.0 | Pesos nativos, ONNX, GGUF; en playground |
| Valen-Decision-1.5-2B | no disponible | no disponible | Igual, menor tamaño | Apache 2.0 | Pesos nativos, ONNX, GGUF; en playground |
| Valen-Decision-1.5-0.8B | no disponible | no disponible | Igual, menor tamaño | Apache 2.0 | Pesos nativos, ONNX, GGUF; en playground |

No se dispone en la información proporcionada de comparativas con modelos de otras familias (por ejemplo, clasificadores multimodales o VLMs genéricos); la única comparación documentada es interna a la familia Valen-Decision-1.5, donde los tamaños mayores obtienen puntuaciones superiores en el Decision Index a cambio de más memoria y cómputo.

## Limitaciones y advertencias

- Los datos de entrenamiento no son públicos, lo que dificulta auditar sesgos y composición del dataset.
- No se documentan los idiomas soportados; no se puede asumir cobertura multilingüe.
- No se especifica la longitud de contexto, dato crítico para planificar entradas largas de texto o vídeo.
- Al ser un modelo de decisión y no un generador, no sirve para tareas de generación de texto libre, resumen o diálogo abierto.
- Riesgo de alucinación en el sentido de falsos positivos o negativos en las probabilidades devueltas; la model card menciona explícitamente la necesidad de políticas de incertidumbre, por lo que se recomienda umbral y abstención en producción.
- Requiere `trust_remote_code=True` y código personalizado, lo que implica revisar el código antes de desplegar en entornos sensibles.
- El tamaño de 27B en BF16 exige hardware de gama alta (aproximadamente 52 GB de pesos); para GPUs de consumo hay que recurrir a GGUF cuantizado o a los tamaños menores de la familia.
- La licencia Apache 2.0 permite uso comercial, pero las notas de licencia de medios y procedencia que menciona el Cookbook deben revisarse para entradas de imagen y vídeo.
- La información disponible no confirma soporte de tool calling ni de agentes multi-paso; no debe asumirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Valen-Team/Valen-Decision-1.5-27B
- Versión ONNX: https://huggingface.co/Valen-Team/Valen-Decision-1.5-27B-ONNX
- Versión GGUF: https://huggingface.co/Valen-Team/Valen-Decision-1.5-27B-GGUF
- Versión 0.8B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B
- Versión 2B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B
- Versión 4B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B
- Versión 9B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-9B
- Paper (arXiv): https://arxiv.org/abs/2612.19976
- Paper en Hugging Face: https://huggingface.co/papers/2612.19976
- Repositorio de código y entrenamiento: https://github.com/Valen-Team/Valen
- Demos del repositorio: https://github.com/Valen-Team/Valen#demos
- API gratuita y demo web: https://valen-team.github.io/
- Playground Space: https://huggingface.co/spaces/Valen-Team/Valen-API
- Cookbook oficial: https://valen-team.github.io/cookbook/
- Cookbook: conceptos básicos de API: https://valen-team.github.io/cookbook/api-quickstart/
- Cookbook: inferencia local: https://valen-team.github.io/cookbook/local-inference/
- Cookbook: enrutado de tickets: https://valen-team.github.io/cookbook/ticket-routing/
- Cookbook: cribado de imágenes de producto: https://valen-team.github.io/cookbook/product-screening/
- Cookbook: etiquetado de vídeo: https://valen-team.github.io/cookbook/video-tagging/
- Documentación de Transformers de Valen: https://valen-team.github.io/docs/valen/quickstart/
- Documentación de la API SystemOne (Jev): https://docs.typesafe.ai/api/system-one
- Documentación de la API Decisions (OpenAI): https://developers.openai.com/api/docs/guides/decisions
