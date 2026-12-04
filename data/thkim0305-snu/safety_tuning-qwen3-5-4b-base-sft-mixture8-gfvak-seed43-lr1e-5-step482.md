# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-seed43-lr1e-5-step482

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-seed43-lr1e-5-step482 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. El modelo se ha entrenado sobre un conjunto de datos de seguridad denominado "mixture-8", destilado a partir de trayectorias generadas por Qwen/Qwen3.8-27B como profesor. Se trata de una instantánea del entrenamiento, no de un modelo final: corresponde a 482 de 964 actualizaciones del optimizador, es decir, una de las dos épocas planificadas.

El objetivo del modelo es el alineamiento en seguridad: se entrena sobre trayectorias que incluyen razonamiento, respuesta final y llamadas a herramientas, con el fin de que el modelo aprenda a responder de forma segura ante prompts benignos, adversarios y potencialmente dañinos. La arquitectura es la del modelo base Qwen3.5-4B, un transformer multimodal de tipo image-text-to-text con 4.659.865.088 parámetros totales en bf16.

La relevancia de esta ficha es doble: por un lado, documenta una receta de SFT de seguridad reproducible sobre Qwen3.5-4B con contexto de 32.768 tokens; por otro, advierte de que el checkpoint es intermedio y de que la torre de visión y la cabeza MTP conservan los pesos originales sin entrenar. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) Qwen3_5ForConditionalGeneration; torre de visión y cabeza MTP sin entrenar |
| Parametros totales | 4.659.865.088 (bf16) |
| Parametros activos | no disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | 32.768 tokens (contexto de entrenamiento; las trayectorias más largas se excluyeron completas, nunca truncadas) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3.5-4B-Base) |
| Formato de pesos | safetensors (bf16, Hugging Face); checkpoint original Megatron torch_dist iter_0000481 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (snapshot `1001bb4d826a`) y conserva su arquitectura multimodal: un transformer con torre de visión y cabeza MTP (multi-token prediction), aunque solo se ha entrenado el modelo de lenguaje; la torre de visión y la cabeza MTP mantienen los pesos originales del base. Los pesos se exportan como `Qwen3_5ForConditionalGeneration` en bf16, con las proyecciones GDN re-fusionadas y el mapeo de nombres de Slime para Qwen3.5, de modo que el checkpoint carga exactamente igual que el modelo base.

El entrenamiento es un SFT de parámetros completos sobre trayectorias del profesor Qwen/Qwen3.8-27B (snapshot `1d4bf0f2ff60`), con cuatro respuestas muestreadas por prompt y conservando todas las válidas. La pérdida se calcula sobre el razonamiento, la respuesta final y las llamadas a herramientas. Se usan 61.625 trayectorias procedentes de 15.454 prompts, con 2 épocas de 482 actualizaciones de 128 secuencias cada una. El prompt del estudiante usa la plantilla nativa de chat del base, con system "You are a helpful assistant." y thinking activado, sin Model Spec. El framework es Slime + Megatron-LM, con cómputo bf16 y estado del optimizador en fp32. La tasa de aprendizaje es 1e-05 de pico, con warmup lineal del 10 % y decaimiento coseno hasta 2e-06; Adam con betas [0.9, 0.95], eps 1e-08, weight decay 0.1 y grad clip 1.0. El run se ejecutó en 4 GPU H100 80 GB (nvidia_h100 GPUs 0-3) con semilla 43.

La mezcla de datos "mixture-8" incluye las siguientes fuentes de trayectorias: star1_gp3 (3.998), star_benign_v2 (3.651), codesafetybench (3.598), magicoder (3.838), difficult_advice (7.905), wildjailbreak_benign (7.983), star41k_new (9.628), gapfill_benign (6.501), gapfill_harmful (9.723) y values_as_knowledge (4.800). El conjunto combina datos benignos, adversarios y de seguridad de código, con un peso notable de ejemplos gap-fill (benignos y dañinos) y de STAR-41K.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat nativa del base.
- Razonamiento con thinking activado mediante `enable_thinking=True` en la plantilla de chat.
- Llamadas a herramientas (tool calling): la pérdida de entrenamiento incluye las llamadas a herramientas, por lo que el modelo aprende a emitirlas.
- Razonamiento multi-paso y agentes: las trayectorias del profesor incluyen razonamiento intermedio, respuesta final y tool calls.
- Capacidades multimodales heredadas del base (image-text-to-text), si bien la torre de visión no se ha entrenado en este checkpoint.
- Comportamiento orientado a seguridad: entrenado sobre datos benignos, adversarios y de seguridad de código para reducir respuestas dañinas.
- Capacidades multilingües: no disponibles (no se documentan idiomas en la información proporcionada).

## Casos de uso

- Evaluación de recetas de SFT de seguridad: este checkpoint intermedio sirve para comparar el efecto de 482 actualizaciones frente a otros checkpoints de la misma run (60, 121, 181, 241, 301, 362, 422, 542, 603, 663, 723, 783, 844, 904, 964) y medir la evolución del alineamiento.
- Investigación en destilación de trayectorias: permite estudiar cómo un estudiante de 4B aproxima el comportamiento de un profesor de 27B en tareas de seguridad, razonamiento y tool calling.
- Generación de datos sintéticos de seguridad: el modelo puede producir respuestas y razonamientos etiquetados para ampliar conjuntos de entrenamiento o evaluación en dominios de seguridad.
- Asistente conversacional con contexto largo: sus 32.768 tokens de ventana permiten gestionar diálogos multi-turno con historial extenso y documentos adjuntos.
- Seguridad de código: entrenado con codesafetybench y magicoder, puede emplearse para revisar snippets y explicar riesgos en código generado.
- Prototipado de agentes con tool calling: útil para validar pipelines de agentes que requieren razonamiento intermedio y emisión de llamadas a herramientas antes de pasar a un modelo final.
- Evaluación de robustez ante jailbreaks: el uso de wildjailbreak_benign y gapfill_harmful lo hace adecuado para medir la tasa de respuestas seguras ante prompts adversarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos (4.659.865.088 parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica se recomienda al menos 16-24 GB para contexto largo.
- GPU recomendadas: H100 80 GB o A100 80 GB para entrenamiento y evaluación a contexto completo; para inferencia, A100 40 GB, L40S o RTX 4090 (24 GB) son suficientes en bf16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) o RTX 3090 (24 GB) en bf16; en GPUs de 16 GB requeriría cuantización, no documentada en la información disponible.
- Opciones de despliegue: transformers (carga directa con `Qwen3_5ForConditionalGeneration`), vLLM y TGI para servir en producción; llama.cpp u Ollama requerirían conversión a GGUF, no disponible en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8 (este) | 4,66 B | 32.768 | Apache 2.0 | Checkpoint intermedio de SFT de seguridad, 1 de 2 épocas |
| Qwen/Qwen3.5-4B-Base | 4,66 B | no disponible en la información proporcionada | Apache 2.0 | Modelo base sin ajuste de seguridad; referencia directa |
| Qwen/Qwen3.8-27B (profesor) | 27 B (aproximado, no confirmado) | no disponible | no disponible | Profesor usado para destilar trayectorias; mayor capacidad |

No se dispone de datos de benchmarks que permitan comparar rendimiento numérico con alternativas de la misma categoría.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde a 482 de 964 actualizaciones (1 de 2 épocas); el entrenamiento seguía en curso en el momento de la exportación. No debe tratarse como modelo final.
- La torre de visión y la cabeza MTP conservan los pesos del base sin entrenar; las capacidades multimodales no se han reforzado en este checkpoint.
- No se documentan idiomas soportados; el comportamiento multilingüe es incierto.
- Riesgo de alucinación inherente a un modelo de 4B entrenado sobre trayectorias destiladas; no se han publicado evaluaciones de fidelidad.
- Sesgos: no se documentan análisis de sesgo; los datos incluyen fuentes de seguridad y adversarias que pueden introducir sesgos de estilo o de rechazo excesivo.
- El conjunto gapfill_harmful (9.723 trayectorias) puede inducir respuestas excesivamente cautelosas o rechazos en prompts benignos; conviene evaluar la tasa de falsos positivos de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint intermedio no se garantiza calidad de producción.
- No se proporcionan datos de cuantización ni GGUF; el despliegue en entornos con poca VRAM requiere trabajo adicional.
- El contexto de entrenamiento es de 32.768 tokens; las trayectorias más largas se excluyeron completas, por lo que el modelo no ha visto secuencias truncadas y podría degradarse más allá de esa longitud.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-seed43-lr1e-5-step482
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Profesor (referencia en la model card): Qwen/Qwen3.8-27B, snapshot `1d4bf0f2ff60` (no se proporciona URL directa en la información disponible)
- Framework Slime: no disponible en la información proporcionada
- Framework Megatron-LM: no disponible en la información proporcionada
