# netprojects/Qwen3.8-27B-think-pi-adapted-MLX-8bit

## Resumen

Qwen3.8-27B-think-pi-adapted-MLX-8bit es una conversión a formato MLX (8 bits) del adaptador LoRA `harness-hub/Qwen3.8-27B-think-pi-adapted`, fusionado sobre el modelo base `Qwen/Qwen3.8-27B` y empaquetado por el usuario `netprojects` para su ejecución en Apple Silicon. El resultado es un modelo multimodal (image-text-to-text) de 27.781.427.952 parámetros (aproximadamente 27,8 mil millones) que conserva el codificador de visión y la capa MTP (multi-token prediction) del modelo original de Qwen.

El interés del modelo reside en su entrenamiento específico como agente de programación. El adaptador fue entrenado con aprendizaje por refuerzo (AsyncGRPO en TRL) dentro del agente de código `pi`, con el modo de razonamiento activado y un límite de salida de 32.768 tokens. Según la model card, este ajuste consigue resultados equivalentes a los del modelo base y del adaptador sin thinking en SWE-bench Pro y Terminal-Bench 2.1, pero con aproximadamente un 42% menos de tokens de salida en SWE-bench Pro (media) y un 35% menos en Terminal-Bench 2.1 (mediana).

Esta build concreta cuantiza las capas lineales a 8 bits (afín, grupo 64) y ocupa 30,0 GB en disco. Está pensada para Macs con 64 GB de memoria o más, y la propia model card la sitúa como la opción más fiel al bf16 original (99,1% de coincidencia en el siguiente token, KL de 0,0004), aunque recomienda la variante de 6 bits como equilibrio entre tamaño y fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con capa MTP, base Qwen3.8-27B; cuantización MLX afín de 8 bits (grupo 64) en capas lineales |
| Parametros totales | 27.781.427.952 (aproximadamente 27,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card solo menciona un límite de salida de 32.768 tokens usado en entrenamiento) |
| Tipos de cuantizacion | 8 bits (esta build); existen builds de 4 bits, 6 bits, LayerFit-MLX-4bit, GGUF (Q4_K_M, Q6_K) y adaptador LoRA MLX de 638 MB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx`; también hay GGUF en el ecosistema del autor |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.8-27B` (revisión `3756181`), un transformer multimodal con codificador de visión y una capa MTP (multi-token prediction) que se conserva en esta conversión. Sobre esa base se fusiona el adaptador LoRA `harness-hub/Qwen3.8-27B-think-pi-adapted` (revisión `c85fad6`), entrenado con aprendizaje por refuerzo mediante AsyncGRPO en TRL dentro del agente de código `pi`. El entrenamiento se realizó con el modo de razonamiento activado, un esfuerzo de razonamiento `xhigh` y un tope de salida de 32.768 tokens; se publicó el checkpoint del paso 90, elegido entre los pasos 70, 90, 120 y 150.

La conversión a MLX se hizo con `mlx-vlm`, incluyendo el codificador de visión y la capa MTP. En esta build las capas lineales se cuantizan a 8 bits en modo afín con grupo de 64. El tokenizador y la plantilla de chat son los archivos originales de harness-hub, sin modificar, por lo que mantienen el mismo vocabulario y formato de tool-calls que el modelo base. La model card reporta que esta build conserva el 99,1% de coincidencia en el siguiente token respecto a bf16, con una divergencia KL de 0,0004, y obtiene 44/50 en GSM8K (50 preguntas) con un pico de memoria de 29,7 GB para un prompt de 8K tokens.

## Capacidades

- Generación de texto y razonamiento con modo thinking activado (etiquetas think), entrenado específicamente para razonar antes de responder.
- Capacidades de agente de código: resolución de tareas de ingeniería de software, depuración y edición de ficheros dentro del agente `pi`.
- Tool calling y function calling, con el mismo formato que el modelo base Qwen3.8-27B.
- Razonamiento multi-paso y ejecución de tareas de terminal (Terminal-Bench).
- Procesamiento de imágenes (pipeline image-text-to-text), incluyendo capturas de pantalla y salidas de terminal, mediante `mlx-vlm`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Integración con LM Studio (MLX), `mlx-lm` y `mlx-vlm`.

## Casos de uso

- Agente de programación local en Mac: servir el modelo con `mlx_lm.server` y conectarlo a `pi` mediante la API compatible con OpenAI (Chat Completions) para resolver tareas de depuración y edición de código sin enviar datos a la nube.
- Depuración de tests fallidos: el modelo puede recibir el contenido de un fichero de tests y el error de ejecución, razonar sobre la causa y proponer un parche, como ilustra el ejemplo de la model card con `tests/test_parser.py`.
- Automatización de tareas de terminal: con Terminal-Bench como referencia, el modelo puede interpretar la salida de comandos y encadenar pasos para completar tareas de administración o build.
- Análisis de capturas de pantalla: mediante `mlx-vlm`, el modelo puede describir errores mostrados en una terminal o en una interfaz gráfica y sugerir la corrección.
- Asistente de código en LM Studio: cargar la build MLX en LM Studio para disponer de un asistente de razonamiento y código con contexto largo en un equipo Apple Silicon.
- Generación de código con formato de tool-calls: integrar el servidor local en pipelines internos que esperen la API de Chat Completions de OpenAI, aprovechando el formato de herramientas del modelo base.
- Prototipado de agentes con razonamiento eficiente: usar el modelo cuando se prioriza reducir el número de tokens de razonamiento generados, gracias a la reducción reportada del 35-42% frente al adaptador sin thinking.

## Benchmarks y rendimiento

Resultados publicados por harness-hub, con thinking activado y un intento por tarea:

| Benchmark | Qwen3.8-27B, thinking | pi-adapted, thinking | think-pi |
|---|---|---|---|
| SWE-bench Pro (hard 51) | 74,5% | 74,5% | 76,5% |
| Terminal-Bench 2.1 (87 tareas) | 60,9% | 59,8% | 57,5% |

La model card indica que las diferencias entre los tres no son significativas y que think-pi alcanza resultados equivalentes con aproximadamente un 42% menos de tokens de salida en SWE-bench Pro (media) y un 35% menos en Terminal-Bench 2.1 (mediana) frente a pi-adapted con thinking.

Métricas de fidelidad de la cuantización (build de 8 bits):

| Métrica | Valor |
|---|---|
| Coincidencia con bf16 en el siguiente token | 99,1% |
| KL frente a bf16 | 0,0004 |
| GSM8K (50 preguntas) | 44/50 |
| Pico de memoria con prompt de 8K tokens | 29,7 GB |
| Memoria de Mac sugerida | 48 GB o más |

## Requisitos de hardware

- Memoria de Mac sugerida por el autor: 48 GB o más para esta build de 8 bits; la tabla de selección la recomienda para equipos de 64 GB en adelante.
- Pico de memoria medido: 29,7 GB con un prompt de 8K tokens.
- Tamaño en disco: 30,0 GB.
- Cabe en Apple Silicon con memoria unificada; no está pensada para GPUs NVIDIA ni para hardware x86.
- Opciones de despliegue: `mlx-lm` (servidor compatible con OpenAI), `mlx-vlm` para imágenes, LM Studio en modo MLX y el agente `pi` como cliente.
- Versiones mínimas indicadas: `mlx-lm>=0.32.2` y `mlx-vlm>=0.7.11`; Node.js 22.19 o superior para `pi`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-think-pi-adapted-MLX-8bit (esta build) | 27,8 B | no disponible | 8 bits MLX | Apache 2.0 | Hugging Face, MLX |
| netprojects/Qwen3.8-27B-think-pi-adapted-MLX-6bit | 27,8 B | no disponible | 6 bits MLX | Apache 2.0 | Hugging Face, MLX; recomendada por el autor |
| netprojects/Qwen3.8-27B-think-pi-adapted-MLX-4bit | 27,8 B | no disponible | 4 bits MLX | Apache 2.0 | Hugging Face, MLX; para Macs de 32 GB |
| netprojects/Qwen3.8-27B-think-pi-adapted-GGUF | 27,8 B | no disponible | Q4_K_M, Q6_K | Apache 2.0 | Hugging Face, llama.cpp/Ollama/LM Studio |
| harness-hub/Qwen3.8-27B-think-pi-adapted (adaptador original) | 27,8 B (base) | no disponible | LoRA sin cuantizar | Apache 2.0 | Hugging Face |

Las diferencias entre builds se limitan a la cuantización y al formato; los benchmarks de agente publicados corresponden al adaptador original y no se han medido de forma independiente sobre esta conversión MLX.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado con thinking activado; desactivarlo puede degradar el rendimiento en tareas de agente.
- El límite de salida usado en entrenamiento es de 32.768 tokens; configurar un `maxTokens` menor puede truncar el razonamiento en tareas largas.
- El adaptador se entrenó y evaluó a través de la API Chat Completions, no de la API Responses; usar la API incorrecta puede romper el formato de tool-calls.
- Las diferencias de benchmark frente al modelo base no son estadísticamente significativas según el autor; el beneficio principal es la reducción de tokens de razonamiento, no una mejora de precisión.
- Solo está disponible para Apple Silicon mediante MLX; no hay build oficial para CUDA en esta ficha.
- Riesgo de alucinación y sesgos: no se documentan en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar el comportamiento multilingüe.
- Licencia Apache 2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B y del adaptador original.
- La model card cita la etiqueta de cierre think en los ejemplos de generación; el texto de razonamiento se emite antes de la respuesta final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-8bit
- Adaptador original: https://huggingface.co/harness-hub/Qwen3.8-27B-think-pi-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Build de 6 bits: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-6bit
- Build de 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-4bit
- Build GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-GGUF
- Adaptador LoRA MLX: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-adapter
- Repositorio del agente pi: https://github.com/earendil-works/pi
- Perfil del autor: https://huggingface.co/netprojects
