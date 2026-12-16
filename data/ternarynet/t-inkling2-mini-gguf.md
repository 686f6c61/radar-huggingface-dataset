# TernaryNet/T-Inkling2-Mini-GGUF

## Resumen

T-Inkling2-Mini-GGUF es una build cuantizada en formato ternario del modelo Inkling 2 Mini de Thinking Machines Lab, distribuida por TernaryNet para su uso con llama.cpp. El archivo principal, `T-Inkling2-Mini.gguf`, ocupa 7,78 GB frente a los aproximadamente 20 GB del checkpoint original en NVFP4, lo que reduce el peso en más de un 60 % mediante una mezcla de pesos ternarios y de cinco niveles aplicada a los expertos enrutados de la arquitectura MoE.

El modelo base cuenta con 26.072.434.176 parámetros totales según los metadatos del Hub y una longitud de contexto nativa de 1.048.576 tokens. La cuantización emplea dos tipos propietarios de peso, T3_1 (códigos ternarios {-1, 0, 1} con una escala fp16 cada 128 pesos, 1,75 bits por peso) y P5_1 (códigos de cinco niveles {-2..2}, 2,50 bits por peso), mientras que atención, cabeza de salida y embeddings se mantienen en Q5_0.

Su relevancia actual radica en que permite ejecutar un modelo MoE de 26 mil millones de parámetros con contexto de un millón de tokens en GPUs de consumo y estaciones de trabajo, a costa de requerir un fork específico de llama.cpp que añade los formatos ternarios densos y kernels fusionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mezcla de Expertos) con pesos ternarios y de cinco niveles en expertos enrutados |
| Parametros totales | 26.072.434.176 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | T3_1 (ternario, 1,75 bits/peso), P5_1 (cinco niveles, 2,50 bits/peso), Q5_0 (5,5 bits/peso) para atención, cabeza de salida y embeddings |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`T-Inkling2-Mini.gguf`, 7,78 GB; draft head `inkling2mini_dspark_q8_0.gguf`, 452.934.304 bytes) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini de Thinking Machines Lab emplea una arquitectura MoE con mecanismos de atención estándar y pesos de posición relativa, además de un bucle iterativo (referido en la documentación como "loop pass") que contrasta la última pasada con la primera mediante la técnica LoopCD. Los expertos enrutados constituyen aproximadamente la mitad del total de parámetros y son los que se cuantizan a formatos ternarios T3_1 y P5_1, mientras que las capas de atención, la cabeza de salida, los embeddings, las normalizaciones, el router y los pesos de posición relativa conservan mayor precisión (Q5_0 o el formato original).

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La build incluye un draft head propio del modelo (DSpark) convertido a GGUF en cuantización Q8_0, que permite decodificación especulativa con 3 o 4 tokens por paso y un umbral de aceptación de 0,3 en CUDA o 0,6 en Metal. También soporta un campo `reasoning_effort` con siete niveles (`none`, `minimal`, `low`, `medium`, `high`, `xhigh`, `max`) que controla la profundidad del razonamiento.

## Capacidades

- Generación de texto conversacional con soporte de plantilla de chat integrada (no requiere flag de chat-template en llama-server).
- Razonamiento multi-paso con modo de pensamiento configurable mediante el campo `reasoning_effort` (siete niveles; `none` acorta el pensamiento pero no lo elimina).
- Tool calling y function calling con respuestas en formato OpenAI (`/v1/chat/completions`), incluyendo ejemplos documentados en el fork.
- Contexto extenso de hasta 1.048.576 tokens, adecuado para tareas que requieren ventanas muy largas.
- Decodificación especulativa opcional mediante el draft head DSpark, con aceleración de hasta un 47 % en RTX PRO 6000 (344 frente a 234 tokens/s).
- Optimización opcional LoopCD que reduce el razonamiento entre un 10 % y un 25 % con un coste del 9-14 % en velocidad de decodificación.
- Procesamiento exclusivamente de texto: esta release no incluye proyector de imágenes.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos y repositorios de código: con 1.048.576 tokens de contexto, el modelo puede ingerir libros completos, bases de código o expedientes legales en una sola pasada sin técnicas de chunking ni recuperación externa, lo que simplifica pipelines de análisis documental.
- Asistentes de programación con tool calling: la integración con el endpoint OpenAI-style de llama-server permite conectar el modelo a herramientas de edición de código, ejecución de tests o consulta de APIs, con razonamiento multi-paso configurable según la complejidad de la tarea.
- Razonamiento matemático y problemas complejos: el modo de pensamiento con `reasoning_effort` alto o máximo y la recomendación de reservar al menos 64k tokens de salida lo hacen adecuado para problemas que requieren cadenas de razonamiento largas, como demostraciones matemáticas o análisis de casos.
- Despliegue en estaciones de trabajo con GPU de consumo: al ocupar 7,78 GB en disco y requerir aproximadamente 23,2 GB de VRAM para un slot de 262.144 tokens (incluyendo pesos), cabe en GPUs como RTX PRO 6000 o configuraciones similares, permitiendo inferencia local sin infraestructura de datacenter.
- Atención al cliente automatizada multi-turno: el contexto de un millón de tokens permite mantener historiales de conversación muy extensos y recuperar información de interacciones previas sin resumir ni truncar, con tool calling para consultar sistemas de CRM o bases de conocimiento.
- Generación de código en producción con CI/CD: el soporte de tool calling y la compatibilidad con el servidor de llama.cpp permiten integrarlo en pipelines que generan parches, revisan pull requests o ejecutan tareas de refactorización automatizada, con la ventaja de un modelo MoE de 26B ejecutable en hardware moderado.
- Investigación sobre cuantización ternaria: el modelo sirve como caso de estudio reproducible para evaluar el impacto de formatos T3_1 y P5_1 en calidad y velocidad, dado que el repositorio incluye comparativas frente al checkpoint original en NVFP4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card menciona una comparativa entre esta build y el modelo original en NVFP4 GGUF (17,6 GB) ejecutados en el mismo motor y con los mismos ajustes, pero los valores numéricos de esa comparativa no aparecen en el extracto proporcionado.

Sí se publican mediciones de velocidad (llama-bench, prompt de 512 tokens y 128 generados; draft head con llama-server, un slot, greedy, media de 12 prompts de 128 tokens):

| Dispositivo | Prompt (tok/s) | Decode (tok/s) | Decode con LoopCD | Decode con draft head |
|---|---|---|---|---|
| NVIDIA RTX PRO 6000 | 8.609 | 234 | 202 | 344 |
| NVIDIA H100 | 6.044 | 219 | 192 | 280 |
| NVIDIA L40S | 6.438 | 147 | 126 | 210 |
| Apple M2 Pro (Metal) | 296 | 32,5 | 29,7 | 36,3 |

## Requisitos de hardware

- VRAM estimada: un slot de 262.144 tokens consume 23,2 GB en RTX PRO 6000, pesos incluidos. El archivo de pesos ocupa 7,78 GB en disco.
- GPU recomendadas: RTX PRO 6000 (234 tok/s en decode), H100 (219 tok/s), L40S (147 tok/s).
- GPU de consumo: no hay datos específicos para RTX 4090 u otras consumer GPU en la información proporcionada; el requisito de VRAM para contextos largos (23,2 GB para 262k tokens) sugiere que contextos reducidos podrían caber en GPUs de 24 GB, pero no se confirma.
- Apple Silicon: M2 Pro con Metal alcanza 32,5 tok/s en decode y 296 tok/s en prompt, con la advertencia de usar `LLAMA_DSPARK_CONF_MIN=0.6` para el draft head en Metal.
- Opciones de despliegue: llama-server del fork de TernaryNet (rama `inkling`, release `inkling-v1.1-93375f4`), compilado con `-DGGML_CUDA=ON` o `-DGGML_METAL=ON`. llama.cpp upstream no puede cargar el archivo porque T3_1 y P5_1 no forman parte del proyecto original. No hay binarios precompilados.
- Latencia y throughput: ver tabla de benchmarks. Se recomienda pasar siempre `-c` (contexto total entre slots) y `-np 1` para un único usuario.
- Muestreo de referencia: temperature 1.0, top-p 1.0, top-k desactivado, min-p 0 (los valores por defecto de llama-server difieren).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| T-Inkling2-Mini-GGUF (esta build) | 26.072.434.176 | 1.048.576 | Apache 2.0 | GGUF ternario (7,78 GB) | Hugging Face, fork de llama.cpp requerido |
| Inkling 2 Mini (original, NVFP4 GGUF) | 26.072.434.176 | 1.048.576 | Apache 2.0 | NVFP4 GGUF (17,6 GB); checkpoint ~20 GB | Hugging Face, ggml-org |
| Inkling 2 Mini (checkpoint publicado) | 26.072.434.176 | 1.048.576 | Apache 2.0 | Checkpoint original (~20 GB) | Hugging Face, thinkingmachines |

No se dispone en la información proporcionada de otros modelos comparables de la misma categoría (MoE de ~26B con cuantización ternaria) para ampliar la comparativa.

## Limitaciones y advertencias

- Requiere el fork de TernaryNet de llama.cpp (rama `inkling`); llama.cpp upstream no puede cargar los tipos de peso T3_1 y P5_1. No hay binarios precompilados, solo código fuente.
- Solo texto: esta release no incluye proyector de imágenes, por lo que no hay capacidades de visión.
- Las respuestas en tareas de razonamiento difícil son largas; se recomienda permitir al menos 64k tokens de salida.
- El modo `reasoning_effort: none` acorta el pensamiento pero no lo elimina.
- El draft head DSpark produce salidas no siempre idénticas token a token respecto a la ejecución sin él, porque la verificación cambia la forma del batch.
- LoopCD reduce el razonamiento un 10-25 % pero ralentiza la decodificación un 9-14 % y consume un 12,5 % más de caché de atención.
- La versión `inkling-v1-036fa84` tenía un bug con backend sampling (`-bs`) y múltiples slots que podía causar repeticiones en respuestas largas; corregido en `inkling-v1.1-93375f4` o mitigable con `LLAMA_SCHED_SLOTS=0`.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero la dependencia del fork de llama.cpp debe verificarse para su licencia correspondiente antes de desplegar en producción.
- Idiomas y sesgos no documentados en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TernaryNet/T-Inkling2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Fork de llama.cpp: https://github.com/TernaryNet/llama.cpp (rama `inkling`)
- Release del fork: https://github.com/TernaryNet/llama.cpp/releases/tag/inkling-v1.1-93375f4
- Documentación del fork: https://github.com/TernaryNet/llama.cpp/blob/inkling/docs/inkling2.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
