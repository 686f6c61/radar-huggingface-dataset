# nickname-xingxing/ReKey-v2-9B

## Resumen

ReKey-v2-9B es un adaptador LoRA publicado por el usuario nickname-xingxing que convierte el modelo multimodal Qwen/Qwen3.5-9B en un agente de reflexión de keyframes para generación de vídeo. Forma parte del trabajo "ReKey: Benchmarking and Learning Agentic Keyframe Reflection for Video Generation" (ICLR 2027), cuyo objetivo es decidir, dada una instrucción de vídeo, un plan de keyframes, el keyframe previamente seleccionado y un keyframe candidato, si este último debe mantenerse, editarse localmente o regenerarse, emitiendo además una instrucción de edición concreta.

El adaptador tiene rango 64 y alpha 128, ocupa 0,7 GB en el repositorio y se aplica sobre el modelo base de 9B parámetros, que debe descargarse por separado. Se trata de un modelo destilado: se entrenó durante 400 pasos de supervisión fina sobre trayectorias de reflexión generadas por el modelo QAE-OPSD de 27B. La relevancia actual radica en que propone un enfoque agéntico para el control de calidad de keyframes en pipelines de generación de vídeo, con un coste de inferencia apto para una única GPU.

La ficha se basa únicamente en la información pública disponible en el repositorio de Hugging Face y en la model card; los datos no presentes se marcan como no disponibles.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r = 64, alpha = 128) sobre el modelo multimodal Qwen/Qwen3.5-9B; arquitectura del base no detallada en la información disponible |
| Parametros totales | 9B en el modelo base (adaptador LoRA de 0,7 GB en el repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card no especifica cuantizaciones probadas; el ejemplo de uso emplea bfloat16) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 para el adaptador; el uso del modelo base se rige por la licencia de Qwen3.5 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 y alpha 128 entrenado sobre Qwen/Qwen3.5-9B, un modelo vision-language de la familia Qwen3.5. El adaptador se aplica con PEFT y se fusiona con `merge_and_unload()`; según la model card, al aplicarlo sobre el base se reproducen exactamente los pesos evaluados (todos los tensores adaptados son idénticos). El repositorio declara compatibilidad con `transformers==5.5.4` y `peft==0.19.1`, y el ejemplo de uso carga el modelo con `AutoModelForImageTextToText` en bfloat16.

El entrenamiento consistió en supervisión fina (SFT) de Qwen3.5-9B durante 400 pasos sobre trayectorias de reflexión generadas por el modelo QAE-OPSD de 27B, es decir, es un modelo destilado de un modelo mayor del mismo proyecto. La tarea aprendida es de reflexión agéntica sobre keyframes: el modelo recibe imágenes (el keyframe candidato y, en keyframes posteriores, también el keyframe previo) junto con el prompt de vídeo y el plan de keyframes, y produce una evaluación visual seguida de una decisión estructurada. No se detallan en la información disponible la composición del dataset de entrenamiento, el número de tokens ni si se usaron técnicas de RLHF o DPO.

## Capacidades

- Reflexión sobre keyframes: decide entre `keep`, `local_edit` o `regenerate` para un keyframe candidato dado un plan de keyframes y un prompt de vídeo.
- Generación de instrucciones de edición concretas cuando el keyframe requiere rectificación.
- Salida estructurada: un bloque `<visual_assessment>…</visual_assessment>` seguido de un objeto JSON con los campos `needs_rect`, `repair_type`, `reason` e `instruction`.
- Comprensión multimodal: procesa imágenes (keyframe candidato y keyframe previo) junto con texto, con las imágenes colocadas antes del texto en el mensaje de usuario.
- Modo de razonamiento desactivado en la evaluación (`enable_thinking=False` en `apply_chat_template`); la model card no documenta el comportamiento con el modo de pensamiento activado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades de agente multi-paso: el modelo actúa como un paso de reflexión dentro de un pipeline agéntico de generación de vídeo; no se documenta planificación multi-paso autónoma.

## Casos de uso

- Control de calidad en pipelines de generación de vídeo: el modelo se inserta entre el generador de keyframes (por ejemplo, Qwen-Image-2.1 + PE en la evaluación del paper) y el generador de vídeo (MiniMax H3 en la evaluación), y decide si cada keyframe candidato es aceptable o necesita corrección antes de continuar.
- Edición local de keyframes: cuando el modelo emite `local_edit`, su campo `instruction` proporciona la instrucción concreta que se pasa a un editor de imágenes, evitando regenerar el keyframe completo.
- Regeneración selectiva: cuando emite `regenerate`, el pipeline puede volver a muestrear el keyframe en lugar de propagar un error a los fotogramas siguientes del vídeo.
- Evaluación automática de keyframes intermedios: con el keyframe previo y el candidato como entrada, el modelo puede usarse para puntuar coherencia temporal entre keyframes consecutivos en un flujo de producción.
- Investigación en agentes multimodales: el adaptador sirve como punto de partida para experimentos de reflexión agéntica sobre imágenes, con un coste de inferencia de un modelo de 9B en una sola GPU.
- Reproducción de resultados del benchmark ReKey-Bench: la model card incluye los prompts exactos de las 784 tareas (`tasks_784.jsonl`, campo `prompt_text`) y los ajustes de inferencia (decodificación greedy, `max_new_tokens=2048`, `eos_token_id=[248046, 248044]`), lo que permite reproducir la evaluación.
- Destilación y ajuste posterior: al ser un adaptador LoRA pequeño (0,7 GB), es viable reentrenarlo o combinarlo con otros adaptadores sobre el mismo base para tareas relacionadas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre ReKey-Bench (784 tareas de keyframe y 400 casos de vídeo secuencial; edición con Qwen-Image-2.1 + PE, generación de vídeo con MiniMax H3, evaluación automática con Qwen3.8-27B):

| Modelo | Acc. (%) | F1 (%) | S_rect^I | S_imp^V |
|---|---:|---:|---:|---:|
| Keyframes originales | — | — | — | 0.4581 |
| Qwen3.5-9B | 78.32 | 62.56 | 0.3038 | 0.5331 |
| Qwen3.5-27B | 80.48 | 65.62 | 0.4373 | 0.5749 |
| ReKey-v2-9B | 86.22 | 76.32 | 0.5610 | 0.6349 |
| ReKey-v2-27B | 87.88 | 80.81 | 0.5958 | 0.6496 |

La model card advierte de que estas cifras usan un editor y un evaluador distintos de los de la Tabla 1 del paper, por lo que ambas tablas no deben compararse directamente. No se han publicado en la información disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) para este adaptador.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo base es de 9B parámetros y la model card indica que está dimensionado para una única GPU. En bfloat16, un modelo de 9B requiere aproximadamente 18 GB solo para pesos, más activaciones y memoria del procesador de visión.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, el modelo en bfloat16 encaja en GPUs de 24 GB o superiores (por ejemplo, RTX 4090, A100 40 GB, H100); en cuantizaciones de 8 o 4 bits podría caber en GPUs consumer de 16 GB o menos, aunque la model card no documenta cuantizaciones probadas.
- Cabe en GPU consumer: no confirmado en la información disponible; depende de la cuantización y de la longitud de contexto.
- Opciones de despliegue: la model card solo documenta `transformers` (5.5.4) con `peft` (0.19.1) y `AutoModelForImageTextToText`, con `device_map="auto"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Acc. ReKey-Bench (%) | F1 (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ReKey-v2-9B | 9B (base) + LoRA | No disponible | 86.22 | 76.32 | Apache 2.0 (adaptador) | Hugging Face |
| ReKey-v2-27B | 27B (base) + LoRA | No disponible | 87.88 | 80.81 | No disponible en la información | Hugging Face |
| ReKey-v1-9B | 9B (base) | No disponible | No disponible | No disponible | No disponible en la información | Hugging Face |
| Qwen3.5-9B (base sin adaptador) | 9B | No disponible | 78.32 | 62.56 | Licencia Qwen3.5 | Hugging Face |
| Qwen3.5-27B (base sin adaptador) | 27B | No disponible | 80.48 | 65.62 | Licencia Qwen3.5 | Hugging Face |

La comparativa se limita a los modelos incluidos en la model card; no se dispone de datos de otros agentes de reflexión de keyframes comparables.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere descargar Qwen/Qwen3.5-9B y aplicar el adaptador con PEFT; no funciona sin el base.
- Modelo destilado de un QAE-OPSD de 27B entrenado con solo 400 pasos de SFT: el rendimiento está acotado por la calidad de las trayectorias del profesor y por el reducido número de pasos.
- Las cifras de la model card usan un editor y un evaluador distintos de los del paper; no son directamente comparables con la Tabla 1 del artículo.
- La salida mezcla un bloque `<visual_assessment>` y un JSON: la model card advierte de que debe parsearse el JSON tras la etiqueta de cierre y no aplicar `json.loads` a la respuesta completa.
- La evaluación usa decodificación greedy y `enable_thinking=False`; no se documenta el comportamiento con otros ajustes de muestreo ni con el modo de pensamiento activado.
- Idiomas soportados y sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado en la información disponible; al emitir instrucciones de edición, una decisión errónea puede propagarse al pipeline de generación de vídeo.
- Restricciones de licencia: el adaptador es Apache 2.0, pero el uso del modelo base queda sujeto a la licencia de Qwen3.5, que debe revisarse antes de uso comercial.
- El repositorio tiene 11 descargas y 0 likes en el momento de la consulta: es un modelo reciente con poca validación comunitaria independiente.
- No se documentan cuantizaciones probadas ni opciones de despliegue fuera de `transformers` + `peft`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nickname-xingxing/ReKey-v2-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper (arXiv): https://arxiv.org/abs/2612.45908
- Página del proyecto: https://lxh118.github.io/ReKey/
- Benchmark ReKey-Bench: https://huggingface.co/datasets/nickname-xingxing/ReKey-Bench
- Modelo mayor (27B): https://huggingface.co/nickname-xingxing/ReKey-v2-27B
- Modelo v1 (9B, QAE-OPSD): https://huggingface.co/nickname-xingxing/ReKey-v1-9B
