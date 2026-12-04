# netprojects/Qwen3.8-27B-opencode-MLX-bf16

## Resumen

Qwen3.8-27B-opencode-MLX-bf16 es una conversión a formato MLX (Apple Silicon) en precisión bf16 del adaptador LoRA publicado por harness-hub sobre el modelo base Qwen/Qwen3.8-27B. El adaptador original fue entrenado con aprendizaje por refuerzo (AsyncGRPO en TRL) para convertir al modelo en el motor del agente de programación OpenCode, especializado en tareas de ingeniería de software y operaciones de terminal. Esta build concreta, mantenida por el usuario netprojects, fusiona el adaptador con el modelo base e incluye el codificador de visión y la capa MTP de Qwen.

La relevancia de esta ficha radica en que ofrece el modelo completo en bf16 (55,6 GB) como referencia de fidelidad para la familia de cuantizaciones MLX del mismo autor. Con 27.781 millones de parámetros y licencia Apache 2.0, está pensado para Macs con 128 GB de memoria unificada, mientras que las versiones 6-bit, 4-bit y 3-bit cubren el resto del espectro de hardware Apple. La model card reporta mejoras sustanciales del adaptador frente al base en SWE-bench Pro (35,3 % a 51,0 %) y Terminal-Bench 2.1 (46,4 % a 52,4 %) con el modo thinking desactivado.

No se dispone de información sobre la longitud de contexto, los idiomas soportados ni los datos de entrenamiento del modelo base en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.8) con codificador de visión y capa MTP; adaptador LoRA fusionado |
| Parámetros totales | 27.781.427.952 (27,78 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16 (esta build); la familia incluye 8-bit, 6-bit, 4-bit, 3-bit y GGUF (IQ2_M, Q3_K_M, Q4_K_M, Q6_K, Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), bf16 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B (revisión 3756181) y se le aplica el adaptador harness-hub/Qwen3.8-27B-opencode-adapted (revisión b4171c0), entrenado con aprendizaje por refuerzo mediante AsyncGRPO en TRL. El objetivo del adaptador es optimizar el comportamiento del modelo como agente de programación dentro de OpenCode, con énfasis en tareas de ingeniería de software y de terminal. La conversión a MLX se realizó con mlx-vlm e incluye el codificador de visión y la capa MTP (multi-token prediction) de Qwen, lo que permite inferencia multimodal imagen-texto además de generación de texto.

La build mantiene los pesos en bf16 sin cuantizar, por lo que sirve como referencia de fidelidad frente a las versiones cuantizadas del mismo autor. Según la model card, el adaptador fue entrenado y evaluado con el modo thinking desactivado, y en ese régimen iguala al modelo base con thinking a máximo esfuerzo generando aproximadamente una sexta parte de los tokens. El tokenizador y la plantilla de chat son los originales de harness-hub, sin modificar, con el mismo vocabulario y formato de tool calling que Qwen3.8-27B. No se detalla la composición del dataset de entrenamiento ni el número de tokens utilizados.

## Capacidades

- Generación de texto y razonamiento general sobre el modelo base Qwen3.8-27B.
- Comprensión de imágenes y capturas de pantalla (pipeline image-text-to-text, codificador de visión incluido).
- Tool calling en formato XML de Qwen (`<tool_call><function=...><parameter=...>`), compatible con el servidor OpenAI de mlx-lm.
- Comportamiento de agente de programación multi-paso, entrenado específicamente para OpenCode en tareas de ingeniería de software y terminal.
- Ejecución de tareas de terminal: diagnóstico de fallos de tests, corrección de bugs, interpretación de salidas de comandos.
- Modo thinking opcional (etiquetas think), desactivado por defecto en la configuración recomendada; el adaptador fue entrenado con thinking off.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capa MTP para decodificación multi-token.

## Casos de uso

- Agente de programación local en OpenCode: el modelo se sirve con `mlx_lm.server` en el puerto 8000 y se registra como proveedor local en `opencode.json`, permitiendo lanzar tareas como "encuentra por qué fallan los tests en tests/test_parser.py y corrige el bug" sin salir de la máquina.
- Corrección de bugs guiada por tests: el adaptador fue entrenado con refuerzo sobre tareas de ingeniería de software, de modo que el modelo tiende a inspeccionar el código, ejecutar la suite y proponer parches verificables.
- Automatización de operaciones de terminal: interpretación de errores de compilación, salidas de logs y comandos fallidos a partir de capturas de pantalla o texto pegado, usando el codificador de visión para leer terminales.
- Asistencia en CI/CD local: integración del servidor compatible con OpenAI en scripts de pre-commit o pipelines locales para revisar diffs y sugerir correcciones antes del push.
- Análisis de capturas de pantalla de aplicaciones: con mlx-vlm, el modelo responde preguntas sobre imágenes (por ejemplo, "qué error muestra esta terminal") sin necesidad de copiar el texto manualmente.
- Referencia de fidelidad para cuantizaciones: al estar en bf16, sirve para validar la calidad de las builds 3-bit, 4-bit, 6-bit y 8-bit del mismo autor mediante comparación de KL y coincidencia de siguiente token.
- Prototipado de agentes de código en Apple Silicon: desarrolladores que quieran experimentar con un agente de programación sin depender de APIs en la nube, aprovechando la licencia Apache 2.0 y el despliegue local.

## Benchmarks y rendimiento

Resultados publicados por harness-hub para el adaptador, bajo OpenCode con thinking desactivado, comparados con el modelo base:

| Benchmark | Base Qwen3.8-27B | Adaptador opencode | Mejora |
|---|---|---|---|
| SWE-bench Pro (hard 51) | 35,3 % | 51,0 % | +15,7 puntos |
| Terminal-Bench 2.1 | 46,4 % | 52,4 % | +6,0 puntos |

Fidelidad de las cuantizaciones MLX respecto a bf16 (builds del mismo autor):

| Build | Tamaño | Coincidencia de siguiente token vs bf16 | KL vs bf16 |
|---|---|---|---|
| 6-bit (recomendada) | 23,1 GB | 98,7 % | 0,0014 |
| 8-bit | 30,0 GB | 99,2 % | 0,0004 |
| 4-bit | 16,3 GB | 96,7 % | 0,0203 |
| 3-bit | 13,8 GB | 93,4 % | 0,0812 |
| bf16 (esta build) | 55,6 GB | referencia | referencia |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 55,6 GB de pesos en bf16; la model card recomienda 128 GB de memoria unificada como configuración de referencia, dejando margen para macOS y prompts largos.
- GPU recomendadas: Apple Silicon con 128 GB o más (M3 Ultra, M4 Max de gama alta y similares). No aplica a GPUs NVIDIA/AMD en esta build MLX.
- ¿Cabe en GPU de consumo? No en el sentido habitual: requiere un Mac con memoria unificada alta. Para equipos de 24 GB existe la build 3-bit (13,1 GB); para 32 GB, la 4-bit (16,5 GB); para 48 GB, la 6-bit (23,1 GB, recomendada); para 64 GB o más, la 8-bit (30,0 GB).
- Opciones de despliegue: mlx-lm (servidor compatible con OpenAI, `mlx_lm.server`), mlx-vlm para multimodal, LM Studio (MLX), y las builds GGUF del mismo autor para llama.cpp, Ollama y LM Studio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-opencode-MLX-bf16 (esta build) | 27,78 B | no disponible | Agente de código (OpenCode), multimodal | Apache 2.0 | MLX, safetensors |
| Qwen/Qwen3.8-27B (base) | 27,78 B | no disponible | Propósito general, multimodal | no disponible | Hugging Face |
| harness-hub/Qwen3.8-27B-opencode-adapted (adaptador) | LoRA sobre 27,78 B | no disponible | Agente de código (OpenCode) | Apache 2.0 | LoRA, safetensors |
| Builds GGUF del mismo autor (Q4_K_M, Q6_K, Q8_0) | 27,78 B | no disponible | Agente de código (OpenCode) | Apache 2.0 | GGUF (llama.cpp, Ollama, LM Studio) |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El adaptador fue entrenado y evaluado con thinking desactivado; la model card recomienda mantenerlo así. Activar el modo thinking puede degradar el comportamiento esperado.
- Es una build específica para Apple Silicon (MLX); no es desplegable en GPUs NVIDIA o AMD sin recurrir a las builds GGUF del mismo autor.
- El tamaño de 55,6 GB en bf16 limita su uso a Macs con memoria unificada muy alta; en equipos menores conviene usar las cuantizaciones 6-bit, 4-bit o 3-bit, con la consiguiente pérdida de fidelidad (KL de hasta 0,0812 en 3-bit).
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación específico ni idiomas soportados más allá de lo indicado por el modelo base.
- La longitud de contexto no está documentada en la información disponible; conviene verificarla antes de usarla en tareas con prompts muy largos.
- Aunque la licencia es Apache 2.0, el modelo base Qwen3.8-27B y el adaptador tienen sus propias condiciones; conviene revisar las licencias de ambos antes de un uso comercial.
- El pipeline declarado es image-text-to-text, pero el adaptador se entrenó para tareas de código y terminal; el rendimiento en otras tareas multimodales no está documentado.
- El formato de tool calling es el XML propietario de Qwen, no el formato JSON de OpenAI; los clientes deben adaptarse a él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-MLX-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador original: https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted
- Build 6-bit recomendada: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-8bit
- Build 4-bit: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-4bit
- Build 3-bit: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-3bit
- Adaptador LoRA en MLX: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-adapter
- Builds GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-GGUF
- OpenCode: https://opencode.ai
- Perfil del autor: https://huggingface.co/netprojects
