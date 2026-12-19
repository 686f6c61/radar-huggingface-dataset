# vllm-sr/d3.1-nano-INT4

## Resumen

d3.1-nano-INT4 es la versión cuantizada a int4 de d3.1-nano, un modelo de decisión multimodal de 2,21 mil millones de parámetros (incluyendo un codificador de visión de 0,33B) desarrollado por vllm-sr dentro de la familia Decision 3.0. No es un modelo generativo al uso: recibe una entrada (texto o JSON, opcionalmente con imágenes y vídeos) junto con un conjunto de preguntas tipificadas (elección entre opciones, sí/no o puntuación en una escala) y devuelve, en una sola llamada, una probabilidad para cada respuesta posible.

La relevancia de esta variante radica en el compromiso memoria/velocidad: reduce el peso en disco de 4,43 GB (modelo base) a 2,48 GB mediante cuantización W4A16, manteniendo una puntuación de 62,40 en el Jev Decision Index 0.3 frente a los 62,96 del modelo sin cuantizar, y conservando el 98,01% de sus respuestas principales. La contrapartida es la latencia: 49,0 ms frente a 38,9 ms en mediana para una petición de texto con tres preguntas sobre una AMD Instinct MI300X.

El modelo está pensado para arquitecturas de "sistema uno": decisiones rápidas y probabilísticas sobre entradas estructuradas, no para generación libre de texto. Su licencia es Apache-2.0 y requiere código personalizado (`custom_code`) para su carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con capas de atención lineal Gated DeltaNet y codificador de visión; modelo de decisión (no generativo) |
| Parametros totales | 2,21B (incluye 0,33B del codificador de visión) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 weight-only W4A16 (compressed-tensors `pack-quantized`): pesos int4 asimétricos con zero points en grupos de 32 y escalas BF16; activaciones en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (avisos de terceros en NOTICE) |
| Formato de pesos | safetensors (repo de 2,5 GB; pesos en disco 2,48 GB) |

## Arquitectura y entrenamiento

d3.1-nano-INT4 deriva de d3.1-nano en la revisión `2235850e` (los pesos de su ejecución del Decision Index). La cuantización afecta a 150 proyecciones del decodificador: se aplica suavizado AWQ (escalas sensibles a la activación plegadas en las normas previas y en `up_proj`) seguido de redondeo GPTQ, con pesos int4 asimétricos, zero points en grupos de 32 y escalas BF16. Las activaciones permanecen en BF16. Las proyecciones `in_proj_a` / `in_proj_b` de las capas Gated DeltaNet, la torre de visión, los embeddings y la readout se mantienen tal como se publicaron, salvo donde se plegaron las escalas.

La calibración se realizó con 512 prompts de texto del primer shard de entrenamiento del dataset `tasksource-jev-typed-decisions`, sin peticiones de imagen ni vídeo. El modelo base incorpora capas de atención lineal Gated DeltaNet (con soporte opcional de kernels rápidos mediante `flash-linear-attention`) y un codificador de visión sin modificar respecto al modelo original. No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Clasificación zero-shot mediante preguntas tipificadas: elección entre opciones (choice), sí/no (noul) y puntuación en escala (score).
- Respuesta conjunta de múltiples preguntas sobre la misma entrada en una sola llamada, cada una con su propia pasada hacia delante y una probabilidad por opción.
- Procesamiento de texto y JSON como entrada.
- Procesamiento de imágenes: múltiples imágenes por petición (PNG, JPEG, WebP) en forma de rutas, URLs, imágenes PIL o data URLs base64; todas las preguntas de la petición ven todas las imágenes.
- Procesamiento de vídeo: múltiples vídeos por petición (MP4, WebM, MOV, MKV) en forma de rutas, URLs, data URLs base64 o arrays de fotogramas, leídos a 2 fotogramas por segundo.
- No es un modelo generativo: no produce texto libre, tool calling ni razonamiento multi-paso en el sentido habitual de un LLM.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket (y opcionalmente capturas o recibos adjuntos) y devuelve la probabilidad de que corresponda a cada equipo (devoluciones, facturación, técnico), permitiendo umbrales de confianza para escalado automático.
- Verificación documental en flujos de devolución: con una imagen del recibo adjunta, responde preguntas sí/no como "¿tiene el cliente un recibo?" y puntúa la urgencia de la solicitud en una escala, todo en una llamada.
- Moderación y clasificación de contenido: clasificación zero-shot de publicaciones o mensajes en categorías definidas por el operador, con probabilidades por clase para calibrar políticas de revisión.
- Análisis de vídeo para control de calidad: muestreo a 2 fps de vídeos de línea de producción o de entregas para responder preguntas binarias o de elección sobre defectos, con la ventaja de procesar varios vídeos por petición.
- Filtrado previo en pipelines RAG o de agentes: decidir rápidamente si un documento o una consulta pertenece a un dominio determinado antes de invocar un modelo generativo más costoso.
- Evaluación de encuestas o formularios: puntuación automática de respuestas abiertas en escalas definidas y extracción de decisiones sí/no sobre criterios de admisión o elegibilidad.
- Triaje multimodal en atención al cliente: combinación de texto e imágenes (por ejemplo, una foto del producto dañado) para decidir la ruta y la prioridad con una única llamada de bajo coste de memoria.

## Benchmarks y rendimiento

| Benchmark | d3.1-nano-INT4 | d3.1-nano | Notas |
|---|---|---|---|
| Jev Decision Index 0.3 (suite pública) | 62,40 | 62,96 | 140.178 peticiones públicas respondidas, ninguna sin soporte; coincidencia en la respuesta principal en el 98,01% de 283.159 preguntas; todas las áreas a menos de 1,0 punto del base |
| Jev Decision Index vision board 0.3 (suite pública) | 59,46 | 60,07 | Coincidencia en la respuesta principal en el 93,98% de 12.210 preguntas |
| Perception Test (validación, 19.140 preguntas) | 64,67% | 65,18% | Medido en la misma máquina |

Latencia medida en una AMD Instinct MI300X: 49,0 ms de mediana para una petición de texto con tres preguntas, frente a 38,9 ms del modelo base. El autor indica explícitamente que la cuantización ahorra memoria, no tiempo, y recomienda d3.1-nano-FP8 cuando la velocidad es prioritaria.

## Requisitos de hardware

- VRAM: 2,48 GB de memoria GPU tras la carga (frente a 4,43 GB del modelo base y 3,36 GB de la variante FP8).
- No requiere unidades matriciales especiales; medido en una AMD Instinct MI300X.
- Cabe holgadamente en cualquier GPU de consumo con 4 GB o más de VRAM, aunque no se han publicado pruebas específicas en GPU de consumo.
- Despliegue: carga mediante código personalizado incluido en el repositorio (`d3q.load.load_d3`) con `transformers==5.17.0`, `compressed-tensors>=0.17`, torch, torchvision, triton, pillow, opencv-python-headless, safetensors y accelerate; opcionalmente `flash-linear-attention` para kernels rápidos de las capas de atención lineal.
- Latencia: 49,0 ms de mediana por petición de texto con tres preguntas en MI300X. No se han publicado datos de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Peso en disco | Contexto | Jev Decision Index 0.3 | Licencia |
|---|---|---|---|---|---|
| d3.1-nano-INT4 | 2,21B | 2,48 GB | No disponible | 62,40 | Apache-2.0 |
| d3.1-nano | 2,21B | 4,43 GB | No disponible | 62,96 | Apache-2.0 |
| d3.1-nano-FP8 | 2,21B | 3,36 GB | No disponible | No disponible | Apache-2.0 |

No se dispone de información sobre modelos comparables de otras familias en la documentación proporcionada. La comparativa natural es con las otras dos variantes de la misma familia: INT4 minimiza memoria a costa de latencia; FP8 es la opción recomendada cuando prima la velocidad.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni soporta tool calling o razonamiento multi-paso; solo responde preguntas tipificadas con probabilidades.
- La cuantización introduce una pequeña pérdida de precisión: 0,56 puntos en el Jev Decision Index 0.3 y 0,61 puntos en el tablero de visión, con coincidencia del 98,01% en texto y del 93,98% en visión respecto a la respuesta principal del base.
- La calibración se hizo solo con texto (512 prompts), sin datos de imagen ni vídeo, por lo que el comportamiento cuantizado en modalidades visuales no está calibrado específicamente.
- Latencia superior al modelo base (49,0 ms frente a 38,9 ms en mediana) porque las capas int4 desempaquetan los pesos a BF16 en cada producto; no usar esta variante si la velocidad es crítica.
- La longitud de contexto y los idiomas soportados no están documentados en la información disponible.
- Requiere código personalizado (`custom_code`) y versiones específicas de dependencias (`transformers==5.17.0`, `compressed-tensors>=0.17`), lo que puede complicar la integración en entornos estándar.
- Riesgo de alucinación no aplica en el sentido generativo, pero las probabilidades de decisión pueden estar mal calibradas fuera de la distribución de los datos de entrenamiento; conviene validar umbrales en el dominio de uso.
- Licencia Apache-2.0 permite uso comercial, pero deben respetarse los avisos de terceros incluidos en el archivo NOTICE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vllm-sr/d3.1-nano-INT4
- Modelo base: https://huggingface.co/vllm-sr/d3.1-nano
- Variante FP8: https://huggingface.co/vllm-sr/d3.1-nano-FP8
- Dataset de calibración: https://huggingface.co/datasets/tasksource/tasksource-jev-typed-decisions
