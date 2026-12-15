# Valen-Team/Valen-Decision-1.5-2B

## Resumen

Valen-Decision-1.5-2B es un modelo especializado en toma de decisiones multimodal desarrollado por Valen-Team, afinado a partir de Qwen/Qwen3.5-2B. A diferencia de un LLM generativo convencional, su proposito es responder preguntas estructuradas sobre entradas de texto e imagen: clasificar mensajes de cliente, comprobar si una imagen cumple requisitos, identificar acciones en videos y devolver probabilidades, elecciones, puntuaciones y cajas delimitadoras (bounding boxes) en una sola pasada hacia delante.

El modelo tiene 2.220.085.357 parametros y se distribuye bajo licencia Apache 2.0 en formato safetensors (repo de 4,5 GB), con variantes adicionales en ONNX y GGUF para el runtime Valen llama.cpp 0.2.0. La version 1.5 incorpora atencion bidireccional por bloques y una cabeza de grounding de bounding boxes, lo que permite resolver preguntas de tipo predicado, eleccion, puntuacion y localizacion espacial de forma conjunta.

Su relevancia actual radica en que cubre un nicho poco servido: modelos pequenos (2B) orientados a decisiones estructuradas con salida tipada, desplegables en GPU de consumo y con una API gratuita y playground publicos, lo que facilita su evaluacion sin descarga de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-2B con atencion bidireccional por bloques y cabeza de grounding de bbox |
| Parametros totales | 2.220.085.357 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 para el backbone y FP32 para las cabezas de decision y grounding en los pesos nativos; variante GGUF para llama.cpp (niveles de cuantizacion no especificados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (nativo), ONNX y GGUF |

## Arquitectura y entrenamiento

Valen-Decision-1.5-2B parte del backbone Qwen/Qwen3.5-2B y lo adapta con dos modificaciones principales: atencion bidireccional por bloques, que permite que las preguntas y la entrada compartan informacion en ambas direcciones dentro de cada bloque, y una cabeza de grounding de bounding boxes que devuelve una caja por cada pregunta de tipo bbox. Los pesos nativos almacenan el backbone en BF16 y las cabezas de decision y grounding en FP32, lo que explica el tamano de 4,5 GB del repositorio para un modelo de 2,2B parametros.

El modelo se presenta como un modelo de decision con estado compartido (shared-state) y salida estructurada tipada: una unica pasada hacia delante devuelve probabilidades para preguntas de predicado, elecciones para preguntas de opcion, puntuaciones para preguntas de score y cajas para preguntas de bbox. Soporta dos formatos de API de decision: SystemOne (usado por Jev) y Decisions (usado por OpenAI). Los datos de entrenamiento de Valen-Decision-1.5 no son publicos, y no se especifican en la informacion disponible el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El codigo de entrenamiento si esta publicado en el repositorio de GitHub del proyecto, lo que permite reentrenar o afinar el modelo con datos propios.

## Capacidades

- Clasificacion de mensajes de cliente mediante preguntas de predicado, eleccion y puntuacion con salida probabilistica.
- Verificacion de imagenes contra requisitos: el modelo responde si una imagen cumple condiciones dadas y localiza regiones mediante bounding boxes.
- Identificacion de acciones en videos, con soporte de entrada de video en la API de inferencia.
- Salida estructurada tipada: probabilidades, elecciones, puntuaciones y cajas delimitadoras en una sola pasada.
- Preguntas de tipo bbox con grounding espacial gracias a la cabeza de bounding boxes.
- Soporte de dos formatos de protocolo de decision: SystemOne y Decisions.
- Modo conversacional (tag conversational en los metadatos del Hub).
- Extraccion de caracteristicas (feature-extraction) y pipeline image-text-to-text.
- Inferencia local en GPU NVIDIA mediante Transformers con trust_remote_code, y despliegue alternativo con ONNX y GGUF.
- API HTTP gratuita sin clave que sirve los modelos valen-0.8b, valen-2b y valen-4b.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo clasifica mensajes de cliente en categorias mediante preguntas de eleccion y predicado, devolviendo probabilidades que permiten aplicar politicas de incertidumbre antes de asignar el ticket a un equipo. Su tamano de 2B permite ejecutarlo en una GPU de consumo dentro del propio flujo de atencion.
- Cribado de imagenes de producto: en un marketplace, el modelo comprueba si las imagenes subidas cumplen requisitos (fondo, presencia de producto, orientacion) y devuelve bounding boxes de las regiones relevantes, integrable en un pipeline de validacion previa a la publicacion.
- Etiquetado de acciones en video: para catalogos de video o moderacion, el modelo identifica acciones presentes en clips y las puntua, sustituyendo clasificadores ad hoc por un unico modelo con salida estructurada.
- Moderacion de contenido multimodal: combinando texto e imagen, el modelo evalua si una publicacion cumple las normas de la plataforma y devuelve probabilidades calibradas por criterio, lo que facilita umbrales configurables por politica.
- Extraccion de campos en formularios con imagen: preguntas de tipo bbox localizan campos en documentos escaneados o capturas, y preguntas de predicado verifican su presencia, util en digitalizacion de documentacion.
- Clasificacion de intenciones en asistentes conversacionales: el modelo decide la intencion del usuario y la accion siguiente en un solo paso, con latencia baja al ser un 2B desplegable en local.
- Fine-tuning para dominios verticales: el codigo de entrenamiento publicado permite adaptar el modelo a taxonomias propias (seguros, banca, retail) reutilizando el protocolo de preguntas estructuradas.
- Evaluacion rapida sin infraestructura: la API gratuita y el playground permiten probar el comportamiento en tareas de decision antes de decidir un despliegue local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card menciona un "Decision Index" como metrica propia en la que los tamanos mayores (4B, 9B, 27B) obtienen puntuaciones superiores, pero no se proporcionan valores concretos para el modelo 2B ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio nativo ocupa 4,5 GB (backbone en BF16 y cabezas en FP32); se puede inferir en GPUs con 6-8 GB de VRAM en BF16, y previsiblemente menos con la variante GGUF cuantizada (niveles no especificados).
- GPU recomendadas: cualquier GPU NVIDIA con al menos 8 GB de VRAM para pesos nativos; A100, H100 o RTX 4090 sobran para este tamano y permiten mayor paralelismo por lotes.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4070 en adelante; en 8 GB puede requerir cuantizacion GGUF.
- Opciones de despliegue: Transformers con trust_remote_code (ejemplo oficial con attn_implementation="sdpa"), ONNX Runtime mediante la variante ONNX, y llama.cpp mediante el runtime Valen llama.cpp 0.2.0 con la variante GGUF. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles. El ejemplo oficial recomienda torch.set_float32_matmul_precision("highest") y desactivar TF32 en cuDNN, lo que sugiere que la precision numerica de las cabezas es sensible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Valen-Decision-1.5-2B | 2,22B | no disponible | Decision multimodal estructurada (texto, imagen, video) con bbox | Apache 2.0 | Pesos en HF (safetensors, ONNX, GGUF), API gratuita |
| Valen-Decision-1.5-0.8B | 0,8B (aprox.) | no disponible | Igual que el 2B, menor tamano | Apache 2.0 | Pesos en HF, API gratuita |
| Valen-Decision-1.5-4B | 4B (aprox.) | no disponible | Igual que el 2B, mayor tamano y puntuacion en Decision Index | Apache 2.0 | Pesos en HF, API gratuita |
| Qwen/Qwen3.5-2B | 2B (aprox.) | no disponible | LLM generativo base del que deriva Valen | no disponible | HF |

La comparativa con modelos de proposito general de 2B (como el propio Qwen3.5-2B base) no es directa: Valen no genera texto libre, sino respuestas estructuradas a preguntas de decision. No se dispone de datos de rendimiento comparativo con otros modelos de decision multimodal en la informacion proporcionada.

## Limitaciones y advertencias

- Los datos de entrenamiento no son publicos, por lo que no se puede auditar la composicion del dataset ni el riesgo de sesgos heredados.
- No se especifican los idiomas soportados; aunque el backbone Qwen suele ser multilingue, el afinado de decision puede degradar el rendimiento fuera del idioma de entrenamiento.
- No se indica la longitud de contexto; para entradas largas (videos o documentos extensos) no hay garantia documentada.
- El modelo devuelve probabilidades de decision, no texto generado; no debe usarse como chatbot generativo ni para tareas de redaccion.
- Riesgo de alucinacion en el sentido de falsos positivos en predicados y cajas imprecisas en grounding; la model card menciona politicas de incertidumbre en el Cookbook, pero no se detallan umbrales calibrados.
- La licencia Apache 2.0 permite uso comercial, pero las dependencias del backbone Qwen/Qwen3.5-2B deben verificarse por separado.
- Requiere trust_remote_code=True en Transformers, lo que implica ejecutar codigo personalizado del autor; conviene revisar el codigo antes de desplegarlo en produccion.
- El modelo se publica con fecha de creacion en noviembre de 2026 y actualizacion en diciembre de 2026 segun los metadatos del Hub; la variante GGUF depende del runtime Valen llama.cpp 0.2.0, cuya madurez no se detalla.
- No se han publicado benchmarks numericos, por lo que la evaluacion de calidad debe hacerse con datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B
- Variante 0.8B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B
- Variante 4B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B
- Variante 9B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-9B
- Variante 27B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-27B
- Variante ONNX: https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B-ONNX
- Variante GGUF: https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio y codigo de entrenamiento: https://github.com/Valen-Team/Valen
- Demo web y API gratuita: https://valen-team.github.io/
- Playground Space: https://huggingface.co/spaces/Valen-Team/Valen-API
- Cookbook: https://valen-team.github.io/cookbook/
- Documentacion de Transformers de Valen: https://valen-team.github.io/docs/valen/quickstart/
- Documentacion de la API: https://valen-team.github.io/docs/valen/api/
- Paper referenciado: arxiv:2612.19976
- Demo en video: https://raw.githubusercontent.com/Valen-Team/Valen/main/assets/demos/valen-decision-1.5-demo.mp4
