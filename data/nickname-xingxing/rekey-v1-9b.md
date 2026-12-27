# nickname-xingxing/ReKey-v1-9B

## Resumen

ReKey-v1-9B es un adaptador LoRA publicado por el usuario de Hugging Face `nickname-xingxing` sobre el modelo base `Qwen/Qwen3.5-9B`. Forma parte del trabajo **ReKey: Benchmarking and Learning Agentic Keyframe Reflection for Video Generation** (ICLR 2027), en el que se propone un marco de reflexión agéntica sobre fotogramas clave para mejorar la generación de vídeo. El checkpoint corresponde a los resultados reportados en las Tablas 1 a 4 del artículo y esta pensado para reproducir esos experimentos.

El adaptador se entrena mediante destilación on-policy auto-guiada por QAE (QAE-guided on-policy self-distillation) en el paso 2000, con rango 32 y alpha 64 en precisión float32. El repositorio ocupa aproximadamente 0.3 GB y solo contiene los pesos del adaptador, no el modelo base, que debe descargarse por separado. El pipeline declarado en la ficha de Hugging Face no esta disponible.

Su relevancia radica en dos aspectos: por un lado, es un ejemplo de adaptación multimodal de un LLM de 9B a una tarea de generación de vídeo mediante reflexión sobre keyframes; por otro, se publica junto con un benchmark (ReKey-Bench) y métricas en T2V-CompBench y VBench-2.0 que permiten comparar el enfoque frente a generación directa. Existe una versión posterior, ReKey-v2-27B y ReKey-v2-9B, que el autor recomienda para obtener los mejores resultados liberados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=32, alpha=64, float32) sobre modelo multimodal Qwen3.5-9B; arquitectura interna del base no disponible |
| Parametros totales | 9B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en float32; el base en bfloat16 en el ejemplo de uso) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 para el adaptador; el uso del base sigue la licencia de Qwen3.5 |
| Formato de pesos | Safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna de `Qwen/Qwen3.5-9B` en la informacion proporcionada; la ficha del adaptador indica que se carga con `AutoModelForImageTextToText`, lo que implica un modelo multimodal de texto e imagen. El adaptador ReKey-v1-9B es un LoRA con rango 32 y alpha 64 en float32, entrenado durante 2000 pasos mediante destilación on-policy auto-guiada por QAE. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica declarada es el marco de "agentic keyframe reflection": el modelo recibe imágenes en un orden concreto (el `[candidate]` como keyframe de apertura y, después, `[previous keyframe, candidate]`) junto con un prompt de reflexión, con `enable_thinking=False` y decodificación greedy. Los prompts de reflexión para todas las tareas del benchmark están en el dataset ReKey-Bench, campo `prompt_text` del fichero `tasks_784.jsonl`. El adaptador está probado con `transformers==5.5.4` y `peft==0.19.1`.

## Capacidades

- Generación de texto condicionada por imágenes en el contexto de la tarea de reflexión sobre keyframes de vídeo.
- Evaluación y selección de fotogramas clave candidatos en un pipeline de generación de vídeo.
- Razonamiento multimodal de un solo turno (el autor indica usar un único mensaje de usuario con las imágenes antes del texto).
- Soporte de carga como adaptador PEFT con fusión posterior mediante `merge_and_unload()`.
- No se declara soporte de tool calling, function calling, agentes multi-paso, modo de razonamiento extendido ni capacidades de audio en la informacion disponible.
- Capacidades multilingües no disponibles.

## Casos de uso

- Reproducción de resultados de investigación: cargar el adaptador sobre `Qwen/Qwen3.5-9B` y ejecutar los prompts de `tasks_784.jsonl` para replicar las métricas de las Tablas 1 a 4 del artículo de ICLR 2027.
- Selección de keyframes en pipelines de generación de vídeo: usar el modelo como módulo de reflexión que evalúa pares de fotogramas (anterior y candidato) y decide cuál mantener, mejorando la coherencia temporal frente a la generación directa.
- Evaluación comparativa de benchmarks de vídeo: integrar el adaptador en un harness que mida T2V-CompBench y VBench-2.0 para comparar estrategias de reflexión frente a generación directa.
- Investigación en destilación on-policy: el adaptador sirve como referencia de un LoRA entrenado con destilación auto-guiada por QAE, útil para estudiar la transferibilidad de esa técnica a otros modelos base multimodales.
- Desarrollo de agentes de reflexión sobre imágenes: el formato de entrada `[previous keyframe, candidate]` con prompt de reflexión puede adaptarse a tareas de control de calidad visual donde se comparan dos imágenes y se emite una decisión razonada.
- Base para fine-tuning posterior: al ser un LoRA de rango 32 sobre un modelo 9B, puede fusionarse y reentrenarse sobre dominios específicos de vídeo con requisitos de cómputo moderados.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---:|
| ReKey-Bench (Tabla 1) | Acc. / F1 | 0.832 / 0.733 |
| ReKey-Bench (Tabla 1) | S_rect^I / S_imp^V | 0.440 / 0.438 |
| T2V-CompBench | Average | 0.675 (Direct 0.492) |
| VBench-2.0 | Average | 0.639 (Direct 0.411) |

Los valores entre parentesis corresponden a la línea base de generación directa reportada por el autor.

## Requisitos de hardware

- VRAM estimada: el modelo base tiene 9B parametros; en bfloat16 se situan en torno a 18 GB de pesos, por lo que la inferencia requiere aproximadamente 18-22 GB de VRAM considerando caché y activaciones. El adaptador LoRA en float32 anade aproximadamente 0.3 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para ejecucion comoda del base en bfloat16. En consumer GPU, una RTX 4090 (24 GB) es viable con el base en bfloat16 y contexto moderado; tarjetas de 16 GB requeririan cuantizacion del base.
- Opciones de despliegue: el autor solo documenta carga con `transformers` y `peft` (versiones 5.5.4 y 0.19.1). El despliegue con vLLM, llama.cpp, Ollama o TGI no está documentado en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReKey-v1-9B (este) | 9B (base) + LoRA r=32 | No disponible | ReKey-Bench Acc. 0.832; T2V-CompBench 0.675; VBench-2.0 0.639 | Apache 2.0 (adaptador) | Hugging Face, 0 descargas, 0 likes |
| ReKey-v2-9B | 9B (base) | No disponible | No disponible | No disponible | Hugging Face, recomendado por el autor como mejor modelo liberado |
| ReKey-v2-27B | 27B (base) | No disponible | No disponible | No disponible | Hugging Face, recomendado por el autor como mejor modelo liberado |
| Qwen/Qwen3.5-9B | 9B | No disponible | No disponible | Licencia Qwen3.5 | Hugging Face, modelo base oficial |

## Limitaciones y advertencias

- El adaptador está diseñado para un flujo de entrada muy específico (imágenes antes del texto, formato `[candidate]` o `[previous keyframe, candidate]`, `enable_thinking=False`, decodificación greedy); fuera de ese protocolo el rendimiento puede degradarse sin garantías.
- No se han publicado datos sobre sesgos, idiomas soportados ni comportamiento fuera de la tarea de reflexión sobre keyframes.
- El modelo puede alucinar en la evaluación de imágenes, aunque el autor no reporta tasas específicas de alucinación.
- La licencia Apache 2.0 cubre solo el adaptador; el uso del modelo base está sujeto a la licencia de Qwen3.5, cuyos términos no se detallan en la informacion disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el pipeline no está declarado: el soporte comunitario y la validación externa son mínimos.
- El checkpoint corresponde a un paso intermedio (step 2000) y el propio autor remite a ReKey-v2-27B y ReKey-v2-9B como los modelos más potentes liberados, por lo que ReKey-v1-9B debe considerarse un artefacto de reproducción, no la versión recomendada para producción.
- No se especifican longitudes de contexto ni idiomas: cualquier despliegue multilingüe o con ventanas largas requeriría validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/nickname-xingxing/ReKey-v1-9B
- Pagina del proyecto: https://lxh118.github.io/ReKey/
- Benchmark ReKey-Bench: https://huggingface.co/datasets/nickname-xingxing/ReKey-Bench
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- ReKey-v2-27B: https://huggingface.co/nickname-xingxing/ReKey-v2-27B
- ReKey-v2-9B: https://huggingface.co/nickname-xingxing/ReKey-v2-9B
