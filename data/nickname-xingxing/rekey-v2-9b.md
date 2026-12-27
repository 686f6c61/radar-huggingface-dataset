# nickname-xingxing/ReKey-v2-9B

## Resumen

ReKey-v2-9B es un adaptador LoRA de 9B parámetros sobre el modelo base Qwen/Qwen3.5-9B, développé par el autor nickname-xingxing como parte del trabajo "ReKey: Benchmarking and Learning Agentic Keyframe Reflection for Video Generation" (ICLR 2027). El modelo actúa como un agente de reflexión sobre keyframes: dado un prompt de vídeo, un plan de keyframes, el keyframe seleccionado previamente y un keyframe candidato, decide si el candidato requiere rectificación (`keep`, `local_edit` o `regenerate`) y redacta una instrucción de edición concreta.

El modelo resuelve el problema de la coherencia visual en pipelines de generación de vídeo multi-paso, donde los keyframes intermedios pueden desviarse del plan original. Es relevante ahora porque permite desplegar este agente de reflexión en una sola GPU (el adaptador ocupa 0.7 GB y se fusiona sobre un base de 9B), frente a la variante de 27B del mismo sistema, manteniendo una Accuracy del 86.22 % en ReKey-Bench. La arquitectura es la del transformer multimodal de Qwen3.5-9B con el adaptador LoRA añadido; la longitud de contexto y el número exacto de parámetros activos no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen/Qwen3.5-9B) con adaptador LoRA (r = 64, alpha = 128) |
| Parametros totales | 9B en el modelo base; el adaptador LoRA ocupa 0.7 GB en el repositorio |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones de Qwen3.5-9B) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 para el adaptador; el uso del modelo base se rige por la licencia de Qwen3.5 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; requiere descargar Qwen/Qwen3.5-9B por separado) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 y alpha 128 aplicado sobre Qwen/Qwen3.5-9B, un transformer multimodal de tipo vision-language. Al fusionar el adaptador con `merge_and_unload()` se reproducen exactamente los pesos evaluados: todos los tensores adaptados son idénticos. La inferencia se realiza con `AutoModelForImageTextToText` y `AutoProcessor` de transformers, con `max_pixels=602112` para el procesador de imagen.

El entrenamiento consistió en supervised fine-tuning de Qwen3.5-9B durante 400 pasos sobre trayectorias de reflexión generadas por el modelo QAE-OPSD de 27B. Se trata, por tanto, de un modelo destilado; el checkpoint QAE-OPSD de la misma escala (9B) del paper es ReKey-v1-9B. Los datos de entrenamiento, el número de tokens y si hubo RLHF o DPO no están disponibles en la información proporcionada. Como innovación destacable, el modelo incorpora un modo de razonamiento visual: emite un bloque `<visual_assessment>…</visual_assessment>` seguido de un objeto JSON con los campos `needs_rect`, `repair_type`, `reason` e `instruction`, que se debe parsear tras la etiqueta de cierre en lugar de aplicar `json.loads` a la respuesta completa.

## Capacidades

- Reflexión sobre keyframes: decide entre `keep`, `local_edit` o `regenerate` para un keyframe candidato dado un plan y el keyframe previo.
- Generación de instrucciones de edición concretas en el campo `instruction` del JSON de salida.
- Evaluación visual multimodal: procesa imágenes del keyframe previo y del candidato antes del texto.
- Razonamiento estructurado en dos fases: bloque de evaluación visual y objeto JSON posterior.
- Soporte de modo thinking desactivable mediante `enable_thinking=False` en `apply_chat_template` (etiquetas think).
- Decodificación greedy con `max_new_tokens=2048` y `eos_token_id=[248046, 248044]` en la evaluación del autor.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling y function calling: no disponibles en la información proporcionada.

## Casos de uso

- Pipeline de generación de vídeo multi-paso: el modelo se inserta entre la generación de cada keyframe y la síntesis del vídeo para decidir si el keyframe candidato es válido o requiere edición, mejorando la coherencia secuencial (S_imp^V de 0.6349 frente a 0.4581 de los keyframes originales).
- Control de calidad automático de keyframes: en producción, filtra keyframes defectuosos antes de alimentar el generador de vídeo (MiniMax H3 en la evaluación del autor), reduciendo regeneraciones costosas.
- Edición localizada de keyframes: cuando la decisión es `local_edit`, la instrucción generada se envía a un editor de imagen (Qwen-Image-2.1 + PE en la evaluación) para corregir solo la región afectada.
- Agente de planificación de storyboards: dado un guion y un plan de keyframes, valida cada paso y propone correcciones antes de renderizar el vídeo final.
- Evaluación comparativa de generadores de vídeo: el modelo actúa como juez de coherencia de keyframes en benchmarks internos de calidad, con 784 tareas de keyframe y 400 casos de vídeo secuencial en ReKey-Bench.
- Despliegue en una sola GPU: al ser un LoRA de 9B, puede ejecutarse en entornos con recursos limitados para prototipado o investigación reproducida del paper.
- Sistema de feedback iterativo para creadores: el modelo explica en el campo `reason` por qué un keyframe necesita rectificación, lo que permite generar informes de corrección automáticos.

## Benchmarks y rendimiento

Resultados en ReKey-Bench (784 tareas de keyframe y 400 casos de vídeo secuencial; edición con Qwen-Image-2.1 + PE, generación de vídeo con MiniMax H3, evaluación automática con Qwen3.8-27B):

| Modelo | Acc. (%) | F1 (%) | S_rect^I | S_imp^V |
|---|---:|---:|---:|---:|
| Keyframes originales | — | — | — | 0.4581 |
| Qwen3.5-9B | 78.32 | 62.56 | 0.3038 | 0.5331 |
| Qwen3.5-27B | 80.48 | 65.62 | 0.4373 | 0.5749 |
| **ReKey-v2-9B** | **86.22** | **76.32** | **0.5610** | **0.6349** |
| ReKey-v2-27B | 87.88 | 80.81 | 0.5958 | 0.6496 |

Nota del autor: estas cifras usan un editor y un evaluador distintos de los de la Tabla 1 del paper, por lo que no deben compararse directamente con ella.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0.7 GB; el modelo base Qwen3.5-9B en bfloat16 requiere aproximadamente 18 GB de VRAM, aunque no se especifica en la información disponible.
- GPU recomendadas: no disponible en la información proporcionada; el autor indica que el tamaño de 9B está pensado para una sola GPU.
- Cabe en GPU consumer (por ejemplo, RTX 4090 de 24 GB) en bfloat16 según el tamaño del base, pero no se confirma en la información disponible.
- Opciones de despliegue: transformers==5.5.4 con peft==0.19.1 (configuración probada); vLLM, llama.cpp, Ollama o TGI no están documentadas en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño | Licencia | Acc. (%) | F1 (%) | S_rect^I | S_imp^V |
|---|---|---|---:|---:|---:|---:|
| Qwen3.5-9B (base) | 9B | licencia Qwen3.5 | 78.32 | 62.56 | 0.3038 | 0.5331 |
| ReKey-v2-9B | 9B + LoRA | Apache 2.0 (adaptador) | 86.22 | 76.32 | 0.5610 | 0.6349 |
| ReKey-v2-27B | 27B + LoRA | Apache 2.0 (adaptador) | 87.88 | 80.81 | 0.5958 | 0.6496 |
| ReKey-v1-9B (QAE-OPSD) | 9B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a los modelos de la familia ReKey y su base, ya que no se dispone de otros modelos comparables en la misma tarea de reflexión de keyframes. ReKey-v2-9B supera al base Qwen3.5-9B en Accuracy (+7,9 puntos) y F1 (+13,76 puntos) y se acerca a ReKey-v2-27B (86.22 frente a 87.88 de Accuracy) con un tercio de los parámetros.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere descargar Qwen/Qwen3.5-9B y fusionar el adaptador con `merge_and_unload()`.
- El parseo de la respuesta exige extraer el JSON tras la etiqueta de cierre de `visual_assessment`, no aplicar `json.loads` a toda la salida.
- Sesgos conocidos: no disponibles en la información proporcionada; al ser un destilado de un modelo de 27B, puede heredar los sesgos del base Qwen3.5-9B.
- Riesgo de alucinación no cuantificado en la información proporcionada; las decisiones `keep`/`local_edit`/`regenerate` pueden ser incorrectas en keyframes ambiguos.
- Limitaciones de idioma y contexto: no disponibles en la información proporcionada.
- Licencia: el adaptador es Apache 2.0, pero el uso del base Qwen3.5-9B está sujeto a la licencia de Qwen3.5, que puede imponer restricciones adicionales para uso comercial.
- Los resultados de ReKey-Bench no son comparables directamente con la Tabla 1 del paper por usar editor y evaluador distintos.
- El modelo está orientado específicamente a la tarea de reflexión sobre keyframes y no está diseñado para generación de texto general.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha; el mantenimiento y soporte comunitario son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/nickname-xingxing/ReKey-v2-9B
- Página del proyecto: https://lxh118.github.io/ReKey/
- Benchmark: https://huggingface.co/datasets/nickname-xingxing/ReKey-Bench
- Modelo mayor: https://huggingface.co/nickname-xingxing/ReKey-v2-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Checkpoint v1 de 9B: https://huggingface.co/nickname-xingxing/ReKey-v1-9B
