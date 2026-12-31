# netprojects/Qwen3.8-27B-hermes-adapted-MLX-6bit

## Resumen

Este repositorio contiene una cuantización MLX de 6 bits del modelo Qwen3.8-27B adaptado con un LoRA de Hermes, fusionado y convertido para Apple Silicon. El autor es el usuario `netprojects`, que distribuye una familia completa de builds (2.5, 3, 4, 6 y 8 bits, además de bf16 y un adaptador LoRA standalone) a partir del adaptador publicado por `harness-hub`. El modelo base es Qwen3.8-27B de Qwen, y la adaptación LoRA fue entrenada con refuerzo (AsyncGRPO en TRL) para operar como el modelo detrás de Hermes Agent en tareas de ingeniería de software y terminal.

La relevancia de esta build concreta es que ofrece un equilibrio entre tamaño (23,1 GB) y fidelidad respecto a bf16 (98,5 % de coincidencia en el siguiente token, KL de 0,0015), lo que permite ejecutar un modelo de 27B con capacidades de agente y visión en Macs de 48 GB o más. El interés práctico está en el pipeline de cuantización para Apple Silicon y en el ajuste específico para agentes de código con bajo consumo de turnos y tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.8-27B) con capa MTP incluida; cuantización MLX afín de 6 bits, grupo 64 |
| Parametros totales | 27B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la ficha; el autor indica que Hermes Agent requiere al menos 64.000 tokens |
| Tipos de cuantizacion | 6 bits (esta build); la familia incluye 2.5, 3, 4, 6 y 8 bits, bf16 y adaptador LoRA |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, un transformer de 27B parámetros. Sobre él se fusionó el adaptador `harness-hub/Qwen3.8-27B-hermes-adapted` (revisión `09fb741`), un LoRA de rango 32 y alpha 64 entrenado con aprendizaje por refuerzo mediante AsyncGRPO en TRL, con checkpoint en el paso 160 de 1000 planificados. El objetivo del entrenamiento era convertir el modelo en el back-end de Hermes Agent para tareas de ingeniería de software y terminal. La conversión a MLX se realizó con `mlx-vlm` e incluye el codificador de visión y la capa MTP de Qwen.

La cuantización aplicada en esta build es afín de 6 bits con grupo de 64 sobre las capas lineales. Según las mediciones del autor, conserva el 98,5 % de coincidencia en el siguiente token respecto a bf16, con una divergencia KL de 0,0015 y 46/50 aciertos en GSM8K (50 preguntas). El adaptador fue entrenado y evaluado con el modo de pensamiento desactivado (etiquetas think desactivadas), por lo que el autor recomienda mantenerlo así en producción.

## Capacidades

- Generación de texto y razonamiento en modo conversacional.
- Capacidades de visión: el pipeline es `image-text-to-text` y la conversión incluye el codificador de visión.
- Agentes de código y terminal: el LoRA está entrenado específicamente para Hermes Agent en tareas de ingeniería de software.
- Razonamiento multi-paso y uso de herramientas dentro del bucle de agente (Hermes Agent).
- Modo de pensamiento (etiquetas think) disponible en el modelo base, aunque el adaptador se entrenó con él desactivado.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agente de ingeniería de software en local: servir el modelo con `mlx_lm.server` y conectarlo a Hermes Agent para resolver bugs y tareas de terminal. El adaptador reduce turnos y tokens generados respecto al base.
- Corrección de tests y depuración en repositorios: el modelo puede recibir el fallo de `pytest` y el contexto del repositorio (hasta 64.000 tokens) para localizar y corregir el error.
- Automatización de tareas de terminal: ejecución de comandos, interpretación de salidas y corrección iterativa dentro de un bucle de agente.
- Asistente de código con entrada de imágenes: al incluir el codificador de visión, puede analizar capturas de pantalla de errores o diagramas junto con el código.
- Desarrollo en Mac sin GPU dedicada: la build de 6 bits permite ejecutar un 27B con visión en equipos de 48 GB o más, sin depender de la nube.
- Evaluación y comparación de cuantizaciones: la familia de builds permite medir el impacto de 2.5 a 8 bits sobre la misma tarea con métricas de fidelidad y GSM8K.
- Servidor OpenAI-compatible local: integración con clientes que hablen la API de OpenAI mediante `mlx_lm.server`.

## Benchmarks y rendimiento

Resultados publicados por el autor del adaptador (Hermes Agent, modo de pensamiento desactivado):

| Benchmark | Base | Adaptado |
|---|---|---|
| SWE-bench Pro (hard 51) | 29,4 % | 43,1 % |
| Terminal-Bench 2.1 | 44,7 % | 58,8 % |

El adaptador usa menos del 40 % de los turnos del modelo base en las tareas que ambos resuelven y aproximadamente la mitad de tokens generados. Con el pensamiento desactivado iguala al base con pensamiento en esfuerzo máximo (xhigh), con 3,5–4,4 veces menos tokens.

Fidelidad de las cuantizaciones respecto a bf16:

| Build | Tamaño | Coincidencia siguiente token | KL vs bf16 | GSM8K (50) | Memoria pico, prompt 8K | RAM Mac sugerida |
|---|---|---|---|---|---|---|
| 6-bit (esta) | 23,1 GB | 98,5 % | 0,0015 | 46/50 | 23,4 GB | 36 GB+ |
| 8-bit | 30,0 GB | 99,2 % | 0,0004 | 45/50 | 29,7 GB | 48 GB+ |
| 4-bit | 16,3 GB | 96,1 % | 0,0192 | 43/50 | 17,1 GB | 32 GB+ |
| 3-bit | 13,8 GB | 91,7 % | 0,0824 | 45/50 | 14,6 GB | 24 GB+ |
| 2.5-bit | 11,8 GB | 85,4 % | 0,2461 | 44/50 | 13,8 GB | 24 GB+ |
| bf16 | 55,6 GB | referencia | referencia | 45/50 | 53,4 GB | 96 GB+ |

## Requisitos de hardware

- VRAM/RAM unificada estimada: 23,4 GB de pico con prompt de 8.000 tokens; el autor recomienda Macs de 36 GB o más (48 GB para margen cómodo).
- GPU recomendadas: Apple Silicon con memoria unificada; no está pensado para CUDA.
- Cabe en consumer GPU: sí, en Macs de 48 GB o más; en 32 GB usar la build de 4 bits; en 24 GB, la de 3 bits.
- Opciones de despliegue: `mlx-lm` (servidor OpenAI-compatible), `mlx-vlm`, LM Studio con backend MLX. Existe una familia GGUF paralela para llama.cpp, Ollama y LM Studio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-hermes-adapted MLX 6-bit (esta) | 27B | no disponible (≥64K para Hermes Agent) | SWE-bench Pro 43,1 %; Terminal-Bench 2.1 58,8 % | Apache 2.0 | Hugging Face, MLX |
| Qwen3.8-27B-hermes-adapted MLX 8-bit | 27B | no disponible | Igual tarea, mayor fidelidad (99,2 %) | Apache 2.0 | Hugging Face, MLX |
| Qwen3.8-27B (base) | 27B | no disponible | SWE-bench Pro 29,4 %; Terminal-Bench 2.1 44,7 % | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-hermes-adapted GGUF (Q6_K) | 27B | no disponible | Misma adaptación, formato GGUF | Apache 2.0 | Hugging Face, llama.cpp/Ollama |

## Limitaciones y advertencias

- El adaptador se entrenó y evaluó con el modo de pensamiento desactivado; activarlo puede degradar el comportamiento esperado.
- La cuantización de 6 bits introduce una divergencia pequeña pero no nula respecto a bf16 (KL 0,0015); para tareas sensibles a precisión conviene la build de 8 bits o bf16.
- El recuento de parámetros (27B) procede del nombre del modelo base y no está verificado.
- No se han publicado datos de idiomas soportados ni de sesgos.
- Riesgo de alucinación en tareas de código y terminal: el agente debe validar las acciones ejecutadas.
- Licencia Apache 2.0: permite uso comercial con atribución y avisos correspondientes.
- Requiere al menos 64.000 tokens de contexto para Hermes Agent; en Macs de 16–24 GB hay que recurrir a builds de menor precisión con pérdida de fidelidad notable (85,4 % en 2.5 bits).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador original: https://huggingface.co/harness-hub/Qwen3.8-27B-hermes-adapted
- Hermes Agent: https://github.com/NousResearch/hermes-agent
- Builds alternativas: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-8bit, https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-4bit, https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-3bit, https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-2.5bit, https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-bf16, https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-adapter
- Familia GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-GGUF
