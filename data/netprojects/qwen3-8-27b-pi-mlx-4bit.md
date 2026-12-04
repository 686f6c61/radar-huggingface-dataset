# netprojects/Qwen3.8-27B-pi-MLX-4bit

## Resumen

Qwen3.8-27B-pi-MLX-4bit es una cuantización a 4 bits en formato MLX del adaptador Qwen3.8-27B-pi-adapted, un LoRA entrenado por harness-hub sobre el modelo base Qwen/Qwen3.8-27B. El resultado es un modelo de 27.781 millones de parámetros (27,78 B) pensado para ejecutarse en Apple Silicon mediante la librería MLX, con visión integrada (pipeline image-text-to-text) y optimizado específicamente para actuar como motor del agente de programación pi (earendil-works/pi) en tareas de ingeniería de software y terminal.

El adaptador original se entrenó con aprendizaje por refuerzo (AsyncGRPO en TRL) para mejorar el comportamiento agéntico del modelo base: según el autor, bajo pi y con el modo thinking desactivado, Terminal-Bench 2.1 pasa del 39,5 % al 55,8 % y SWE-bench Pro (hard 51) del 29,4 % al 62,7 %, con entre un 55 % y un 64 % menos de llamadas a herramientas por tarea. Esta build concreta cuantiza las capas lineales a 4 bits afines con grupo de 64, ocupa 16,3 GB y conserva el codificador de visión y la capa MTP de Qwen.

Es relevante porque permite ejecutar localmente en un Mac de 32 GB un modelo de casi 28 B con capacidades de agente de código y visión, algo que hasta hace poco requería GPUs de datacenter. No obstante, el propio autor marca esta build como superada por una versión posterior con cuantización por capas (LayerFit), y recomienda la variante de 6 bits para un mejor equilibrio entre tamaño y fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen3.5 (tag `qwen3_5`), con codificador de visión y capa MTP; adaptador LoRA fusionado |
| Parametros totales | 27.781.427.952 (27,78 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afín (affine), grupo de 64, sobre capas lineales; existen builds del mismo autor en 2.5, 3, 6, 8 bits y bf16, además de GGUF (IQ2_M, Q3_K_M, Q4_K_M, Q6_K, Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`), 16,3 GB de repositorio |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B (revisión `3756181`), un transformer denso de 27,78 B parámetros de la familia Qwen3.5, al que se le fusionó el adaptador LoRA de harness-hub/Qwen3.8-27B-pi-adapted (revisión `e786f84`). La conversión a MLX se realizó con mlx-vlm e incluye tanto el codificador de visión como la capa MTP (multi-token prediction) de Qwen. En esta build las capas lineales se cuantizan a 4 bits con esquema afín y grupo de 64.

El adaptador original fue entrenado por harness-hub mediante aprendizaje por refuerzo con AsyncGRPO en TRL, con el objetivo de convertir el modelo en el motor del agente de programación pi sobre tareas de ingeniería de software y de terminal. El entrenamiento y la evaluación se hicieron con el modo thinking desactivado y con la API Chat Completions (no la Responses API), un detalle que condiciona el despliegue. La cuantización a 4 bits degrada ligeramente la fidelidad respecto a bf16: según la model card, conserva el 95,6 % de los siguientes tokens idénticos y presenta una divergencia KL de 0,0201 frente a bf16.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen3.8-27B.
- Generación y edición de código, con especial énfasis en tareas de ingeniería de software (resolución de bugs, parches, tests).
- Ejecución de tareas de terminal y uso de herramientas de línea de comandos dentro del agente pi.
- Tool calling / function calling, con un uso más eficiente de herramientas (55-64 % menos llamadas por tarea que el modelo base).
- Razonamiento agéntico multi-paso orientado a completar tareas de extremo a extremo.
- Capacidades de visión: pipeline image-text-to-text, con codificador visual incluido en la conversión MLX.
- Modo thinking disponible en el modelo base, aunque el adaptador fue entrenado y evaluado con thinking desactivado y se recomienda mantenerlo apagado.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Agente de programación local en Mac: servir el modelo con `mlx_lm.server` y conectarlo a pi mediante la API OpenAI-compatible para resolver tareas de reparación de bugs y escritura de parches sin enviar código a la nube, aprovechando que el adaptador está afinado exactamente para ese arnés.
- Automatización de tareas de terminal: el adaptador fue entrenado con Terminal-Bench 2.1, por lo que puede encadenar comandos, interpretar salidas y corregir errores en sesiones de shell dentro de un flujo agéntico.
- Revisión y corrección de tests en CI: el modelo puede recibir el fallo de una suite de tests y proponer el cambio de código necesario, integrándose en un pipeline que invoque el servidor local vía HTTP.
- Asistente de código en el editor con LM Studio: al estar disponible en formato MLX y con variantes GGUF, se puede cargar en LM Studio para autocompletado y chat sobre el repositorio local en un Mac de 32 GB.
- Análisis de capturas y diagramas junto a código: gracias al codificador de visión, puede recibir una imagen (por ejemplo, un error en pantalla o un diagrama de arquitectura) y razonar sobre ella con mlx-vlm.
- Prototipado de agentes de investigación: usar la variante de 6 bits o 8 bits para experimentar con flujos multi-paso y tool calling en local antes de escalar a infraestructura con GPU.
- Despliegue en estaciones de trabajo Apple para equipos pequeños: un Mac Studio de 64 GB o más puede servir la build de 8 bits (30 GB) como backend compartido para tareas de código del equipo.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los del adaptador original bajo pi, con thinking desactivado, comparando el modelo adaptado con el base:

| Benchmark | Modelo base | Adaptador pi | Mejora |
|---|---|---|---|
| Terminal-Bench 2.1 | 39,5 % | 55,8 % | +16,3 puntos |
| SWE-bench Pro (hard 51) | 29,4 % | 62,7 % | +33,3 puntos |
| Llamadas a herramientas por tarea | referencia | 55-64 % menos | reducción |

Fidelidad de la cuantización frente a bf16 (según la model card del autor):

| Build | Tamano | Siguiente token identico a bf16 | KL vs bf16 |
|---|---|---|---|
| 6 bits (recomendada) | 23,1 GB | 99,0 % | 0,0015 |
| 8 bits | 30,0 GB | 99,1 % | 0,0004 |
| 4 bits (esta build) | 16,3 GB | 95,6 % | 0,0201 |
| 3 bits | 13,8 GB | 91,4 % | 0,0884 |
| 2.5 bits | 11,8 GB | 85,5 % | 0,2363 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 16,3 GB de pesos; el autor recomienda que la descarga no supere el 60 % de la memoria del equipo, por lo que esta build encaja en Macs de 32 GB dejando margen para macOS y prompts largos.
- GPU recomendadas: Apple Silicon exclusivamente (MLX). El autor la sitúa en Macs de 32 GB; para 24 GB recomienda la build de 3 bits y para 16 GB la de 2.5 bits o el GGUF IQ2_M. No está pensada para GPUs NVIDIA o AMD en este formato.
- Cabe en GPU de consumo: sí, en Apple Silicon de 32 GB o más; en 24 GB solo con builds de menor precisión. No aplica a RTX 4090 ni similares por el formato MLX (para esas GPUs habría que usar la variante GGUF).
- Opciones de despliegue: `mlx-lm` (servidor OpenAI-compatible con `mlx_lm.server`), `mlx-vlm` para entrada de imágenes, LM Studio en modo MLX, y llama.cpp/Ollama/LM Studio con la variante GGUF del mismo autor.
- Latencia y throughput: no disponible. El autor solo indica que la build de 4 bits conserva el 95,6 % de los siguientes tokens respecto a bf16, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-pi-MLX-4bit (esta ficha) | 27,78 B | no disponible | Agente de código y terminal, visión, MLX 4 bits | Apache 2.0 | Hugging Face, 16,3 GB |
| Qwen3.8-27B-pi-adapted-MLX-6bit (mismo autor) | 27,78 B | no disponible | Misma tarea, mayor fidelidad (99,0 % vs bf16) | Apache 2.0 | Hugging Face, 23,1 GB |
| Qwen3.8-27B-pi-adapted-LayerFit-MLX-4bit (mismo autor, build posterior) | 27,78 B | no disponible | Misma tarea, cuantización por capas; sustituye a esta build | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (modelo base) | 27,78 B | no disponible | Modelo generalista sin adaptación agéntica | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Build superada: el propio autor indica que la versión LayerFit-MLX-4bit es la nueva build recomendada a este tamaño; esta se mantiene solo por compatibilidad con instalaciones existentes.
- Pérdida de fidelidad por cuantización: con 4 bits se pierde un 4,4 % de coincidencia en el siguiente token respecto a bf16 (KL 0,0201), lo que puede afectar a tareas de código sensibles a tokens exactos.
- Modo thinking: el adaptador se entrenó y evaluó con thinking desactivado; activarlo puede degradar el comportamiento para el que fue ajustado.
- API Chat Completions: el adaptador se entrenó con esa API, no con la Responses API; usar la API equivocada puede romper el formato de tool calling.
- Sesgos: no disponible en la información proporcionada; al heredar el modelo base Qwen, arrastra los sesgos de sus datos de entrenamiento.
- Riesgo de alucinación: no cuantificado en la información disponible; en tareas de código puede generar parches plausibles pero incorrectos, por lo que conviene validar con tests.
- Idiomas: no se especifican los idiomas soportados; la model card está en inglés y no documenta cobertura multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen y del adaptador original por si añaden restricciones adicionales.
- Dependencia de hardware Apple: el formato MLX no es portable a GPUs NVIDIA/AMD; para otros entornos hay que recurrir a la variante GGUF.
- Contexto: la longitud de contexto no está documentada en la información disponible, lo que dificulta planificar prompts largos en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-pi-MLX-4bit
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Build posterior recomendada (LayerFit 4 bits): https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-4bit
- Build de 6 bits recomendada por el autor: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-8bit
- Build de 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-3bit
- Build de 2.5 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-2.5bit
- Build bf16: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-bf16
- Adaptador LoRA para mlx-lm: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-adapter
- Variante GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-GGUF
- Repositorio del agente pi: https://github.com/earendil-works/pi
- Perfil del autor en Hugging Face: https://huggingface.co/netprojects
