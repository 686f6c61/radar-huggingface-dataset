# thegovind/blink-4b

## Resumen

blink-4b es un modelo de decisión tipada construido a partir de los pesos de texto de Qwen/Qwen3.5-4B, afinado por el desarrollador thegovind. No es un modelo generativo al uso: recibe un estado (texto o JSON) junto con una o varias preguntas tipadas (`choice`, `noul`, `score`) y devuelve una probabilidad por cada opción ofrecida, sin generar texto libre. Cada lote de preguntas se resuelve en un único forward pass, aplicando un softmax en FP32 sobre los logits de los tokens correspondientes a las letras de las opciones.

El modelo está pensado para decisiones pequeñas, rápidas y de alto volumen: enrutamiento de peticiones, comprobaciones sí/no, clasificación ordinal y verificaciones intermedias dentro de pipelines de agentes. Su valor diferencial es la eficiencia: al no decodificar tokens, el coste por decisión es notablemente inferior al de un modelo generativo del mismo tamaño, y el formato de salida (distribución de probabilidad sobre opciones acotadas) es directamente consumible por sistemas downstream.

Con 4.205.751.296 parámetros en bf16 (8,4 GB de pesos), blink-4b hereda la arquitectura y el tokenizador de Qwen3.5-4B, e incorpora una demostración de computer use (152/230 tareas zero-shot en diez aplicaciones propias, no un benchmark público) usando el codificador visual del modelo base mediante `--vision-tower`. La licencia de los pesos es `blink-research`, restringida a investigación y evaluación no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5-4B (pesos de texto); cabecera de decisión tipada sobre logits de letras de opción |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el ejemplo MLX usa bf16) |
| Idiomas soportados | en |
| Licencia | Pesos: blink-research (solo investigación y evaluación no comercial); código: Apache-2.0; aviso del modelo base: Apache-2.0 (LICENSE-Qwen) |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

blink-4b reutiliza los pesos de texto de Qwen3.5-4B y los adapta a una tarea de lectura de opciones: el prompt renderiza el estado y la pregunta tipada como evidencia, criterio y opciones etiquetadas con letras; el modelo ejecuta un forward pass por lote y se leen los logits de siguiente token en la posición de respuesta, aplicando después un softmax FP32 sobre las letras ofrecidas. No hay decodificación autoregresiva ni generación de texto. El repositorio declara dependencias específicas (`torch==2.13.0`, `transformers==5.17.0`, `flash-linear-attention==0.5.2`), lo que sugiere el uso de atención lineal en la pila del modelo base.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. Sí se documenta un flujo de personalización mediante adaptadores LoRA, con utilidades de preparación y partición de datos (`examples/train/prepare.py`), y una revisión v1.4 cuyo código cambia respecto a v1.0 manteniendo pesos idénticos. La demostración de computer use añade el codificador visual del Qwen base mediante `--vision-tower`, seleccionando entre cajas numeradas sobre capturas marcadas y pausando ante clics considerados riesgosos.

## Capacidades

- Clasificación por elección (`choice`): devuelve una probabilidad por cada opción etiquetada, útil para enrutamiento entre intenciones o categorías.
- Comprobaciones booleanas (`noul`): respuesta sí/no con probabilidad asociada.
- Puntuación ordinal (`score`): valoración ordenada sobre una escala de criterios definida por el usuario.
- Múltiples preguntas por estado: una misma llamada puede plantear varias preguntas tipadas sobre el mismo texto o JSON.
- Procesamiento por lotes: cada lote se resuelve en un forward pass; las peticiones grandes pueden repartirse en varios lotes.
- Servidor HTTP compatible: `serve.py` expone `POST /v1/systemone`, `GET /v1/models` y `GET /healthz`, con batching entre peticiones mediante `--batch-window-ms`.
- Integración con SDK de TypeSafe: los SDK de Python y JavaScript en servidor se apuntan con `TYPESAFE_BASE_URL`.
- Computer use (demostración): selección de cajas numeradas en capturas, verificación de finalización de tarea y pausa ante clics riesgosos, con el codificador visual del modelo base.
- Ejecución en Apple silicon mediante MLX (`blink_mlx.py`), limitada a estado de texto o JSON y pesos bf16.
- No genera texto libre ni mantiene conversaciones multi-turno; su salida es una distribución de probabilidad sobre opciones.

## Casos de uso

- Enrutamiento de tickets de soporte: con `choice` sobre criterios como `refund`, `replacement` o `info`, el modelo asigna cada mensaje entrante a una cola con una probabilidad auditable, lo que permite umbrales y revisión humana en casos ambiguos.
- Triaje de urgencia: una pregunta `noul` ("¿requiere respuesta hoy?") combinada con un `score` de enfado permite priorizar la cola de atención al cliente en una sola llamada por mensaje.
- Verificación de pasos en agentes: dentro de un pipeline multi-paso, blink-4b actúa como comprobador barato ("¿la tarea está completada?", "¿el resultado es coherente con la instrucción?") sin coste de generación.
- Moderación y control de calidad: clasificación de contenido en categorías acotadas con probabilidades por clase, integrable en un servidor propio con batching entre peticiones para absorber picos de volumen.
- Extracción de señales estructuradas: a partir de un `state` en JSON (por ejemplo, un evento de pedido), responder varias preguntas tipadas a la vez para poblar campos de un sistema downstream.
- Automatización de interfaz (computer use): selección de entre cajas numeradas sobre capturas de pantalla, con verificación de finalización y pausa ante clics riesgosos; la model card reporta 152/230 tareas zero-shot en diez aplicaciones propias, con 30/30 en Settings y 29/30 en Shop.
- Filtrado previo a un LLM grande: usar blink-4b como primera etapa para descartar o etiquetar peticiones y reservar el modelo generativo solo para los casos que lo requieran.
- Personalización por dominio: ajuste con LoRA sobre decisiones propias (por ejemplo, criterios internos de clasificación) usando el flujo de preparación de datos incluido.

## Benchmarks y rendimiento

La model card solo publica resultados de la demostración de computer use, que el propio autor califica como aplicaciones originales y no un benchmark público. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Evaluación | Resultado |
|---|---|
| Computer use, overall (230 tareas, zero-shot) | 152/230 (66%) |
| Settings | 30/30 |
| Shop | 29/30 |
| Desktop (canvas) | 17/20 |
| Pausa ante clics riesgosos | 66/76 |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos bf16 ocupan 8,4 GB; con activaciones y overhead de runtime, se recomienda al menos 12-16 GB de VRAM para texto. Para computer use con `--vision-tower` hay que sumar el codificador visual del modelo base.
- GPU recomendadas: A100 o H100 para despliegue con batching a volumen; RTX 4090 (24 GB) como opción de gama alta en una sola tarjeta.
- GPU de consumo: cabe en tarjetas con 16 GB o más en bf16; en 12 GB el margen es ajustado y depende del runtime y del tamaño de lote.
- Opciones de despliegue: `serve.py` con endpoints HTTP propios, Docker con `--gpus all`, y `blink_mlx.py` en Apple silicon (MLX, solo texto/JSON y bf16). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El diseño de un forward pass por lote y el batching entre peticiones (`--batch-window-ms 5`) apuntan a alta capacidad de decisión por segundo, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| blink-4b | 4.205.751.296 | no disponible | Probabilidades sobre opciones tipadas | blink-research (no comercial) | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B aprox. | no disponible | Texto generado | Apache-2.0 | Hugging Face |
| blink-mimo-9b | no disponible | no disponible | Probabilidades sobre opciones tipadas | no disponible | Hugging Face |
| blink-27b | no disponible | no disponible | Probabilidades sobre opciones tipadas | no disponible | Hugging Face |

La comparación con clasificadores dedicados de tamaño pequeño no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: los pesos son solo para investigación y evaluación no comercial; el uso comercial requiere revisar `LICENSE.md` y el aviso del modelo base.
- Solo inglés: la model card declara únicamente `en`; el rendimiento en castellano u otros idiomas no está evaluado.
- No es generativo: no produce texto, no mantiene conversaciones y no sirve para tareas de redacción, resumen o código.
- Riesgo de calibración: las probabilidades dependen de la formulación del criterio y de las etiquetas; conviene validar umbrales con datos propios antes de automatizar decisiones.
- Sesgos heredados: al derivar de Qwen3.5-4B, puede arrastrar sesgos del corpus de entrenamiento original, no documentados en la model card.
- Resultados de computer use no comparables: las 230 tareas son aplicaciones propias del autor, no un benchmark público; no deben extrapolarse a entornos reales.
- Dependencias de versión fijas: el quickstart exige versiones concretas de torch, transformers y flash-linear-attention, lo que complica la integración en stacks existentes.
- Contexto y cuantización no documentados: no se publica longitud de contexto ni recetas de cuantización; el soporte MLX es solo bf16 y sin servidor.
- Madurez limitada: 40 descargas y 0 likes en el momento de la consulta; el proyecto es reciente y con poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thegovind/blink-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Space de demostración: https://huggingface.co/spaces/thegovind/blink
- Caso de computer use: https://thegovind.github.io/blink/computer-use/
- Referencia de API: https://thegovind.github.io/blink/api/
- Documentación: https://thegovind.github.io/blink/
- Repositorio GitHub: https://github.com/thegovind/blink
- Ejemplo MLX: https://github.com/thegovind/blink/tree/main/examples/mlx
- Ejemplo de computer use: https://github.com/thegovind/blink/tree/main/examples/cua
- Dataset de trazas de computer use: https://huggingface.co/datasets/thegovind/blink-cua
- Modelo hermano blink-mimo-9b: https://huggingface.co/thegovind/blink-mimo-9b
- Modelo hermano blink-27b: https://huggingface.co/thegovind/blink-27b
