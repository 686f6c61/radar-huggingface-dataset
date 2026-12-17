# SubMaroon/Kitchoon-Reforged-26B-A4B

## Resumen

Kitchoon-Reforged-26B-A4B es un fine-tune de rol (roleplay) experimental construido por el usuario SubMaroon sobre `coder3101/gemma-4-26B-A4B-it-heretic`, una variante "heretic" (sin las restricciones de seguridad originales) de `google/gemma-4-26B-A4B-it`. El modelo emplea una arquitectura MoE de tipo Gemma 4 con 26B de parámetros totales y aproximadamente 4B activos por token, y está orientado a generación de narrativa interactiva y personajes en herramientas tipo SillyTavern.

La modificación consiste en un LoRA aplicado únicamente a las proyecciones OV de atención (`v_proj`, `o_proj`) y al MLP denso (`gate`, `up`, `down`) de las capas 10 a 29, fusionado en los pesos con intensidades de 1,4 y 1,0 respectivamente. El resto de componentes (cabezal `lm_head`, QK, expertos MoE, router, embeddings y torre de visión) permanece sin cambios. El entrenamiento usa la pérdida GEM (arXiv 2408.16673) con β = 0,7 sobre datos de rol, combinada con aproximadamente un 12 % de tokens de anclaje generados por el propio modelo base para preservar capacidades generales.

Es relevante porque muestra una receta reproducible de ajuste selectivo sobre un MoE grande con un coste computacional bajo (una sola época, 746 pasos, contexto de 8192 tokens) y porque documenta explícitamente los compromisos entre especialización en rol y retención de capacidades. El modelo es experimental y su autor advierte de que aún no es una versión final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4) con torre de visión |
| Parametros totales | 26B (según nombre del modelo; recuento no verificado) |
| Parametros activos | ~4B (según nombre del modelo; recuento no verificado) |
| Longitud de contexto | 8192 tokens (contexto de entrenamiento); no disponible el contexto máximo de inferencia |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | en (inglés); los anclajes de entrenamiento incluyen algunos prompts en ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma 4 MoE del base: mezcla de expertos con aproximadamente 26B de parámetros totales y ~4B activos, más una torre de visión que no ha sido modificada. El ajuste se limita a un LoRA sobre las proyecciones OV de atención y el MLP denso de las capas 10 a 29, con rango 32/alpha 64 para OV y rango 16/alpha 32 para MLP, fusionado en los pesos a intensidades de 1,4 y 1,0. El cabezal `lm_head` sigue atado a los embeddings.

El entrenamiento se realizó en una sola época (746 pasos) con tasa de aprendizaje 2,5e-5 y decaimiento coseno, usando la pérdida GEM (β = 0,7) sobre datos de rol y entropía cruzada sobre los anclajes. Se aplicó enmascaramiento de frases "slop" conocidas, texto copiado de la tarjeta de personaje, estructuras de respuesta repetidas y copias de respuestas anteriores. Cada respuesta de entrenamiento incluye un bloque de canal de pensamiento vacío (etiquetas think) delante, siguiendo la recomendación de Google para 26B-A4B; ese bloque no se entrena. Los anclajes (12 % de los tokens) provienen de respuestas del propio modelo base a prompts generales de instrucciones en inglés y ruso, restricciones de formato, matemáticas y lógica, con tareas verificadas filtradas por corrección. En prompts generales retenidos, el modelo entrenado se mantuvo cerca del base (KL ≤ 0,03 frente a 0,17 en rol).

## Capacidades

- Generación de texto narrativo y de rol multi-personaje con voces diferenciadas (el autor reporta que en una tarjeta de cuatro personajes ninguno se mezcló con otro).
- Seguimiento de formato de tarjeta: prosa con comillas o acciones entre asteriscos.
- No escribe por el usuario (`{{user}}`) en las pruebas del autor.
- Capacidades generales de instrucciones, matemáticas y lógica preservadas parcialmente gracias a los anclajes.
- Capacidad de visión heredada del base (torre de visión sin modificar), aunque no se documenta su uso en este fine-tune.
- Modo de pensamiento (thinking) presente en la plantilla de chat, pero no probado en esta build según el autor.
- Soporte de tool calling / function calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Multilingüe: solo inglés declarado; los anclajes incluyen algo de ruso.

## Casos de uso

- Rol interactivo en SillyTavern: el modelo está entrenado específicamente para tarjetas de personaje con formato de prosa o asteriscos, y mantiene voces distintas en escenas con varios personajes, lo que lo hace adecuado para chats narrativos largos con temperatura 0,85 y Min-P 0,05.
- Generación de ficción y narrativa colaborativa: con respuestas de 900+ tokens y contexto de 8192 tokens, sirve para escribir escenas extensas donde el usuario dirige la trama y el modelo desarrolla diálogo y acción.
- Prototipado de personajes conversacionales: útil para equipos que quieran evaluar el comportamiento de un MoE grande sin censura en flujos de conversación antes de invertir en un fine-tune propio.
- Investigación sobre pérdida GEM y ajuste selectivo de MoE: el modelo documenta una receta reproducible (LoRA en OV y MLP denso, capas 10-29, fusión a 1,4/1,0) que sirve como referencia para experimentos de especialización con bajo coste.
- Evaluación de retención de capacidades tras fine-tune: los anclajes y las métricas KL reportadas lo convierten en un caso de estudio sobre cómo preservar instrucciones y lógica al especializar en rol.
- Base para futuros ajustes (Antislop, DPO): el autor indica que planea continuar el entrenamiento tras CaliperBench, por lo que este checkpoint sirve como punto intermedio para experimentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona que planea ejecutar CaliperBench tras esta build, pero no hay cifras publicadas. Sí se reportan métricas internas de retención: KL ≤ 0,03 en prompts generales retenidos frente a 0,17 en rol, y una única época de 746 pasos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. El repositorio ocupa 51,6 GB en safetensors, lo que sugiere pesos en precisión alta (probablemente bf16/fp16); el recuento de parámetros no está verificado y no se debe inferir VRAM a partir de él.
- GPU recomendadas: no disponible. Por el tamaño del repositorio, la inferencia en precisión completa requeriría GPUs de centro de datos (A100 80 GB, H100) o varias GPUs; no hay datos del autor.
- Cabe en consumer GPU: no disponible; no se publican cuantizaciones GGUF ni versiones reducidas.
- Opciones de despliegue: no disponible. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el formato publicado es safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kitchoon-Reforged-26B-A4B | 26B totales / ~4B activos (no verificado) | 8192 (entrenamiento) | Apache 2.0 | Hugging Face, 47 descargas | Fine-tune de rol experimental sobre Gemma 4 heretic |
| coder3101/gemma-4-26B-A4B-it-heretic | 26B / ~4B (heredado) | no disponible | Apache 2.0 | Hugging Face | Base directo, sin ajuste de rol |
| google/gemma-4-26B-A4B-it | 26B / ~4B (heredado) | no disponible | Apache 2.0 | Hugging Face | Modelo original con salvaguardas |
| Otros fine-tunes de rol de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Modelo experimental: el autor advierte explícitamente de que no es la versión final y que solo lo probó en un conjunto reducido de tarjetas.
- "Slop" persistente: aparecen palabras típicas de Gemma (smirk, predatory, chuckle) en escenas oscuras y románticas.
- Repetición: los swipes pueden compartir apertura o beat argumental, y el modelo tiende a repetir la pregunta del usuario antes de responder.
- Longitud: las respuestas son largas (900+ tokens); con límites de 600 tokens se cortan con frecuencia.
- Contexto: el entrenamiento usó 8192 tokens; el autor pregunta si mantiene detalles más allá de 15-20k tokens, lo que sugiere que no está verificado.
- Modo de pensamiento no probado en esta build.
- Sin censura ("uncensored"/"heretic"): el modelo parte de una variante sin las restricciones de seguridad de Gemma, lo que implica riesgo de generar contenido sensible; debe revisarse antes de uso en producción.
- Licencia Apache 2.0 permite uso comercial, pero el dataset `HuggingFaceH4/no_robots` es CC BY-NC 4.0, lo que puede afectar a la distribución de derivados si se interpreta estrictamente.
- Riesgo de alucinación: no evaluado; los anclajes mitigan parcialmente el olvido de instrucciones, pero no hay benchmarks publicados.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está documentado.
- Recuento de parámetros no verificado: no se deben inferir requisitos de VRAM del nombre del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/SubMaroon/Kitchoon-Reforged-26B-A4B
- Modelo base: https://huggingface.co/coder3101/gemma-4-26B-A4B-it-heretic
- Modelo original: https://huggingface.co/google/gemma-4-26B-A4B-it
- Paper de la pérdida GEM: https://arxiv.org/abs/2408.16673
- Dataset OpenAssistant/oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Dataset HuggingFaceH4/no_robots: https://huggingface.co/datasets/HuggingFaceH4/no_robots
- Dataset openbmb/UltraData-SFT-2605: https://huggingface.co/datasets/openbmb/UltraData-SFT-2605
- Dataset openai/gsm8k: https://huggingface.co/datasets/openai/gsm8k
- Repositorio reasoning-gym: https://github.com/open-thought/reasoning-gym
- IFEval (google-research): https://github.com/google-research/google-research/tree/master/instruction_following_eval
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- Tab de discusión del modelo: https://huggingface.co/SubMaroon/Kitchoon-Reforged-26B-A4B/discussions
