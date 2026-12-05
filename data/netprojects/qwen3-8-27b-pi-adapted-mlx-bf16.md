# netprojects/Qwen3.8-27B-pi-adapted-MLX-bf16

## Resumen

Qwen3.8-27B-pi-adapted-MLX-bf16 es una conversión a formato MLX (Apple Silicon) en precisión bf16 del adaptador LoRA publicado por harness-hub sobre el modelo base Qwen/Qwen3.8-27B. El adaptador original fue entrenado con aprendizaje por refuerzo (AsyncGRPO mediante TRL) para convertir el modelo en el motor del agente de programación pi, orientado a tareas de ingeniería de software y operaciones en terminal. Esta build concreta, mantenida por el usuario netprojects, fusiona el LoRA con el modelo base e incluye el codificador visual y la capa MTP (multi-token prediction) de Qwen, por lo que mantiene la modalidad image-text-to-text.

El modelo cuenta con 27.781.427.952 parámetros (~27,8 mil millones) y un repositorio de 55,6 GB en bf16. Es relevante porque demuestra que un ajuste fino con RL sobre un modelo de tamaño medio puede mejorar de forma sustancial el rendimiento en tareas agénticas de software: según los resultados publicados por harness-hub, Terminal-Bench 2.1 pasa del 39,5% al 55,8% y SWE-bench Pro (hard 51) del 29,4% al 62,7% respecto al modelo base, con un 55-64% menos de llamadas a herramientas por tarea.

La ficha corresponde a la variante de referencia en bf16, pensada para equipos con 128 GB de memoria unificada o más; el propio autor recomienda la build de 6 bits (23,1 GB) como equilibrio entre tamaño y fidelidad para la mayoría de Macs. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con capa MTP; adaptador LoRA fusionado sobre Qwen3.8-27B |
| Parametros totales | 27.781.427.952 (~27,8 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (esta build); el autor publica además 8-bit, 6-bit, 4-bit, 3-bit, 2.5-bit y un adaptador LoRA de 638 MB; también hay builds GGUF (IQ2_M, Q3_K_M, Q4_K_M, Q6_K, Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (bf16); existen builds GGUF en el mismo namespace |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B (revisión 3756181), un transformer multimodal con codificador de visión y una capa MTP (multi-token prediction) que se conserva en esta conversión. Sobre él, harness-hub entrenó un LoRA con aprendizaje por refuerzo usando AsyncGRPO en TRL, con el objetivo de optimizar el comportamiento del modelo como motor del agente de programación pi en tareas de ingeniería de software y terminal. El adaptador se fusionó con el modelo base (revisión e786f84) y el conjunto se convirtió a MLX con mlx-vlm.

El tokenizador y la plantilla de chat son los archivos originales de harness-hub, sin modificar, por lo que el vocabulario y el formato de llamadas a herramientas son idénticos a los de Qwen3.8-27B; las tool calls usan el formato XML de Qwen. El adaptador se entrenó y evaluó con el modo de razonamiento desactivado (thinking off) y con la API Chat Completions, no con la API Responses, un detalle relevante para el despliegue. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición del dataset.

## Capacidades

- Generación de texto y razonamiento en lenguaje natural.
- Comprensión de imágenes (pipeline image-text-to-text): capturas de pantalla, terminales y otros contenidos visuales, mediante mlx-vlm.
- Programación y tareas de ingeniería de software: localización de bugs, edición de código y ejecución de pruebas en entornos de terminal.
- Uso de herramientas (tool calling) en el formato XML de Qwen, integrable con agentes que consuman la API Chat Completions.
- Comportamiento agéntico multi-paso orientado a tareas de terminal, con reducción del número de llamadas a herramientas por tarea según los resultados publicados.
- Modo de razonamiento (etiquetas think) disponible en el modelo base, aunque el adaptador fue entrenado y evaluado con thinking off y se recomienda mantenerlo desactivado.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Agente de programación local en Mac: servir el modelo con `mlx_lm.server` y conectarlo al agente pi mediante la configuración `~/.pi/agent/models.json` con `"api": "openai-completions"`, de modo que el agente resuelva tareas como localizar y corregir tests fallidos sin salir del equipo.
- Corrección de bugs en producción: el adaptador está optimizado para SWE-bench Pro y Terminal-Bench, por lo que encaja en flujos donde hay que reproducir un fallo, inspeccionar el repositorio y aplicar un parche verificable.
- Automatización de operaciones en terminal: dado su entrenamiento en tareas de terminal con menos llamadas a herramientas, es adecuado para pipelines que ejecutan comandos, leen la salida y deciden el siguiente paso.
- Asistencia sobre capturas de pantalla: usando mlx-vlm, el modelo puede interpretar una imagen de una terminal o de una interfaz y responder qué error muestra o qué acción tomar, útil en soporte técnico interno.
- Desarrollo asistido con privacidad de datos: al ejecutarse íntegramente en Apple Silicon con MLX, permite trabajar sobre código propietario sin enviar nada a servicios externos.
- Evaluación de adaptadores agénticos: sirve como referencia bf16 para medir la degradación de las builds cuantizadas del mismo autor (6-bit, 8-bit, 4-bit, etc.) mediante las métricas de coincidencia de siguiente token y KL frente a bf16.
- Integración en LM Studio: el formato MLX es compatible con LM Studio en Mac, lo que facilita probar el modelo en un entorno gráfico antes de llevarlo a un pipeline automatizado.

## Benchmarks y rendimiento

Resultados publicados por harness-hub para el adaptador original, bajo el agente pi y con thinking off, frente al modelo base:

| Benchmark | Modelo base | Adaptador pi | Mejora |
|---|---|---|---|
| Terminal-Bench 2.1 | 39,5% | 55,8% | +16,3 puntos |
| SWE-bench Pro (hard 51) | 29,4% | 62,7% | +33,3 puntos |
| Llamadas a herramientas por tarea | referencia | 55-64% menos | reducción significativa |

Fidelidad de las builds MLX respecto a esta build bf16, según la model card:

| Build | Tamano | Mismo siguiente token que bf16 | KL vs bf16 |
|---|---|---|---|
| 6-bit (recomendada) | 23,1 GB | 99,0% | 0,0015 |
| 8-bit | 30,0 GB | 99,1% | 0,0004 |
| 4-bit | 16,3 GB | 95,6% | 0,0201 |
| 3-bit | 13,8 GB | 91,4% | 0,0884 |
| 2,5-bit (solo texto) | 11,8 GB | 85,5% | 0,2363 |
| bf16 (esta build) | 55,6 GB | referencia | referencia |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales para esta build.

## Requisitos de hardware

- Memoria: esta build bf16 ocupa 55,6 GB; el autor la sitúa en Macs de 128 GB como referencia. La descarga debe ser como máximo en torno al 60% de la memoria del equipo para dejar margen a macOS y a prompts largos.
- GPU: exclusivamente Apple Silicon (MLX). No está pensada para A100, H100 ni RTX 4090; para esas plataformas habría que usar las builds GGUF o el modelo base en otro formato.
- Consumer GPU: no aplica en el sentido habitual; en Macs, la build de 3 bits (13,1 GB) y la de 2,5 bits (11,5 GB) caben en equipos de 24 GB y 16 GB respectivamente, y la de 6 bits (23,1 GB) es la recomendada para 48 GB.
- Despliegue: mlx-lm (servidor compatible con OpenAI, `mlx_lm.server`), mlx-vlm para entrada de imágenes, LM Studio con soporte MLX y llama.cpp/Ollama con las builds GGUF equivalentes.
- Ajuste del sistema: en equipos justos de memoria, el autor sugiere `sudo sysctl iogpu.wired_limit_mb=12800` para permitir que la GPU use más memoria, con efecto hasta el reinicio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-pi-adapted-MLX-bf16 (esta ficha) | ~27,8 mil millones | no disponible | Agente de código y terminal, multimodal, formato MLX | Apache 2.0 | Hugging Face, builds MLX y GGUF |
| Qwen/Qwen3.8-27B (modelo base) | ~27,8 mil millones | no disponible | Modelo general multimodal | no disponible en la información | Hugging Face |
| harness-hub/Qwen3.8-27B-pi-adapted (adaptador original) | ~27,8 mil millones | no disponible | Mismo adaptador en formato original | Apache 2.0 | Hugging Face |
| Otras builds del mismo autor (6-bit, 8-bit, 4-bit, 3-bit, 2,5-bit) | ~27,8 mil millones | no disponible | Misma funcionalidad con distinta cuantización | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoría en la información proporcionada, por lo que la comparación de rendimiento se limita a la mejora frente al modelo base recogida en la sección anterior.

## Limitaciones y advertencias

- El adaptador fue entrenado y evaluado con thinking off; activar el modo de razonamiento puede degradar el comportamiento esperado en tareas agénticas.
- Está diseñado para la API Chat Completions; usar la API Responses puede romper la compatibilidad con el formato con el que fue entrenado.
- Build específica para Apple Silicon: no es ejecutable en GPUs NVIDIA o AMD sin recurrir a otras conversiones (GGUF u otros formatos).
- Las builds de baja cuantización pierden fidelidad de forma medible: la de 2,5 bits solo conserva el 85,5% de coincidencia de siguiente token y un KL de 0,2363 frente a bf16, lo que puede afectar a tareas de código sensibles.
- Riesgo de alucinación: no se documenta en la información disponible, pero es inherente a los modelos generativos; conviene verificar parches y comandos antes de aplicarlos en producción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento uniforme fuera del inglés.
- Longitud de contexto: no disponible, lo que impide planificar con precisión tareas sobre repositorios grandes.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen y del adaptador original antes de redistribuir.
- El modelo tiene 203 descargas y 0 likes en el momento de la consulta, y la información de la model card es limitada; trátese como una build de referencia más que como un producto con soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-bf16
- Adaptador original: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Build MLX de 6 bits (recomendada): https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit
- Build MLX de 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-8bit
- Build MLX de 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-4bit
- Build MLX de 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-3bit
- Build MLX de 2,5 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-2.5bit
- Adaptador LoRA para mlx-lm: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-adapter
- Builds GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-GGUF
- Repositorio del agente pi: https://github.com/earendil-works/pi
- Perfil del autor con el selector de builds para Mac: https://huggingface.co/netprojects
