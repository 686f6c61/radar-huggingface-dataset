# schift-io/Inkling-2-Mini-Schift-Writer-Tuned

## Resumen

Inkling-2-Mini-Schift-Writer-Tuned es un ajuste fino (LoRA) del modelo multimodal Inkling-2-Mini de Thinking Machines Lab, publicado por schift-io bajo licencia Apache 2.0. El objetivo del ajuste es que el modelo escriba textos breves en coreano con un registro coloquial y conversacional, orientado a copywriting de producto, respuestas a clientes y recomendaciones.

El modelo hereda la arquitectura inkling2_loop del modelo base, que es de tipo image-text-to-text (acepta imagen y texto como entrada y genera texto). El repositorio ocupa 20,2 GB y los pesos están en formato safetensors, con variantes en 8 bits etiquetadas como modelopt. El pipeline declarado es text-generation y la librería transformers (se exige la versión 5.27 o superior).

Es relevante ahora porque demuestra un caso de especialización de bajo coste (LoRA) sobre un modelo base recién publicado, con una evaluación cualitativa por votación ciega frente a cuatro modelos competidores. No obstante, se trata de un modelo con 0 descargas y 0 likes en el momento de la consulta, y toda la evidencia de rendimiento es comparativa y subjetiva, sin benchmarks estandarizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | inkling2_loop (image-text-to-text, multimodal; clase `Inkling2LoopForConditionalGeneration`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (etiqueta modelopt); pesos en safetensors |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es `inkling2_loop`, con dos componentes diferenciados en el código de ejemplo: `model.vision_tower` (torre de visión) y `model.language_model` junto con `lm_head`. El ejemplo de carga mapea la torre de visión a CPU y el modelo de lenguaje a GPU, lo que indica un diseño multimodal con torre de visión separada. El ajuste se realizó mediante LoRA sobre el modelo base `thinkingmachines/Inkling-2-Mini`, según las etiquetas del repositorio y la declaración `base_model_relation: finetune`.

No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset de ajuste ni el uso de RLHF o DPO. La evaluación del autor consiste en una votación ciega: cinco modelos generaron seis textos de copywriting a partir del mismo briefing de producto, con 9 votantes y 54 votos totales en total. El modelo ajustado obtuvo 16 votos, frente a 12, 11, 9 y 6 de los competidores (entre ellos el propio Inkling original). En tres de los seis textos quedó primero o empatado en primera posición, y en esos tres casos produjo el texto más corto de los cinco modelos. Los 30 textos generados y los votos por texto están publicados en el dataset `schift-io/Schift-Writer-Compare`.

## Capacidades

- Generación de texto en coreano con registro coloquial y breve, orientada a copywriting.
- Redacción de titulares, descripciones de producto y textos publicitarios cortos.
- Redacción de borradores de respuesta a clientes y mensajes de Slack o correo.
- Textos de recomendación en primera persona con tono conversacional informal.
- Entrada multimodal imagen-texto (heredada del modelo base, etiqueta `image-text-to-text`).
- Mantenimiento de instrucciones de sistema (el ejemplo de la model card usa un mensaje de sistema que fija la persona y prohíbe exageraciones).
- No hay información sobre soporte de tool calling, function calling, agentes, modo de razonamiento explícito ni capacidades de audio.
- Capacidad multilingüe: no disponible más allá del coreano declarado.

## Casos de uso

- Copywriting de producto en coreano: el modelo está ajustado para generar titulares y descripciones breves a partir de un briefing de características, como muestran los textos de ejemplo sobre una app de reuniones.
- Redacción de borradores de respuesta en herramientas de productividad: integrado tras un paso de transcripción, puede producir respuestas de Slack o correo en una o dos frases a partir del contexto de la reunión.
- Soporte al cliente en coreano: genera respuestas concisas y cercanas para consultas frecuentes, aprovechando su tendencia a frases cortas.
- Textos de recomendación entre pares: mensajes para convencer a un compañero de adoptar una herramienta, con registro informal de primera persona.
- Generación de variantes de creatividades para tests A/B: permite obtener múltiples versiones cortas de un mismo mensaje para medir conversión.
- Reseñas y descripciones de producto en marketplaces coreanos: redacción de fichas y bullets con tono natural y sin exageraciones, siempre que el prompt imponga restricciones de factualidad.
- Prototipado rápido de asistentes de escritura en coreano: el modelo es un finetune LoRA sobre un base más grande, útil como punto de partida de bajo coste para dominios de escritura breve.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. La única evidencia de rendimiento es la votación ciega del autor:

| Posicion | Modelo | Votos (54 totales) |
|---|---|---|
| 1 | Inkling Schift Writer Tuned | 16 |
| 2 | Tercero A | 12 |
| 3 | Inkling original | 11 |
| 4 | Tercero B | 9 |
| 5 | Tercero C | 6 |

Por escenario evaluado (9 votos cada uno):

| Escenario | Votos del modelo | Posicion |
|---|---|---|
| Presentacion de grabacion de reuniones y borrador de respuesta | 4 | 1.º en solitario |
| Tres razones para usar app y PC juntos | 4 | 1.º en solitario |
| Recomendacion de la app a un companero | 3 | 1.º empatado |

En los tres escenarios ganados, el texto del modelo fue el más corto de los cinco generados. Advertencia metodológica: la muestra es de 9 votantes, los competidores están anonimizados y no se especifican los modelos, y la métrica es preferencia subjetiva, no calidad verificable.

## Requisitos de hardware

- Tamaño del repositorio: 20,2 GB en safetensors, con variantes cuantizadas a 8 bits (modelopt). No se ha verificado el recuento de parámetros, por lo que no es posible dar una estimación precisa de VRAM.
- Inferencia en bfloat16: el ejemplo de carga usa `dtype=torch.bfloat16`, por lo que se requiere una GPU con soporte bfloat16 (Ampere o posterior).
- El ejemplo de la model card asigna la torre de visión a CPU y el modelo de lenguaje a GPU (`device_map={"model.vision_tower": "cpu", "model.language_model": "cuda", "lm_head": "cuda"}`), lo que reduce el consumo de VRAM si no se necesita visión.
- GPU recomendadas: no disponibles. Por el tamaño del repositorio, un despliegue en bfloat16 probablemente requiera GPU de clase A100 80 GB o H100; con las variantes de 8 bits podría reducirse a GPU de 24-48 GB. Esta estimación no está verificada.
- Opciones de despliegue: transformers 5.27 o superior es requisito explícito, con la clase `Inkling2LoopForConditionalGeneration`. El repositorio incluye la etiqueta `endpoints_compatible`, lo que indica compatibilidad con Inference Endpoints de Hugging Face. No hay información sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento en la evaluacion del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Schift-Writer-Tuned | Finetune LoRA de Inkling-2-Mini, multimodal | no disponible | 16 de 54 votos | Apache 2.0 | Hugging Face, 0 descargas |
| Inkling-2-Mini (Thinking Machines Lab) | Modelo base multimodal | no disponible | 11 de 54 votos | no disponible | Hugging Face |
| Tercero A | no disponible (anonimizado) | no disponible | 12 de 54 votos | no disponible | no disponible |
| Tercero B | no disponible (anonimizado) | no disponible | 9 de 54 votos | no disponible | no disponible |
| Tercero C | no disponible (anonimizado) | no disponible | 6 de 54 votos | no disponible | no disponible |

El autor no revela la identidad de los modelos terceros, por lo que no es posible una comparativa técnica fiable. Tampoco se dispone de datos de parámetros ni de contexto del modelo base.

## Limitaciones y advertencias

- Idioma: el modelo está ajustado exclusivamente para coreano (etiqueta `ko`); su rendimiento en castellano o en otros idiomas no está evaluado.
- Dominio estrecho: el ajuste LoRA está orientado a textos publicitarios breves; puede degradar tareas generales de razonamiento, código o matemáticas respecto al modelo base.
- Evaluación débil: la única evidencia de calidad es una votación de 9 personas sobre 6 textos, sin benchmarks estandarizados ni evaluación por pares reproducibles.
- Riesgo de alucinación en copywriting: como cualquier modelo generativo, puede inventar características del producto; la propia model card recomienda instruirle para usar solo los hechos del briefing.
- Sesgos: no disponibles.
- Longitud de contexto: no disponible; no conviene asumir ventanas largas.
- Licencia: Apache 2.0, permite uso comercial con las obligaciones estándar de atribución y aviso de cambios.
- Madurez: repositorio con 0 descargas y 0 likes, creado y actualizado el mismo día (27 de diciembre de 2026); no validado en producción.
- Requisito de versión: transformers 5.27 o superior, lo que puede complicar la integración en entornos con versiones anteriores.
- Tamaño: 20,2 GB de repositorio, no apto para despliegue ligero sin cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/schift-io/Inkling-2-Mini-Schift-Writer-Tuned
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de comparación de textos y votos: https://huggingface.co/datasets/schift-io/Schift-Writer-Compare
- Imágenes de ejemplo en el repositorio: https://huggingface.co/schift-io/Inkling-2-Mini-Schift-Writer-Tuned/resolve/main/images/win-1-meeting-reply.png, https://huggingface.co/schift-io/Inkling-2-Mini-Schift-Writer-Tuned/resolve/main/images/win-2-app-and-desktop.png, https://huggingface.co/schift-io/Inkling-2-Mini-Schift-Writer-Tuned/resolve/main/images/win-3-recommend.png
