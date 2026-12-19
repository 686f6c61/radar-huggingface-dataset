# waddie/cloudmini-3.3-FP8

## Resumen

cloudmini-3.3-FP8 es un modelo multimodal conversacional derivado de la familia Gemma 4 (etiqueta `gemma4` en el repositorio), publicado por el usuario waddie y cuantizado en FP8 dinámico con escalas de peso por salida mediante la librería `compressed-tensors`. Está especializado en respuestas cortas, conversaciones con múltiples participantes, preguntas sobre imágenes y llamadas a herramientas (tool calling), con un pipeline declarado de `image-text-to-text`.

El modelo parte de los pesos de waddie/cloudmini-3.2 y añade en esta revisión un ajuste LoRA solo de texto sobre 1.000 conversaciones originales, más ejemplos breves de identidad, conocimiento general, uso de herramientas y engagement. El ajuste se aplicó únicamente a las capas de lenguaje 12 a 41, con el objetivo declarado de que el modelo use la conversación inmediata en lugar de asumir un contexto cuando un mensaje es ambiguo.

Con 7.941.100.874 parámetros en los metadatos del Hub y un repositorio de 36,1 GB en safetensors, es un modelo de tamaño medio-alto orientado a despliegues multimodales con cuantización FP8. Su relevancia actual reside en ser un ejemplo de ajuste fino ligero (LoRA) sobre un modelo base multimodal de la familia Gemma, con soporte explícito de acciones estructuradas (`react`, `edit_message`, `ignore`) y un esquema de muestreo recomendado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (etiqueta `gemma4`), con capas de lenguaje adaptadas mediante LoRA en las capas 12 a 41 |
| Parametros totales | 7.941.100.874 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 dinámico con escalas de peso por salida (`compressed-tensors`) |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre la familia Gemma 4, con etiqueta de arquitectura `gemma4` y pipeline `image-text-to-text`, lo que implica un codificador visual acoplado a un backbone de lenguaje tipo transformer. La revisión 3.3 añade un pase LoRA exclusivamente de texto sobre 1.000 conversaciones originales, complementado con ejemplos cortos de identidad, conocimiento general, uso de herramientas y engagement. El ajuste se restringió a las capas de lenguaje 12 a 41, dejando intactas las capas inferiores y el resto de componentes.

La cuantización es FP8 dinámico con escalas de peso por salida, implementada con `compressed-tensors`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. El autor recomienda un esquema de muestreo concreto: `temperature=0.75`, `top_p=0.95`, `top_k=64`, `min_p=0.07`, `repetition_penalty=1.08` y `enable_thinking=False`.

## Capacidades

- Generación de texto conversacional orientada a respuestas cortas.
- Conversaciones con múltiples participantes (multi-person chat).
- Comprensión de imágenes y respuesta a preguntas sobre ellas (pipeline `image-text-to-text`).
- Llamadas a herramientas (tool calling / function calling).
- Acciones estructuradas con tres verbos soportados: `react`, `edit_message` e `ignore`.
- Uso del contexto inmediato de la conversación para resolver mensajes ambiguos, sin necesidad de prompt de identidad.
- Modo de pensamiento desactivado por defecto (`enable_thinking=False` en el muestreo sugerido).
- Capacidades multilingües: no disponible (no se declara lista de idiomas).

## Casos de uso

- Atención al cliente en chat grupal: el modelo está entrenado para conversaciones con varios participantes y respuestas breves, lo que permite gestionar hilos donde intervienen cliente y agentes sin que las respuestas se alarguen en exceso.
- Moderación y reacción en comunidades: las acciones `react`, `ignore` y `edit_message` permiten integrar el modelo en bots que reaccionan a mensajes o editan contenido, siempre verificando propiedad y permisos del objetivo antes de ejecutar la llamada generada, tal como advierte el autor.
- Preguntas sobre imágenes en soporte técnico: al ser un modelo `image-text-to-text`, puede recibir capturas de pantalla o fotos y responder preguntas concretas sobre su contenido en un flujo conversacional.
- Asistentes con tool calling en aplicaciones internas: el soporte de llamadas a herramientas permite conectar el modelo a APIs de calendario, tickets o bases de conocimiento, con respuestas cortas adecuadas para interfaces de chat.
- Prototipado de agentes conversacionales ligeros: el ajuste LoRA sobre capas 12 a 41 y el muestreo recomendado facilitan experimentar con un modelo multimodal de ~7,9 mil millones de parámetros en entornos de investigación.
- Clasificación y enrutado de mensajes ambiguos: el objetivo declarado del ajuste es usar la conversación inmediata en lugar de asumir un contexto, lo que encaja en tareas de desambiguación y enrutado dentro de pipelines de mensajería.
- Despliegue en infraestructura con aceleración FP8: la cuantización FP8 con `compressed-tensors` está pensada para servidores con GPUs que soporten FP8 (por ejemplo, H100), reduciendo el footprint frente a los pesos en precisión completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 36,1 GB en safetensors, lo que da una referencia del espacio en disco necesario para los pesos cuantizados en FP8.
- VRAM estimada para inferencia: no disponible de forma explícita; con 7,94 mil millones de parámetros en FP8, los pesos rondan los 8 GB, a los que hay que sumar caché KV, activaciones y el codificador visual, por lo que se recomienda planificar con margen adicional.
- GPU recomendadas: no disponible en la información proporcionada; la cuantización FP8 sugiere GPUs con soporte nativo de FP8 (por ejemplo, H100) para aprovechar el formato, aunque no se documenta compatibilidad concreta.
- Cabe en GPU de consumo: no disponible (no se confirma ni descarta).
- Opciones de despliegue: no disponible; el formato safetensors con `compressed-tensors` es compatible con frameworks de inferencia que soporten dicha librería, pero no se enumeran en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia estructural, el propio autor indica que el modelo deriva de waddie/cloudmini-3.2 y de la familia Gemma 4, pero no se ofrecen cifras comparativas de parámetros, contexto, rendimiento ni licencia frente a alternativas concretas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| waddie/cloudmini-3.3-FP8 | 7.941.100.874 | no disponible | gemma | Hugging Face (50 descargas) |
| waddie/cloudmini-3.2 | no disponible | no disponible | no disponible | Hugging Face (modelo base declarado) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor advierte que los prompts cortos pueden llevar a contexto inventado o referencias equivocadas; hay que verificar las afirmaciones factuales.
- Las acciones propuestas (`react`, `edit_message`, `ignore`) deben tratarse como sugerencias y comprobar propiedad y permisos del objetivo antes de ejecutarlas.
- Riesgo de alucinación en conocimiento general: el ajuste incluye ejemplos breves de conocimiento general, pero no se documenta una evaluación de fidelidad factual.
- Contexto máximo no documentado: se desconoce la longitud de ventana soportada, lo que limita planificar conversaciones largas.
- Idiomas soportados no declarados: no se puede asumir cobertura multilingüe más allá de lo que el modelo base Gemma 4 ofrezca.
- Licencia `gemma`: sujeta a los términos de la licencia de Gemma, que imponen condiciones de uso (incluidas obligaciones de atribución y políticas de uso aceptable); conviene revisar el texto completo antes de un uso comercial.
- Modelo con muy poca tracción en el Hub (50 descargas, 0 likes) y publicado por un autor individual, sin evaluación independiente publicada.
- El ajuste LoRA solo cubre las capas de lenguaje 12 a 41 y solo texto; el comportamiento multimodal no fue adaptado en esta revisión.
- `enable_thinking=False` en el muestreo sugerido: el modo de razonamiento está desactivado por defecto, lo que puede afectar tareas que requieran cadenas de razonamiento largas.

## Enlaces

- Hugging Face: https://huggingface.co/waddie/cloudmini-3.3-FP8
- Modelo base declarado: https://huggingface.co/waddie/cloudmini-3.2
