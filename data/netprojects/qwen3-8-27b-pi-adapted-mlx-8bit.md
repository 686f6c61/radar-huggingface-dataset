# netprojects/Qwen3.8-27B-pi-adapted-MLX-8bit

## Resumen

Qwen3.8-27B-pi-adapted-MLX-8bit es una conversión a MLX en cuantización de 8 bits del adaptador LoRA `harness-hub/Qwen3.8-27B-pi-adapted` fusionado sobre el modelo base `Qwen/Qwen3.8-27B`. Lo publica el usuario `netprojects` y está orientado a Apple Silicon, con el objetivo de servir localmente un modelo especializado en tareas de agente de programación (coding agent) y tareas de terminal.

El adaptador original fue entrenado por harness-hub mediante aprendizaje por refuerzo (AsyncGRPO en TRL) para ser el modelo detrás del agente de programación `pi` de Earendil Works. Según los resultados publicados por el autor del adaptador, con el modo de razonamiento desactivado, el modelo mejora Terminal-Bench 2.1 del 39,5 % al 55,8 % y SWE-bench Pro (hard 51) del 29,4 % al 62,7 % respecto al modelo base, con entre un 55 % y un 64 % menos de llamadas a herramientas por tarea.

Esta build concreta cuantiza las capas lineales a 8 bits (afín, grupo 64) e incluye el codificador de visión y la capa MTP de Qwen, por lo que admite entrada de imagen y texto. El repositorio ocupa 30,0 GB y está pensado para Macs de 64 GB o más; para equipos con menos memoria el autor recomienda la build de 6 bits (23,1 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.8, con codificador de visión y capa MTP); detalles internos no disponibles |
| Parametros totales | 27B según el nombre del modelo; recuento sin verificar, no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afín con grupo 64 en capas lineales (build publicada); el autor ofrece también 6, 4, 3, 2.5 bits, bf16 y adaptador LoRA |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.8-27B` (revisión `3756181`) y le fusiona el adaptador LoRA `harness-hub/Qwen3.8-27B-pi-adapted` (revisión `e786f84`). La conversión a MLX se realizó con mlx-vlm e incluye el codificador de visión y la capa MTP (multi-token prediction) de Qwen. En esta build, las capas lineales están cuantizadas a 8 bits con cuantización afín y tamaño de grupo 64.

El adaptador original se entrenó con aprendizaje por refuerzo usando AsyncGRPO en TRL, con el objetivo de optimizar el comportamiento del modelo como agente de programación y terminal dentro del harness `pi`. Los datos de entrenamiento, la composición del dataset y los detalles del proceso de RL no están disponibles en la información proporcionada. El autor indica que el adaptador se entrenó y evaluó con el modo de razonamiento (thinking) desactivado, y recomienda mantenerlo desactivado en producción.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla de chat compatible con la API de Chat Completions de OpenAI.
- Entrada de imagen y texto (pipeline `image-text-to-text`), con codificador de visión incluido en la conversión MLX.
- Agentes de programación y tareas de terminal: resolución de bugs, edición de código y ejecución de tareas de ingeniería de software dentro del harness `pi`.
- Uso de herramientas (tool calling) mediante el formato de Chat Completions; el adaptador reduce el número de llamadas a herramientas por tarea entre un 55 % y un 64 % frente al modelo base.
- Razonamiento multi-paso orientado a agentes; el modo de razonamiento (etiquetas think) existe en el modelo base pero el adaptador se entrenó con él desactivado.
- Capacidades multilingües no disponibles en la información proporcionada.

## Casos de uso

- Agente de programación local en macOS: servir el modelo con `mlx_lm.server` y conectarlo al harness `pi` mediante la API de Chat Completions (`"api": "openai-completions"`) para resolver tareas de ingeniería de software sin salir del equipo, aprovechando el entrenamiento específico del adaptador en Terminal-Bench y SWE-bench.
- Depuración de tests en repositorios locales: el modelo puede recibir el fallo de una suite de tests y proponer o aplicar la corrección, como en el ejemplo del autor (`Find out why the tests in tests/test_parser.py fail and fix the bug`), con menos llamadas a herramientas que el modelo base.
- Asistencia sobre capturas de terminal o pantalla: gracias al codificador de visión incluido, se le puede pasar una imagen de una terminal con un error y pedirle el diagnóstico, útil para soporte técnico o depuración remota.
- Automatización de tareas de shell en pipelines internos: el adaptador está optimizado para tareas de terminal y uso de herramientas, por lo que encaja en flujos de CI locales o scripts de mantenimiento que requieran un agente que ejecute comandos y corrija errores.
- Evaluación e investigación de RL para agentes: al publicarse junto al adaptador LoRA y a builds de varias cuantizaciones, sirve para reproducir los resultados del autor y comparar fidelidad de cuantización (por ejemplo, 8 bits con 99,1 % de coincidencia en el siguiente token frente a bf16 y KL de 0,0004).
- Prototipado offline en Apple Silicon: para desarrolladores que necesitan un modelo de 27B con visión y capacidades de agente en un Mac de 64 GB o más sin depender de servicios en la nube, con la build de 8 bits como opción más fiel a bf16.
- Generación de código asistida con imágenes: combinando entrada de imagen (diagramas, capturas de IDE) y generación de código, por ejemplo para reconstruir fragmentos de código a partir de una captura.

## Benchmarks y rendimiento

Resultados publicados por el autor del adaptador (harness-hub), con el modo de razonamiento desactivado y bajo el harness `pi`:

| Benchmark | Modelo base | Adaptador pi | Mejora |
|---|---|---|---|
| Terminal-Bench 2.1 | 39,5 % | 55,8 % | +16,3 puntos |
| SWE-bench Pro (hard 51) | 29,4 % | 62,7 % | +33,3 puntos |

Además, el autor reporta entre un 55 % y un 64 % menos de llamadas a herramientas por tarea en el adaptador frente al modelo base.

Fidelidad de las cuantizaciones MLX respecto a bf16 (publicada por netprojects):

| Build | Tamano | Mismo siguiente token que bf16 | KL frente a bf16 |
|---|---|---|---|
| MLX-6bit (recomendada) | 23,1 GB | 99,0 % | 0,0015 |
| MLX-8bit (esta build) | 30,0 GB | 99,1 % | 0,0004 |
| MLX-4bit | 16,3 GB | 95,6 % | 0,0201 |
| MLX-3bit | 13,8 GB | 91,4 % | 0,0884 |
| MLX-2.5bit | 11,8 GB | 85,5 % | 0,2363 |
| MLX-bf16 | 55,6 GB | referencia | referencia |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: 30,0 GB de pesos para la build de 8 bits; el autor recomienda Macs de 64 GB o más para esta build, dejando margen para macOS y prompts largos.
- Alternativas por memoria según el autor: 6 bits (23,1 GB) para 48 GB; 4 bits (16,5 GB) para 32 GB; 3 bits (13,1 GB) para 24 GB; 2,5 bits (11,5 GB) para 16 GB en modo ajustado (cerrando aplicaciones y con `sudo sysctl iogpu.wired_limit_mb=12800`).
- GPU: exclusivamente Apple Silicon (MLX). No hay soporte indicado para GPU NVIDIA/AMD en esta build; el autor publica builds GGUF paralelas para llama.cpp, Ollama y LM Studio.
- Opciones de despliegue: `mlx_lm.server` (servidor compatible con OpenAI, requiere mlx-lm >= 0.32.2), mlx-lm en Python, mlx-vlm >= 0.7.11 para entrada de imagen, LM Studio en modo MLX, y el harness `pi` como cliente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| netprojects/Qwen3.8-27B-pi-adapted-MLX-8bit | 27B (sin verificar) | no disponible | MLX, 8 bits, 30,0 GB | Apache 2.0 | Esta build; fidelidad 99,1 % vs bf16 |
| netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit | 27B (sin verificar) | no disponible | MLX, 6 bits, 23,1 GB | Apache 2.0 | Recomendada por el autor; fidelidad 99,0 % |
| netprojects/Qwen3.8-27B-pi-adapted-MLX-4bit | 27B (sin verificar) | no disponible | MLX, 4 bits, 16,3 GB | Apache 2.0 | Para Macs de 32 GB; fidelidad 95,6 % |
| netprojects/Qwen3.8-27B-pi-adapted-GGUF | 27B (sin verificar) | no disponible | GGUF (Q8_0 29,0 GB, Q6_K 22,4 GB, etc.) | Apache 2.0 | Para llama.cpp, Ollama y LM Studio |
| harness-hub/Qwen3.8-27B-pi-adapted | 27B (sin verificar) | no disponible | Adaptador LoRA original | Apache 2.0 | Modelo fuente del adaptador, sin cuantizar |
| Qwen/Qwen3.8-27B | 27B (sin verificar) | no disponible | Pesos originales | Apache 2.0 | Modelo base sin el ajuste para el agente pi |

## Limitaciones y advertencias

- El adaptador se entrenó y evaluó con el modo de razonamiento desactivado; el autor recomienda mantenerlo así. Activar las etiquetas think puede degradar el comportamiento esperado.
- El adaptador espera la API de Chat Completions (`"api": "openai-completions"`), no la API de Responses; usarlo con la API incorrecta puede romper el formato de herramientas.
- Esta build está limitada a Apple Silicon (MLX); no es directamente utilizable en GPU NVIDIA ni en servidores Linux con CUDA.
- Con 30,0 GB de pesos, la build de 8 bits no cabe en Macs de 32 GB o menos; para esos equipos hay que usar 4, 3 o 2,5 bits, con pérdida de fidelidad (KL de 0,0201, 0,0884 y 0,2363 respectivamente).
- Los benchmarks publicados (Terminal-Bench 2.1 y SWE-bench Pro) provienen del autor del adaptador y se midieron bajo el harness `pi`; no hay resultados independientes ni de benchmarks generales.
- Riesgo de alucinación y sesgos: no hay información específica publicada en la model card; aplican los riesgos habituales de un modelo de 27B ajustado con RL para tareas de agente.
- Idioma: la información de idiomas soportados no está disponible; no hay garantía documentada de rendimiento en castellano.
- El recuento de parámetros (27B) proviene del nombre del modelo y está sin verificar; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.8-27B y del adaptador original antes de desplegar en producción.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-8bit
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Build MLX 6 bits (recomendada): https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit
- Build MLX 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-4bit
- Build MLX 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-3bit
- Build MLX 2.5 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-2.5bit
- Build MLX bf16: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-bf16
- Adaptador LoRA MLX: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-adapter
- Builds GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-GGUF
- Repositorio del agente pi: https://github.com/earendil-works/pi
- Perfil del autor en Hugging Face: https://huggingface.co/netprojects
