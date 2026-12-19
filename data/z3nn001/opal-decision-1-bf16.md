# Z3NN001/Opal-decision-1-bf16

## Resumen

Opal-decision-1-bf16 es un modelo de decisión multimodal desarrollado por Z3NN001 (zen-ai), orientado a video e imagen. En lugar de generar texto libre, recibe una pregunta junto con un conjunto cerrado de opciones (o una escala ordenada) y devuelve cuál de ellas observa en el medio, acompañada de una distribución de probabilidad por opción. Está construido sobre el modelo base Danny-Dasilva/embeddinggemma-2-multimodal-typed-decision y cuenta con aproximadamente 440 millones de parámetros.

Su relevancia radica en que resuelve tareas de clasificación y question answering visual sin riesgo de divulgación o alucinación textual, con latencia baja (unos 0,65 s por clip en un Mac mini M4) y ejecución completamente local. El repositorio ocupa 0,9 GB en formato bf16 de PyTorch y se distribuye bajo licencia Apache 2.0, con variantes adicionales en MLX y GGUF publicadas por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de decisión multimodal derivado de embeddinggemma-2-multimodal-typed-decision) |
| Parametros totales | ~440 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa 4 fotogramas por clip de vídeo) |
| Tipos de cuantizacion | bf16 (PyTorch y MLX); Q8_0 y bf16 en GGUF |
| Idiomas soportados | en, es, fr, it, de |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch), MLX, GGUF |

## Arquitectura y entrenamiento

El modelo se presenta como un modelo de decisión multimodal construido sobre el base model `Danny-Dasilva/embeddinggemma-2-multimodal-typed-decision`, del que hereda la representación multimodal de tipo embedding. La información disponible no detalla la arquitectura interna (transformer, híbrida u otra), el número de tokens de entrenamiento ni la composición del dataset.

El mecanismo de inferencia consiste en codificar la pregunta junto con las opciones candidatas y el contenido visual (vídeo o imagen) y producir una distribución de probabilidad sobre las opciones. Para vídeo, el modelo muestrea 4 fotogramas distribuidos a lo largo del clip. No se han publicado detalles sobre RLHF, DPO ni técnicas de entrenamiento específicas.

## Capacidades

- Clasificación cerrada sobre vídeo e imagen: elige entre opciones proporcionadas por el usuario (qué ocurre, dónde, con qué objeto, quién, qué color, qué viene después).
- Puntuación ordinal ("rate"): evalúa niveles de peligro, esfuerzo, velocidad u otras escalas definidas por el usuario.
- Respuesta a múltiples preguntas sobre el mismo clip en una sola llamada.
- Detección de "ninguna de estas": el modelo reconoce cuándo la respuesta correcta no está entre las opciones si se incluye esa categoría.
- Lectura de texto en pantalla (títulos, subtítulos, carteles, fechas) eligiendo entre opciones.
- Localización temporal en vídeos largos: aplicando la misma pregunta por ventanas deslizantes se detecta el momento en que cambia la respuesta.
- Devuelve una probabilidad por opción junto con la respuesta seleccionada.
- Multilingüe: responde en inglés y español, y comprende preguntas en francés, italiano y alemán.
- Ejecución totalmente local, sin conexión ni API externa.

## Casos de uso

- Etiquetado y organización de vídeos o fotos: se plantean preguntas propias ("¿es interior o exterior?", "¿hay personas?") y el modelo asigna etiquetas con probabilidad asociada sin necesidad de fine-tuning.
- Enrutamiento y filtrado en pipelines de medios: usar las probabilidades devueltas para aplicar umbrales y decidir si un clip se envía a revisión humana, a un archivo o a una categoría concreta.
- Búsqueda de momentos en grabaciones largas: ejecutando la misma pregunta por ventanas de 10 segundos sobre un vídeo de 15 minutos se localiza el instante en que aparece un objeto o acción (por ejemplo, cuándo alguien sostiene un teléfono).
- Verificación de texto en pantalla: comprobar si un título, cartel o subtítulo coincide con una lista de candidatos, útil en control de calidad de contenido o moderación.
- Percepción para agentes y aplicaciones: un agente formula preguntas cerradas al modelo y recibe una opción con confianza, evitando respuestas generativas inestables.
- Análisis de seguridad o esfuerzo en vídeo deportivo o industrial: escalas ordinales de peligro, esfuerzo o velocidad con nivel y probabilidad.
- Clasificación multilingüe: el mismo flujo de preguntas funciona en inglés, español, francés, italiano y alemán sobre el mismo material.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre vídeos no vistos en entrenamiento:

| Prueba | Resultado |
|---|---|
| Preguntas en español sobre 24 vídeos aleatorios, 4 opciones cada una | 75 de 80 |
| Texto en pantalla con opciones parecidas (un vídeo) | 19 de 19 |
| Las mismas 15 preguntas en italiano, francés y alemán | 15, 14 y 14 de 15 |
| Nombrar la acción, 10 opciones, inglés | 86 % |
| Nombrar la acción, 10 opciones, español | 88 % |

Acuerdo con un modelo de visión mucho mayor sobre ~590 clips no vistos (mitad inglés, mitad español):

| Pregunta | Acuerdo |
|---|---|
| ¿Dónde está? | 96 % |
| ¿Qué objeto aparece? | 91 % |
| ¿Cuántas personas? | 86 % |
| Cualquier pregunta sobre el clip | 85 % |
| ¿Qué plano es? | 85 % |
| ¿Cuánto esfuerzo? (5 niveles) | 74 %, y 99 % dentro de un nivel |
| ¿Cuánta velocidad? (5 niveles) | 65 %, y 98 % dentro de un nivel |

Velocidad: aproximadamente 0,65 s por clip en un Mac mini M4, incluyendo varias preguntas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con ~440 M de parámetros en bf16 el peso ronda los 0,9 GB, por lo que la inferencia cabe holgadamente en GPU de consumo.
- GPU recomendadas: NVIDIA (CUDA), Apple MPS o CPU; probado en Mac mini M4.
- Cabe en GPU de consumo: sí, dado el tamaño del modelo.
- Opciones de despliegue: PyTorch (script `opal_decision.py`), MLX para Apple GPU y llama.cpp mediante la variante GGUF (Windows, Linux, macOS).
- Latencia y throughput: ~0,65 s por clip en Mac mini M4 con varias preguntas incluidas.

## Comparativa con modelos similares

No se han publicado comparativas directas con modelos de la misma categoría en la información disponible. Como referencia cualitativa, los modelos de visión-lenguaje generativos (por ejemplo, familias VLM de tamaño similar) producen texto libre y requieren prompts más elaborados para forzar respuestas cerradas, mientras que Opal-decision-1 restringe la salida a un conjunto de opciones con probabilidades. No hay datos de parámetros, contexto ni licencia de alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- No genera texto libre: solo puede responder dentro de las opciones o escalas que se le proporcionan; si la respuesta correcta no está en la lista y no se incluye "ninguna de estas", el modelo elegirá la opción más cercana.
- Muestrea únicamente 4 fotogramas por clip de vídeo, por lo que acciones o eventos breves entre fotogramas pueden no detectarse.
- Precisión limitada en escalas ordinales finas: 65 % en velocidad y 74 % en esfuerzo con 5 niveles, aunque el 98-99 % cae dentro de un nivel del valor correcto.
- Idiomas: responde en inglés y español; en francés, italiano y alemán comprende preguntas pero el autor no garantiza la misma calidad de respuesta.
- Riesgo de alucinación reducido por el formato cerrado, pero el modelo puede asignar alta probabilidad a una opción incorrecta cuando las opciones son ambiguas o el contenido visual es pobre.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft; revisar los términos del modelo base `Danny-Dasilva/embeddinggemma-2-multimodal-typed-decision` por si impone condiciones adicionales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: modelo muy reciente y sin validación comunitaria amplia.
- No se dispone de información sobre sesgos demográficos, de género o culturales del modelo.

## Enlaces

- Hugging Face (bf16 PyTorch): https://huggingface.co/Z3NN001/Opal-decision-1-bf16
- Variante MLX bf16: https://huggingface.co/Z3NN001/Opal-decision-1-MLX-bf16
- Variante GGUF: https://huggingface.co/Z3NN001/Opal-decision-1-GGUF
- Modelo base: https://huggingface.co/Danny-Dasilva/embeddinggemma-2-multimodal-typed-decision
