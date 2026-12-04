# VTN-TokenFactory/Telasap-4B-v1.1

## Resumen

Telasap-4B-v1.1 es un modelo de decisión de aproximadamente 4.500 millones de parámetros desarrollado por VTN-TokenFactory, obtenido mediante ajuste fino supervisado sobre Qwen/Qwen3.5-4B. A diferencia de un modelo generativo convencional, no produce texto libre: en una única pasada forward puntúa todas las opciones de una pregunta y devuelve probabilidades calibradas por opción. Está diseñado para tareas de enrutamiento, clasificación y puntuación dentro de sistemas conversacionales y de atención al cliente.

El modelo se distribuye con un servidor de inferencia propio (`telasap_server.py`) que implementa el protocolo JevBench `/v1/systemone` con adaptador `typesafe`, e incluye endpoints de salud (`/healthz`) y listado de modelos (`/v1/models`). La model card advierte explícitamente que la generación de texto con `transformers` estándar no reproduce su comportamiento, por lo que el uso previsto pasa por el servidor incluido.

Es relevante por su enfoque: separa la decisión (elegir entre opciones, estimar probabilidad de un booleano o asignar un nivel en una escala) de la generación, lo que permite obtener salidas estructuradas y calibradas sin necesidad de prompting complejo ni parseo de texto. Su licencia Apache 2.0 y su tamaño contenido (cabe en una GPU de 16 GB) lo hacen apto para despliegues de producción modestos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.5-4B (tag `qwen3_5`), ajuste fino para decisión |
| Parámetros totales | 4.539.265.536 (~4,5B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | hasta 32k tokens de entrada |
| Tipos de cuantización | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de ~4,5B parámetros, y se ajusta mediante fine-tuning supervisado para una tarea de puntuación de opciones en una sola pasada forward. No se trata de un modelo MoE ni de una arquitectura híbrida según la información disponible. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La innovación destacable es el formato de decisión: el modelo recibe un `state` (por ejemplo, el texto de un ticket) y un conjunto de `questions`, cada una con un tipo (`noul`, `choice` o `score`) y unos `criteria`, y devuelve probabilidades por opción, confianza y, en el caso de `score`, el índice de nivel esperado y una leyenda. Además, se incluye un `tokenizer.json` propio cuyo patrón de pre-tokenización (`[^\r\n\p{L}\p{N}]?\p{L}+`) difiere del tokenizer del modelo base para algunos sistemas de escritura (devanagari, tailandés, birmano, jemer), por lo que debe conservarse el tokenizer incluido para no alterar los límites de token en esos idiomas.

## Capacidades

- Puntuación de opciones en una sola pasada: devuelve probabilidades calibradas por cada opción de una pregunta de tipo `choice` (de 1 a 255 opciones).
- Decisión booleana: el tipo `noul` estima p(true) para preguntas de sí/no, con criterios opcionales para los valores verdadero y falso.
- Puntuación en escala ordinal: el tipo `score` asigna un nivel esperado sobre una lista ordenada de 2 a 10 niveles, con probabilidades y leyenda.
- Cálculo de confianza: cada respuesta incluye un campo `confidence` derivado de las probabilidades.
- Enrutamiento y clasificación: pensado para decidir a qué equipo, categoría o cola asignar una entrada.
- Procesamiento de contexto largo: admite hasta 32k tokens de entrada, útil para tickets o conversaciones extensas.
- Entrada solo de texto: las peticiones con imágenes se rechazan explícitamente, pese a que el pipeline declarado en Hugging Face sea `image-text-to-text`.
- No genera texto libre: la model card indica que la generación con `transformers` estándar no reproduce su comportamiento.
- Soporte multilingüe: no declarado explícitamente; el tokenizer propio sugiere cobertura de varios sistemas de escritura, pero no hay lista publicada.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket como `state` y una pregunta `choice` con opciones como `billing`, `shipping` o `technical`; devuelve la probabilidad de cada equipo y permite aplicar umbrales de confianza antes de escalar a un humano.
- Priorización de urgencias: con una pregunta `noul` del tipo "¿requiere respuesta en una hora?", se obtiene p(true) y se ordena la cola de atención en función de esa probabilidad.
- Clasificación de intención en asistentes conversacionales: dentro de un pipeline de diálogo, el modelo decide la intención del usuario entre un conjunto cerrado de opciones antes de invocar la habilidad correspondiente.
- Puntuación de satisfacción o severidad: con una pregunta `score` de 5 niveles, se estima la gravedad de una incidencia o el grado de enfado del cliente a partir del historial de conversación.
- Moderación y triaje de contenido: clasificación de mensajes en categorías predefinidas con probabilidades por categoría, útil para derivar casos dudosos a revisión manual.
- Encuestas y formularios automatizados: conversión de respuestas abiertas en una escala ordinal o en una elección entre alternativas, con confianza asociada para descartar casos ambiguos.
- Enrutamiento interno de correo o documentación: asignación de documentos entrantes a departamentos o etiquetas mediante preguntas `choice` con descripciones por opción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 16 GB en una sola GPU, según indica la model card (pesos en bfloat16 de ~4,5B parámetros, unos 9 GB, más overhead de activaciones y contexto).
- GPU recomendadas: una GPU con 16 GB o más; no se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más de VRAM (por ejemplo, gama RTX 4080/4090 y superiores), siempre que se respete el requisito de una sola GPU.
- Opciones de despliegue: servidor incluido `inference/telasap_server.py` con el protocolo JevBench `/v1/systemone`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Telasap-4B-v1.1 | ~4,5B | 32k | Decisión y puntuación de opciones | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4,5B | no disponible | Generación de texto multimodal | no disponible | Hugging Face |
| Alternativas de clasificación de tamaño similar | no disponible | no disponible | Clasificación | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables de la misma categoría (modelos de decisión con salida de probabilidades por opción) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre y la generación con `transformers` estándar no reproduce su comportamiento; debe usarse el servidor incluido.
- Rechaza peticiones con imágenes, a pesar de que el pipeline declarado en Hugging Face sea `image-text-to-text`.
- No se declara la lista de idiomas soportados; el rendimiento fuera de los idiomas cubiertos por el tokenizer y los datos de entrenamiento es incierto.
- El tokenizer incluido difiere del del modelo base en algunos sistemas de escritura; sustituirlo puede alterar los límites de token y degradar las decisiones.
- Riesgo de alucinación y calibración: las probabilidades son "calibradas" según la model card, pero no se publican métricas de calibración (ECE, Brier) que lo verifiquen.
- Sesgos: no se documentan evaluaciones de sesgo ni de equidad.
- Límite de 32k tokens de entrada; textos más largos requieren truncado o segmentación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen/Qwen3.5-4B, cuya licencia no se detalla en la información disponible.
- Para producción: conviene validar umbrales de confianza con datos propios y monitorizar la deriva, dado que no hay benchmarks públicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VTN-TokenFactory/Telasap-4B-v1.1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio del servidor de inferencia: incluido en el propio repositorio del modelo (`inference/telasap_server.py`)
- Paper, blog o demo: no disponibles en la información proporcionada.
