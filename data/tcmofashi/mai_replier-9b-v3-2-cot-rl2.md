# tcmofashi/mai_replier-9b-v3.2-cot-rl2

## Resumen

mai_replier-9b-v3.2-cot-rl2 es un ajuste fino (fine-tune) completo del modelo Qwen3.5-9B, desarrollado por el usuario tcmofashi, orientado a la generación de respuestas conversacionales en grupos de chat chinos (QQ) y escenarios de roleplay multirrol. El modelo está diseñado como un "replicador retro" que, a partir de un historial de conversación grupal con imágenes intercaladas, produce una réplica breve y natural en chino, emulando el tono de un participante humano del grupo.

La arquitectura subyacente es `Qwen3_5ForConditionalGeneration`, un transformer híbrido con 24 capas de atención lineal (GDN, gated delta network) y 8 capas de atención completa, con un vocabulario de 248.320 tokens. El modelo cuenta con 9.409.813.744 parámetros totales y se distribuye en FP16 (un único `model.safetensors` de aproximadamente 18,82 GB), incluyendo el módulo visual para entrada de imagen y texto intercalados.

Su rasgo diferencial es la activación por defecto de un modo de razonamiento corto (etiquetas think) que obliga al modelo a sintetizar brevemente el contexto y las relaciones entre participantes antes de emitir la respuesta final. Este ajuste se entrenó con refuerzo (RL) sobre el modelo base y se publica bajo licencia Apache 2.0, lo que lo hace relevante para prototipos de agentes conversacionales multiusuario en chino con soporte multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer híbrido: 24 capas GDN + 8 capas Full Attention) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `--max-model-len 16384`) |
| Tipos de cuantizacion | pesos publicados en FP16; no se documentan otras cuantizaciones oficiales |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16, archivo único de ~18,82 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, una arquitectura híbrida que combina 24 capas de atención lineal basada en GDN (gated delta network) con 8 capas de atención completa, y un vocabulario de 248.320 tokens. Incluye un módulo visual que permite procesar entradas de imagen y texto intercaladas, siguiendo el pipeline `image-text-to-text`. El ajuste fino se realizó sobre los pesos completos del modelo base, no como adaptador, y se distribuye en precisión FP16.

El autor indica que este checkpoint corresponde a un entrenamiento con refuerzo (RL, iteración "rl2") sobre el modelo base, con el objetivo de activar un modo de razonamiento corto. El prompt de sistema se limita a fijar la persona del personaje, mientras que el mensaje de usuario transporta el historial completo del grupo, la mención que dispara la respuesta y, opcionalmente, directrices de un planificador externo. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como DPO o RLHF más allá de la mención genérica a RL. Tampoco se documentan innovaciones como decodificación especulativa.

## Capacidades

- Generación de texto conversacional breve y natural en chino, orientada a grupos de chat y roleplay.
- Razonamiento corto previo a la respuesta mediante etiquetas think, que sintetiza relaciones entre participantes y hechos del contexto.
- Procesamiento multimodal de imágenes intercaladas en el historial de conversación (pipeline image-text-to-text).
- Comprensión de contextos multiusuario con formato específico: marcas de tiempo, referencias a mensajes citados, menciones con @, marcadores de emoticonos e imágenes, y eventos del grupo (por ejemplo, retirada de mensajes).
- Soporte de un planificador externo que puede inyectar directrices de conversación en el prompt de usuario.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta capacidad de agentes multi-paso más allá del razonamiento corto interno.
- Capacidad multilingüe limitada al chino según la model card.

## Casos de uso

- Moderación y dinamización de grupos de QQ: el modelo puede generar réplicas contextuales a partir del historial del grupo, respetando el tono y las relaciones entre participantes, gracias a su formato de prompt específico para chat grupal.
- Roleplay multiusuario: permite encarnar un personaje con persona fija en el mensaje de sistema y responder a menciones concretas dentro de una conversación con varios interlocutores.
- Asistencia conversacional con imágenes: al aceptar entradas de imagen intercaladas, puede comentar imágenes compartidas en el grupo (por ejemplo, memes o capturas) manteniendo la coherencia del hilo.
- Prototipos de agentes sociales: sirve como base para experimentar con razonamiento corto en conversaciones de grupo, separando el contenido de razonamiento del texto final mediante el parser de razonamiento de vLLM.
- Investigación sobre razonamiento en diálogo: el modo de etiquetas think permite estudiar cómo un modelo de 9B sintetiza contexto social antes de responder, con la salida de razonamiento accesible vía `reasoning_content`.
- Generación de respuestas de acompañamiento en escenarios de chat privado: la model card menciona compatibilidad con plantillas de chat privado además de las grupales.
- Evaluación de pipelines multimodales de bajo coste: al ser un modelo de 9B en FP16, puede desplegarse en una sola GPU para pruebas de integración con APIs compatibles con OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 18,8 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB para contexto moderado.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para FP16 con contexto limitado; para contextos largos o varias imágenes conviene A100/H100.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con `--max-model-len` reducido (el autor sugiere bajar a 8192 si hay presión de memoria); en GPUs de 16 GB requeriría cuantización no documentada oficialmente.
- Opciones de despliegue: vLLM (ejemplo oficial con `--reasoning-parser qwen3`), Transformers con `AutoModelForImageTextToText` y `AutoProcessor`; llama.cpp se menciona solo para el parámetro `--repeat-penalty`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| mai_replier-9b-v3.2-cot-rl2 | 9,4 B | no disponible (ejemplo a 16k) | texto + imagen | Apache 2.0 | Razonamiento corto activado por defecto; especializado en chat grupal chino |
| mai_replier-9b-v3.1-rl4 | 9 B (base) | no disponible | texto + imagen | Apache 2.0 | Sin cadena de pensamiento; estilo sobrio; misma familia |
| mai_replier-9b-v3.1-rl9 | 9 B (base) | no disponible | texto + imagen | Apache 2.0 | Sin cadena de pensamiento; estilo más vivo; misma familia |
| Qwen3.5-9B (base) | 9 B | no disponible | texto + imagen | Apache 2.0 | Modelo base sin ajuste conversacional específico |

## Limitaciones y advertencias

- El modelo está entrenado y documentado únicamente para chino; su rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación en la síntesis del contexto del grupo, especialmente con historiales largos o ambiguos.
- El modo de razonamiento requiere desactivar `repetition_penalty` y `presence_penalty`; aplicar los valores de la serie v3.1 puede provocar palabras inventadas, deformación lógica o truncamiento.
- El prompt exige un formato muy específico (doble mensaje, marcas de tiempo, referencias, marcadores de imagen); desviarse de él puede degradar la calidad de las respuestas.
- La model card pide evitar contenido ilegal, sexual, violento o político; no se documentan filtros técnicos que lo garanticen.
- No se documentan sesgos específicos ni evaluaciones de seguridad.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del rendimiento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B debe verificarse por separado en cuanto a sus términos.
- El tamaño del repositorio (18,8 GB) y la ausencia de cuantizaciones oficiales dificultan el despliegue en hardware limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tcmofashi/mai_replier-9b-v3.2-cot-rl2
- Versión v3.1-rl4: https://huggingface.co/tcmofashi/mai_replier-9b-v3.1-rl4
- Versión v3.1-rl9: https://huggingface.co/tcmofashi/mai_replier-9b-v3.1-rl9
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
