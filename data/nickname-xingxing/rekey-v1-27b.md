# nickname-xingxing/ReKey-v1-27B

## Resumen

ReKey-v1-27B es un adaptador LoRA publicado por el usuario nickname-xingxing sobre el modelo base Qwen/Qwen3.5-27B, orientado a una tarea muy concreta: la reflexión agéntica sobre fotogramas clave (keyframe reflection) en el contexto de la generación de vídeo. El adaptador se presenta como el checkpoint de 27B reportado en el artículo «ReKey: Benchmarking and Learning Agentic Keyframe Reflection for Video Generation» (ICLR 2027), y su propósito principal es reproducir los resultados de la Tabla 1 de dicho trabajo.

El repositorio no contiene un modelo completo, sino el adaptador LoRA original (r = 32, alpha = 64, en float32) que debe aplicarse sobre el modelo base Qwen/Qwen3.5-27B, descargado por separado. El tamaño del repositorio es de 0,9 GB, coherente con un adaptador y no con un modelo de 27B en precisión completa. La licencia del adaptador es Apache 2.0, mientras que el uso del modelo base queda sujeto a la licencia de Qwen3.5.

Su relevancia es fundamentalmente académica y de reproducibilidad: permite replicar un benchmark específico de evaluación de reflexión sobre keyframes en pipelines de generación de vídeo, y sirve como punto de partida para variantes posteriores del mismo autor (ReKey-v2-27B y ReKey-v2-9B), que la model card señala como los modelos más potentes publicados.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r = 32, alpha = 64, float32) sobre el modelo base Qwen/Qwen3.5-27B (arquitectura del base: no disponible) |
| Parametros totales | No disponible (el adaptador LoRA se define por rango y alpha, no por recuento de parámetros; el modelo base es de 27B según su denominación) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 para el adaptador; el modelo base se rige por la licencia de Qwen3.5 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador PEFT de tipo LoRA con rango 32, alpha 64 y precisión float32, diseñado para acoplarse al modelo multimodal Qwen/Qwen3.5-27B. La model card indica que se carga con `transformers==5.5.4` y `peft==0.19.1`, y que el modelo base se instancia mediante `AutoModelForImageTextToText`, lo que confirma que el base es un modelo de imagen-a-texto (multimodal). El adaptador se fusiona con `merge_and_unload()` antes de la inferencia.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La tarea para la que se entrena el adaptador es la reflexión sobre keyframes: el modelo recibe imágenes de entrada (un `[candidate]` para el keyframe inicial y `[previous keyframe, candidate]` en pasos posteriores) junto con un prompt de reflexión, y produce una evaluación o decisión sobre el keyframe candidato. El modo de decodificación recomendado es greedy, con `enable_thinking=False` y `eos_token_id=[248046, 248044]`, lo que sugiere que el modelo base dispone de un modo de razonamiento (etiquetas think) que aquí se desactiva deliberadamente.

## Capacidades

- Evaluación y reflexión sobre fotogramas clave (keyframe reflection) en pipelines de generación de vídeo.
- Procesamiento multimodal de imagen y texto: el modelo base es de tipo imagen-a-texto y el adaptador opera sobre pares de imágenes (keyframe previo y candidato) más texto.
- Razonamiento agéntico de un solo paso orientado a la selección o valoración de keyframes, según la formulación del benchmark ReKey-Bench.
- Generación de texto condicionada a imágenes de entrada, con decodificación greedy recomendada.
- Soporte de modo de razonamiento del modelo base, aunque la model card recomienda desactivarlo (`enable_thinking=False`) para esta tarea.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: no disponible (la reflexión descrita es sobre keyframes, no un bucle agéntico general).

## Casos de uso

- Reproducción de resultados académicos: cargar el adaptador sobre Qwen/Qwen3.5-27B y ejecutar los prompts de `tasks_784.jsonl` (campo `prompt_text`) de ReKey-Bench para replicar la Tabla 1 del artículo con exactitud.
- Evaluación comparativa de keyframes en generación de vídeo: usar el modelo para puntuar pares de keyframes (previo y candidato) y decidir cuál conservar en un pipeline de interpolación o generación de vídeo.
- Investigación en reflexión agéntica multimodal: emplear el adaptador como línea base de 27B frente a las variantes ReKey-v2-27B y ReKey-v2-9B para estudiar el efecto del tamaño y de la versión del adaptador.
- Validación de pipelines de vídeo generativo: integrar el modelo como módulo de control de calidad que filtra keyframes candidatos antes de alimentar un generador de vídeo.
- Desarrollo de benchmarks propios: partir de la formulación de ReKey-Bench para construir conjuntos de evaluación de reflexión sobre keyframes en dominios específicos.
- Estudio de adaptadores LoRA sobre modelos multimodales grandes: analizar el coste y el efecto de un adaptador de rango 32 sobre un base de 27B en una tarea de percepción y decisión visual.
- Prototipado de selección automática de fotogramas clave en edición de vídeo: aplicar el modelo para elegir keyframes representativos en secuencias de vídeo antes de un proceso de montaje.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ReKey-Bench (Tabla 1) | Acc. / F1 | 0,872 / 0,800 |
| ReKey-Bench (Tabla 1) | S_rect^I / S_imp^V | 0,543 / 0,477 |

No se han publicado en la información disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) para este adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador sobre un modelo base de 27B, el requisito real lo determina el modelo base. En bfloat16, un modelo de 27B requiere del orden de 54 GB solo para pesos, más memoria para activaciones y el adaptador.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del base, cabría esperar GPUs de centro de datos (A100, H100) o configuraciones multi-GPU, pero no se confirma en la model card.
- Compatibilidad con GPU de consumo: no disponible; un base de 27B en bfloat16 no cabe en GPUs de consumo de 24 GB sin cuantización, y la model card no documenta opciones de cuantización.
- Opciones de despliegue: la model card solo documenta el uso con `transformers==5.5.4` y `peft==0.19.1` mediante `AutoModelForImageTextToText` y `PeftModel`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReKey-v1-27B | Adaptador LoRA sobre base de 27B | No disponible | Acc. 0,872 / F1 0,800 en ReKey-Bench | Apache 2.0 (adaptador) | Hugging Face |
| ReKey-v2-27B | Adaptador sobre base de 27B (según nombre) | No disponible | No disponible | No disponible | Hugging Face (referenciado en la model card) |
| ReKey-v2-9B | Adaptador sobre base de 9B (según nombre) | No disponible | No disponible | No disponible | Hugging Face (referenciado en la model card) |

La model card señala explícitamente que ReKey-v2-27B y ReKey-v2-9B son los modelos más potentes publicados por el autor, por lo que ReKey-v1-27B debe considerarse una versión de reproducibilidad más que un modelo de referencia para producción.

## Limitaciones y advertencias

- El repositorio contiene únicamente el adaptador LoRA; no es un modelo autónomo y requiere descargar Qwen/Qwen3.5-27B por separado.
- La licencia Apache 2.0 cubre el adaptador, pero el uso del modelo base queda sujeto a la licencia de Qwen3.5, que debe revisarse antes de un uso comercial.
- La model card no documenta sesgos, tasas de alucinación ni limitaciones de idioma.
- No se especifican la longitud de contexto ni los idiomas soportados, por lo que no puede garantizarse su comportamiento en contextos largos o multilingües.
- El modo de razonamiento del base debe desactivarse (`enable_thinking=False`) según la recomendación del autor; usarlo de otro modo puede alterar los resultados esperados.
- La decodificación recomendada es greedy con `eos_token_id=[248046, 248044]`; desviarse de esta configuración invalida la comparación con los resultados publicados.
- El modelo está diseñado para una tarea muy específica (reflexión sobre keyframes) y no debe asumirse su rendimiento en tareas generales de generación de texto o código.
- El número de descargas (10) y de likes (0) indica un uso muy limitado y poca validación comunitaria.
- No hay información sobre cuantizaciones disponibles, lo que dificulta su despliegue en hardware de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/nickname-xingxing/ReKey-v1-27B
- Artículo (arXiv): https://arxiv.org/abs/2612.45908
- Página del proyecto: https://lxh118.github.io/ReKey/
- Benchmark ReKey-Bench: https://huggingface.co/datasets/nickname-xingxing/ReKey-Bench
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- ReKey-v2-27B: https://huggingface.co/nickname-xingxing/ReKey-v2-27B
- ReKey-v2-9B: https://huggingface.co/nickname-xingxing/ReKey-v2-9B
