# netprojects/Qwen3.8-27B-pi-adapted-MLX-4bit

## Resumen

Qwen3.8-27B-pi-adapted-MLX-4bit es una cuantización en 4 bits (afín, grupo 64) en formato MLX del adaptador LoRA `harness-hub/Qwen3.8-27B-pi-adapted` fusionado sobre el modelo base `Qwen/Qwen3.8-27B`. La publica el usuario netprojects y está pensada específicamente para Apple Silicon, con el codificador de visión y la capa MTP de Qwen incluidas en la conversión mediante mlx-vlm. El adaptador original fue entrenado por harness-hub con aprendizaje por refuerzo (AsyncGRPO en TRL) para funcionar como el modelo detrás del agente de programación pi en tareas de ingeniería de software y terminal.

La relevancia de esta build concreta es práctica: ofrece un modelo de 27B multimodales (texto e imagen) ejecutable en Macs de 32 GB de memoria unificada, con una pérdida de fidelidad medida frente a bf16 de un 95,6 % de coincidencia en el siguiente token y un KL de 0,0201. El autor advierte de que existe una build LayerFit-MLX-4bit con un KL un 38 % menor que esta, por lo que esta versión se mantiene únicamente por compatibilidad con instalaciones existentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (basado en Qwen/Qwen3.8-27B) con fusión de LoRA, cuantización MLX afín de grupo 64; incluye codificador de visión y capa MTP |
| Parámetros totales | 27B (denominación del modelo base; recuento no verificado en esta build) |
| Parámetros activos | No aplica (modelo denso; no se indica MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4 bits MLX (afín, group 64); el autor publica variantes de 2,5, 3, 4, 6 y 8 bits, además de bf16 y adaptador LoRA |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B (revisión `3756181`), al que se fusiona el adaptador LoRA `harness-hub/Qwen3.8-27B-pi-adapted` (revisión `e786f84`) y se convierte a MLX con mlx-vlm, conservando el codificador de visión y la capa MTP (multi-token prediction) de Qwen. En esta build las capas lineales se cuantizan a 4 bits con cuantización afín y grupo de 64, lo que reduce el repositorio a 16,3 GB frente a los 55,6 GB de la versión bf16.

El adaptador fue entrenado por harness-hub con aprendizaje por refuerzo (AsyncGRPO implementado en TRL) para actuar como el modelo de soporte del agente de programación pi (earendil-works/pi) en tareas de ingeniería de software y de terminal. Según los resultados publicados por el autor del adaptador, con el modo de razonamiento desactivado, el rendimiento pasa del 39,5 % al 55,8 % en Terminal-Bench 2.1 y del 29,4 % al 62,7 % en SWE-bench Pro (hard 51) respecto al modelo base, con entre un 55 % y un 64 % menos de llamadas a herramientas por tarea. Los detalles del método, datos de entrenamiento y resultados completos están en la ficha del adaptador original.

El autor publica métricas de fidelidad de la cuantización: esta build de 4 bits alcanza un 95,6 % de coincidencia en el siguiente token con respecto a bf16 y un KL de 0,0201, frente al 99,0 % / 0,0015 de la de 6 bits y el 99,1 % / 0,0004 de la de 8 bits.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de texto e imagen, pipeline image-text-to-text).
- Programación y tareas de ingeniería de software: el adaptador está especializado en edición de código, depuración y resolución de incidencias en repositorios.
- Ejecución de tareas de terminal y uso de herramientas, con reducción medida de llamadas a herramientas por tarea frente al modelo base.
- Soporte de conversaciones multiturno mediante plantilla de chat (Chat Completions API).
- Uso como motor de agentes: integración documentada con el agente pi vía servidor compatible con OpenAI de mlx-lm.
- Capacidad de predicción multi-token (capa MTP de Qwen incluida en la conversión), con potencial para decodificación especulativa.
- Modo de razonamiento configurable mediante etiquetas think; el adaptador fue entrenado y evaluado con el razonamiento desactivado (`enable_thinking: false`).

## Casos de uso

- Agente de programación local en Mac: servir el modelo con `mlx_lm.server` en el puerto 8000 y conectarlo al agente pi mediante Chat Completions; el adaptador fue entrenado específicamente para el bucle de herramientas de pi en tareas de terminal.
- Resolución automática de incidencias en repositorios: localizar pruebas que fallan, diagnosticar la causa y aplicar el parche, tarea sobre la que se midió el salto en SWE-bench Pro (29,4 % a 62,7 %).
- Automatización de tareas de terminal en equipos de desarrollo: el adaptador reduce entre un 55 % y un 64 % las llamadas a herramientas frente al modelo base, lo que abarata y acelera cada paso del agente.
- Asistencia de código multimedia: al conservar el codificador de visión, puede recibir capturas de pantalla de errores, diagramas o interfaces y responder sobre ellos.
- Desarrollo offline en portátil: con 16,3 GB de pesos cabe en Macs de 32 GB con margen para macOS y prompts largos, lo que permite trabajar sin conexión a servicios en la nube.
- Prototipado de agentes con API compatible con OpenAI: cualquier framework que hable Chat Completions puede apuntar al servidor local, útil para evaluar flujos de herramientas antes de moverlos a producción.
- Inferencia de bajo consumo en Apple Silicon: la cuantización a 4 bits reduce a aproximadamente la tercera parte el tamaño de bf16 y aprovecha la memoria unificada del chip.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los del adaptador original (evaluados con el agente pi y el razonamiento desactivado):

| Benchmark | Modelo base | Adaptador pi | Mejora |
|---|---|---|---|
| Terminal-Bench 2.1 | 39,5 % | 55,8 % | +16,3 puntos |
| SWE-bench Pro (hard 51) | 29,4 % | 62,7 % | +33,3 puntos |
| Llamadas a herramientas por tarea | Referencia | 55-64 % menos | -55 % a -64 % |

Además, el autor publica métricas de fidelidad de cuantización de esta build:

| Build | Tamaño | Coincidencia con bf16 en siguiente token | KL frente a bf16 |
|---|---|---|---|
| MLX-6bit (recomendada) | 23,1 GB | 99,0 % | 0,0015 |
| MLX-8bit | 30,0 GB | 99,1 % | 0,0004 |
| MLX-4bit (esta build) | 16,3 GB | 95,6 % | 0,0201 |
| MLX-3bit | 13,8 GB | 91,4 % | 0,0884 |
| MLX-2.5bit | 11,8 GB | 85,5 % | 0,2363 |
| MLX-bf16 | 55,6 GB | Referencia | Referencia |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- Memoria: los pesos ocupan 16,3 GB; el autor recomienda esta build para Macs de 32 GB (orientación general de mantener la descarga por debajo del 60 % de la memoria para dejar espacio a macOS y a prompts largos).
- Alternativas por memoria: Macs de 16 GB pueden usar las builds de 2,5 bits (11,5 GB) o GGUF IQ2_M (10,2 GB) como ajuste extremo; Macs de 24 GB, la de 3 bits (13,1 GB) o Q3_K_M; Macs de 48 GB, la de 6 bits (23,1 GB, recomienda el autor); Macs de 64 GB o más, la de 8 bits (30,0 GB) o Q8_0.
- Plataforma: exclusivamente Apple Silicon (MLX). El autor publica builds GGUF equivalentes para llama.cpp, Ollama y LM Studio.
- Despliegue: `mlx-lm.server` (API compatible con OpenAI, requiere mlx-lm 0.32.2 o superior), `mlx-lm` y `mlx-vlm` desde Python, LM Studio con backend MLX y el agente pi.
- Configuración recomendada por el autor: plantilla de chat con `enable_thinking: false` y API `openai-completions` en la configuración de pi (no la Responses API).
- En 16 GB existe la opción de ampliar la memoria cableada de la GPU con `sudo sysctl iogpu.wired_limit_mb=12800`, con efecto hasta el reinicio y cerrando otras aplicaciones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Build | Tamaño | Peso objetivo | Fidelidad frente a bf16 (KL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-pi-adapted-MLX-4bit (esta build) | 16,3 GB | Macs de 32 GB | 0,0201 | Apache 2.0 | Público en Hugging Face |
| Qwen3.8-27B-pi-adapted-LayerFit-MLX-4bit (sucesora) | Aproximadamente igual | Macs de 32 GB | ~38 % menor que el 4-bit plano | Apache 2.0 | Público en Hugging Face; recomendada por el autor |
| Qwen3.8-27B-pi-adapted-MLX-6bit | 23,1 GB | Macs de 48 GB | 0,0015 | Apache 2.0 | Público en Hugging Face |
| Qwen3.8-27B-pi-adapted-MLX-bf16 | 55,6 GB | Macs de 128 GB | Referencia | Apache 2.0 | Público en Hugging Face |
| Qwen3.8-27B-pi-adapted-GGUF (Q4_K_M) | 16,8 GB | Macs de 32 GB y GPUs con llama.cpp | No disponible | Apache 2.0 | Público en Hugging Face |

No se dispone de datos de modelos de otros fabricantes de tamaño comparable en la información proporcionada.

## Limitaciones y advertencias

- Build superada: el autor indica explícitamente que la LayerFit-MLX-4bit tiene un error KL un 38 % menor con un tamaño similar; esta versión solo se mantiene por compatibilidad.
- La cuantización a 4 bits reduce la fidelidad al modelo original (95,6 % de coincidencia en siguiente token; KL 0,0201), con el mayor riesgo en generaciones largas y tareas sensibles a detalles.
- El adaptador se entrenó y evaluó con el razonamiento desactivado; el autor insiste en mantenerlo apagado y usar Chat Completions API, no la Responses API.
- Contexto máximo e idiomas soportados no están documentados en la ficha de esta build.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los modelos base y del adaptador original.
- Riesgo de alucinación en tareas de agente: al ejecutar acciones sobre terminal y código, conviene supervisar los parches y comandos generados antes de aplicarlos.
- Requiere hardware Apple Silicon y la librería MLX; con otras plataformas hay que usar las builds GGUF.
- El recuento de parámetros (27B) procede del nombre del modelo base y no ha sido verificado por el autor de esta build.
- Sesgos específicos: no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-4bit
- Modelo base: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Sucesora recomendada (LayerFit 4-bit): https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-4bit
- Builds alternativas del autor (6, 8, 3, 2.5 bits, bf16, adaptador y GGUF): https://huggingface.co/netprojects
- Repositorio del agente pi: https://github.com/earendil-works/pi
