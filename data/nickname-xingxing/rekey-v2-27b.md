# nickname-xingxing/ReKey-v2-27B

## Resumen

ReKey-v2-27B es un adaptador LoRA de tipo PEFT publicado por el usuario nickname-xingxing, asociado al artículo «ReKey: Benchmarking and Learning Agentic Keyframe Reflection for Video Generation» (ICLR 2027, arXiv:2612.45908). No es un modelo de pesos completos: es un adaptador que se fusiona sobre el modelo base Qwen/Qwen3.5-27B, un modelo vision-language de 27.000 millones de parámetros.

El modelo resuelve una tarea muy concreta dentro de pipelines de generación de vídeo: actuar como agente de reflexión sobre fotogramas clave. Dado un prompt de vídeo, un plan de keyframes, el keyframe seleccionado previamente y un keyframe candidato, el modelo decide si el candidato necesita rectificación (`keep`, `local_edit` o `regenerate`) y redacta una instrucción de edición concreta en formato JSON.

Su relevancia es metodológica: acompaña a un benchmark específico (ReKey-Bench, con 784 tareas de keyframe y 400 casos de vídeo secuencial) y demuestra que un ajuste LoRA de rango 128 sobre un VLM de 27B mejora de forma sustancial la precisión de decisión frente al modelo base sin ajustar (87,88 % frente a 80,48 % de exactitud).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA (r = 128, alpha = 256, float32) sobre un modelo vision-language Qwen/Qwen3.5-27B; la arquitectura interna del base no se detalla en la información disponible |
| Parametros totales | 27B en el modelo base; tamaño del adaptador no disponible (repo de 7,5 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 para el adaptador; el uso del modelo base se rige por la licencia de Qwen3.5 |
| Formato de pesos | safetensors (adaptador PEFT; requiere fusionar sobre el base) |

## Arquitectura y entrenamiento

El repositorio contiene un único adaptador LoRA con rango 128, alpha 256 y precisión float32, entrenado sobre Qwen/Qwen3.5-27B. La fusión del adaptador con el modelo base reproduce exactamente los pesos evaluados como ReKey-v2-27B, sin aproximación. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica principal no está en la arquitectura del modelo, sino en la formulación de la tarea: el entrenamiento convierte a un VLM en un agente de reflexión sobre keyframes, con una salida estructurada que incluye un bloque de evaluación visual y un objeto JSON con los campos `needs_rect`, `repair_type`, `reason` e `instruction`. La inferencia de referencia usa decodificación greedy, `max_new_tokens=2048` y `enable_thinking=False` en la plantilla de chat.

## Capacidades

- Evaluación de keyframes candidatos frente a un plan de vídeo y un keyframe previo, con decisión entre `keep`, `local_edit` y `regenerate`.
- Generación de instrucciones de edición concretas en formato JSON estructurado.
- Razonamiento visual multimodal: recibe imágenes (keyframe previo y candidato) antes del texto del prompt.
- Capacidad de agente en un bucle de refinamiento iterativo de keyframes (multi-step reasoning dentro del pipeline de generación de vídeo).
- Salida con bloque de evaluación visual delimitado por etiquetas `visual_assessment` seguido de JSON.
- No se documentan capacidades de tool calling ni de generación de vídeo directa: el modelo decide y describe ediciones, no sintetiza vídeo.

## Casos de uso

- Control de calidad en pipelines de generación de vídeo: integrado entre el generador de keyframes (por ejemplo Qwen-Image-2.1 + PE) y el generador de vídeo (MiniMax H3 en la evaluación del autor), el modelo filtra keyframes defectuosos antes de gastar cómputo en la generación completa.
- Edición iterativa de keyframes: en un bucle de refinamiento, el modelo propone instrucciones de edición local (`local_edit`) o regeneración completa (`regenerate`) según el tipo de defecto detectado.
- Evaluación automática de consistencia temporal: comparando el keyframe candidato con el anterior, el modelo detecta inconsistencias de personaje, estilo o composición a lo largo de una secuencia de vídeo.
- Investigación en agentes multimodales: sirve como punto de partida reproducible para estudiar reflexión agéntica sobre representaciones visuales intermedias, con benchmark y prompts públicos (784 tareas en `tasks_784.jsonl`).
- Anotación asistida de datasets de vídeo: el JSON de salida (`needs_rect`, `repair_type`, `reason`, `instruction`) se puede volcar directamente a una base de datos de control de calidad.
- Prototipado de sistemas de dirección de arte automatizada: dado un plan de keyframes y un candidato, el modelo genera instrucciones de edición reutilizables por un editor de imágenes.
- Despliegue en servidor con vLLM: fusionando el adaptador una vez y sirviendo el directorio fusionado, se puede exponer como servicio HTTP para equipos de producción de vídeo.

## Benchmarks y rendimiento

Resultados en ReKey-Bench (784 tareas de keyframe y 400 casos de vídeo secuencial; edición con Qwen-Image-2.1 + PE, generación con MiniMax H3, evaluación automática con Qwen3.8-27B):

| Modelo | Acc. (%) | F1 (%) | S_rect^I | S_imp^V |
|---|---:|---:|---:|---:|
| Original keyframes | — | — | — | 0,4581 |
| Qwen3.5-9B | 78,32 | 62,56 | 0,3038 | 0,5331 |
| Qwen3.5-27B | 80,48 | 65,62 | 0,4373 | 0,5749 |
| ReKey-v2-9B | 86,22 | 76,32 | 0,5610 | 0,6349 |
| ReKey-v2-27B | 87,88 | 80,81 | 0,5958 | 0,6496 |

El autor advierte de que estas cifras usan un editor y un evaluador distintos de los de la Tabla 1 del artículo, por lo que no deben compararse directamente con ella. Los checkpoints del artículo se publican como ReKey-v1-9B y ReKey-v1-27B.

## Requisitos de hardware

- El adaptador pesa 7,5 GB en el repositorio, pero la inferencia requiere cargar el modelo base Qwen/Qwen3.5-27B en bfloat16: aproximadamente 54 GB de VRAM solo para los pesos, más overhead de activaciones y del procesador de imágenes.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para inferencia en precisión completa; configuraciones multi-GPU con `device_map="auto"` para GPUs de menor memoria.
- No cabe en GPUs de consumo (RTX 4090 de 24 GB) sin cuantización del modelo base; no se documentan recetas de cuantización para este adaptador.
- Opciones de despliegue: `transformers==5.5.4` + `peft==0.19.1` para uso directo; para vLLM, fusionar el adaptador con `merge_and_unload()`, guardar con `save_pretrained()` y servir el directorio fusionado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Acc. ReKey-Bench (%) | F1 (%) | Licencia |
|---|---|---|---|---|---|
| ReKey-v2-27B | 27B (base) + LoRA | No disponible | 87,88 | 80,81 | Apache 2.0 (adaptador) |
| ReKey-v2-9B | 9B (base) + LoRA | No disponible | 86,22 | 76,32 | No disponible |
| Qwen3.5-27B (base) | 27B | No disponible | 80,48 | 65,62 | Licencia Qwen3.5 |
| Qwen3.5-9B (base) | 9B | No disponible | 78,32 | 62,56 | Licencia Qwen3.5 |

La comparativa se limita a la familia Qwen3.5 y a las variantes ReKey, ya que no se han publicado resultados de otros modelos en la información disponible.

## Limitaciones y advertencias

- El adaptador no es autónomo: requiere descargar y fusionar Qwen/Qwen3.5-27B, con los requisitos de VRAM asociados.
- La salida no es JSON puro: incluye un bloque `visual_assessment` antes del objeto JSON; hay que parsear tras la etiqueta de cierre y no aplicar `json.loads` a la respuesta completa.
- El modelo está especializado en una única tarea (reflexión sobre keyframes); no se documentan capacidades generales de generación de texto, código o matemáticas.
- Los resultados de ReKey-Bench no son comparables con la Tabla 1 del artículo por usar editor y evaluador distintos.
- Riesgo de alucinación en las instrucciones de edición: no se documentan mecanismos de verificación de que la instrucción generada sea ejecutable por el editor.
- Idiomas soportados no disponibles; no se garantiza el comportamiento multilingüe.
- Restricciones de licencia: el adaptador es Apache 2.0, pero el uso del modelo base queda sujeto a la licencia de Qwen3.5, que debe revisarse antes de uso comercial.
- El repositorio tiene 10 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/nickname-xingxing/ReKey-v2-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Modelo menor: https://huggingface.co/nickname-xingxing/ReKey-v2-9B
- Checkpoint v1 (9B): https://huggingface.co/nickname-xingxing/ReKey-v1-9B
- Checkpoint v1 (27B): https://huggingface.co/nickname-xingxing/ReKey-v1-27B
- Benchmark: https://huggingface.co/datasets/nickname-xingxing/ReKey-Bench
- Paper: https://arxiv.org/abs/2612.45908
- Página del proyecto: https://lxh118.github.io/ReKey/
