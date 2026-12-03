# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step783

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step783 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre Qwen/Qwen3.5-4B-Base, desarrollado por el grupo thkim0305-SNU. El modelo se entrena sobre trayectorias de seguridad destiladas de un profesor mayor (Qwen/Qwen3.8-27B) con el objetivo de alinear el comportamiento del modelo base en materia de seguridad, incluyendo rechazo de peticiones dañinas y manejo de contenido sensible. El checkpoint corresponde al paso 783 de 964 actualizaciones del optimizador (1,62 de 2 epocas), por lo que se trata de una instantanea en curso y no de un modelo final.

La arquitectura es la nativa de Qwen3.5: un transformer multimodal `Qwen3_5ForConditionalGeneration` con 4.659.865.088 parametros totales en bf16. Solo se ha entrenado el modelo de lenguaje; la torre de vision y la cabeza MTP conservan los pesos originales del base, de modo que el checkpoint se carga exactamente igual que el modelo base. El contexto de entrenamiento es de 32.768 tokens y el objetivo declarado es la seguridad conversacional junto con capacidades de razonamiento, respuesta final y tool calling.

Su relevancia es doble: por un lado, documenta una receta reproducible de SFT de seguridad con destilacion desde un profesor de 27B sobre un alumno de 4B; por otro, al ser un checkpoint intermedio con licencia Apache 2.0 y formato transformers estandar, resulta util para estudiar la evolucion del alineamiento de seguridad a lo largo del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (`Qwen3_5ForConditionalGeneration`), con torre de vision y cabeza MTP |
| Parametros totales | 4.659.865.088 (4,66B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), libreria transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (snapshot `1001bb4d826a`) y conserva su arquitectura completa: transformer multimodal con torre de vision y cabeza MTP (multi-token prediction). El entrenamiento es SFT de parametros completos sobre trayectorias generadas por un profesor, con perdida calculada sobre el razonamiento, la respuesta final y las llamadas a herramientas. La torre de vision y la cabeza MTP no se entrenan; solo se actualiza el modelo de lenguaje, y las proyecciones GDN se re-fusionan durante la exportacion a Hugging Face.

La receta tecnica usa Slime + Megatron-LM con computo bf16 y estado del optimizador en fp32. Se entrenan 2 epocas sobre 61.625 trayectorias procedentes de 15.454 prompts, con 482 actualizaciones de 128 secuencias por epoca. El learning rate pico es 1e-05 con calentamiento lineal del 10% y decaimiento coseno hasta 2e-06; Adam con betas [0,9, 0,95], eps 1e-08, weight decay 0,1 y recorte de gradiente 1,0. Las trayectorias que superan los 32.768 tokens se excluyen completas, nunca se truncan. El conjunto de datos "mixture-8" combina diez fuentes (star1_gp3, star_benign_v2, codesafetybench, magicoder, difficult_advice, wildjailbreak_benign, star41k_new, gapfill_benign, gapfill_harmful y values_as_knowledge), con entre 3.598 y 9.723 trayectorias por fuente. El profesor es Qwen/Qwen3.8-27B (snapshot `1d4bf0f2ff60`), del que se muestrean cuatro respuestas por prompt y se conservan todas las validas.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat nativa del base y modo thinking activable.
- Razonamiento explicito: el entrenamiento incluye perdida sobre los pasos de razonamiento, no solo sobre la respuesta final.
- Tool calling / function calling: la perdida cubre explicitamente las llamadas a herramientas.
- Comportamiento de seguridad alineado: rechazo y manejo de peticiones dañinas segun las trayectorias de seguridad del conjunto mixture-8.
- Generacion de codigo: el dataset incluye magicoder y codesafetybench, por lo que el modelo conserva y refuerza capacidades de programacion.
- Capacidades multimodales heredadas del base (torre de vision intacta), aunque no fueron entrenadas en este SFT.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineamiento de seguridad: comparar este checkpoint intermedio (paso 783) con los checkpoints anteriores y posteriores de la misma ejecucion para estudiar como evoluciona la tasa de rechazo y la utilidad a lo largo del SFT.
- Filtrado y moderacion de contenido: usar el modelo como clasificador generativo de peticiones dañinas en un pipeline previo a un LLM mayor, aprovechando su entrenamiento en gapfill_harmful y wildjailbreak_benign.
- Generacion de codigo seguro: integrar el modelo en un asistente de programacion que, gracias al entrenamiento con codesafetybench y magicoder, detecte y evite patrones inseguros en el codigo sugerido.
- Agentes con tool calling: desplegar el modelo como agente ligero que emite llamadas a funciones estructuradas en flujos multi-paso, dado que la perdida de SFT incluye las llamadas a herramientas.
- Destilacion de seguridad sobre modelos pequenos: reutilizar la receta (profesor de 27B, alumno de 4B, mixture-8) para producir variantes de seguridad en entornos con GPU limitadas.
- Evaluacion de robustez conversacional: someter el modelo a ataques de jailbreak multi-turno para medir la resistencia del alineamiento en un checkpoint aun en entrenamiento.
- Prototipado de asistentes con contexto largo: aprovechar la ventana de 32.768 tokens para conversaciones o documentos extensos en tareas de bajo riesgo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos; con cache KV y activaciones, entre 12 y 16 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 5 a 6 GB; en 4 bits, alrededor de 3 a 4 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: H100 80GB o A100 80GB para entrenamiento o inferencia en bf16 con contexto completo; RTX 4090 (24 GB) suficiente para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 (24 GB) y, con cuantizacion, en GPUs de 8 a 12 GB.
- Opciones de despliegue: transformers (ruta oficial documentada), vLLM y TGI para servir en produccion; llama.cpp y Ollama solo si se generan cuantizaciones GGUF, que no estan publicadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8 (este) | 4,66B | 32.768 | Apache 2.0 | Checkpoint intermedio de SFT de seguridad |
| Qwen/Qwen3.5-4B-Base | 4,66B | no disponible en esta ficha | Apache 2.0 | Modelo base sin alineamiento de seguridad |
| Qwen/Qwen3.8-27B (profesor) | 27B (aproximado) | no disponible en esta ficha | no disponible en esta ficha | Profesor usado para destilar trayectorias |
| Alternativas de seguridad de ~4B | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 783 de 964, 1,62 de 2 epocas): el entrenamiento sigue en curso y el comportamiento puede ser inestable o incompleto.
- Solo se ha entrenado el modelo de lenguaje; la torre de vision y la cabeza MTP conservan los pesos del base, por lo que las capacidades multimodales no estan alineadas con el SFT de seguridad.
- Riesgo de alucinacion inherente a un modelo de 4,66B; no se han publicado evaluaciones de fidelidad.
- Idiomas soportados no documentados; el comportamiento multilingue no esta garantizado.
- La alineamiento de seguridad se ha aprendido por imitacion de trayectorias de un profesor, no por RLHF; puede presentar lagunas ante ataques no representados en mixture-8.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar la licencia del modelo base enlazada por el autor.
- El contexto de entrenamiento es de 32.768 tokens; no se ha validado el rendimiento mas alla de esa longitud.
- El nombre del checkpoint incluye hiperparametros (lr1e-5, step783) que deben tenerse en cuenta al reproducir o comparar resultados.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step783
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Profesor (referenciado en la model card): Qwen/Qwen3.8-27B
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
