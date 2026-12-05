# netprojects/DaisyRose-27B-MLX-4bit

## Resumen

DaisyRose-27B-MLX-4bit es una cuantización en 4 bits para Apple Silicon del modelo RadixArk/DaisyRose-27B, publicada por el usuario netprojects. DaisyRose-27B es la versión entrenada con aprendizaje por refuerzo (RL) de Qwen3.8-27B, desarrollada por RadixArk, que conserva la arquitectura, el tokenizador, la plantilla de chat, la comprensión de imágenes y la ventana de contexto de 256K del modelo base, y que razona antes de responder por defecto. Esta conversión usa mlx-vlm e incluye el codificador de visión y la capa propia de predicción multi-token (MTP) del modelo original.

El modelo resuelve tareas de agente de horizonte largo, uso de herramientas y razonamiento complejo, y resulta relevante porque permite ejecutar un modelo de 27.781 millones de parámetros en Macs de memoria moderada (32 GB o más) mediante cuantización afín de 4 bits con grupo 64. El repositorio ocupa 16,3 GB y la model card indica que mantiene el 95,8 % de coincidencia en el siguiente token respecto a bf16, con una divergencia KL de 0,0207.

La ficha se centra en esta build de 4 bits, aunque la model card señala que existe una build más reciente (DaisyRose-27B-LayerFit-MLX-4bit) con bits elegidos por capa mediante LayerFit, y que esta build se mantiene en línea para configuraciones existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.8-27B, con capa MTP propia |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | 4 bits afín, grupo 64 (capas lineales); MTP también en 4 bits; existen builds de 2.5, 3, 6, 8 bits y bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repo de 16,3 GB |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3.8-27B, un transformer multimodal con comprensión de imágenes y contexto de 256K tokens, al que RadixArk aplicó únicamente aprendizaje por refuerzo (sin ajuste supervisado ni destilación) sobre aproximadamente 1.200 tareas de agente de horizonte largo. El modelo conserva el tokenizador, la plantilla de chat y el codificador de visión del base, y añade una capa de predicción multi-token (MTP) que actúa como modelo borrador para decodificación especulativa.

Esta build concreta convierte los pesos a MLX con mlx-vlm y cuantiza las capas lineales a 4 bits afín con grupo 64, incluyendo la capa MTP en `model-mtp.safetensors`. La model card reporta que cada token propuesto por MTP se verifica con el modelo completo; con decodificación greedy el texto coincide con la decodificación simple hasta un empate cercano, donde la comprobación por lotes puede redondear al otro lado y hacer divergir ligeramente respuestas largas.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento activado por defecto (el razonamiento aparece antes de la etiqueta de cierre think).
- Control del esfuerzo de razonamiento mediante `reasoning_effort` (`xhigh` por defecto, `medium`, `low`) y desactivación con `enable_thinking=False`.
- Comprensión de imágenes (pipeline image-text-to-text) mediante mlx-vlm.
- Llamada a herramientas en formato XML de Qwen (`<tool_call><function=...><parameter=...>`), que el servidor de mlx-lm devuelve como `tool_calls` de OpenAI.
- Capacidades de agente y razonamiento multi-paso, reforzadas por el entrenamiento en tareas de horizonte largo.
- Generación de código y resolución de tareas de ingeniería de software (según los benchmarks publicados por RadixArk).
- Decodificación especulativa integrada mediante la capa MTP.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Automatización de tareas de terminal y agentes de línea de comandos: el modelo está entrenado con RL sobre tareas de horizonte largo y obtiene 12,0 en Terminal Bench 4.1 frente a 5,6 del base, por lo que encaja en flujos que ejecutan comandos y corrigen errores de forma iterativa.
- Asistencia a la ingeniería de software: con 46,2 en DeepSWE v1.1 y 94,7 en SWE Bench Pro v2, puede integrarse en pipelines de revisión de parches y generación de código con verificación posterior.
- Agente con uso de herramientas: el soporte de tool calling en formato XML y su conversión a `tool_calls` de OpenAI permite conectarlo a orquestadores de agentes y APIs externas.
- Análisis de capturas y documentos visuales: al conservar el codificador de visión, puede responder preguntas sobre imágenes, como interpretar errores mostrados en una terminal.
- Razonamiento científico y matemático de alta dificultad: con 90,7 en GPQA Diamond y modo de pensamiento configurable, es adecuado para asistencia en investigación y resolución de problemas técnicos.
- Despliegue local en Mac para desarrollo y prototipado: con 16,3 GB de pesos y un pico de 17,1 GB con prompt de 8K tokens, cabe en Macs de 32 GB o más y permite trabajar sin conexión a servicios en la nube.
- Servidor local compatible con la API de OpenAI: `mlx_lm.server` expone el modelo en el puerto indicado, lo que facilita integrarlo en herramientas existentes.

## Benchmarks y rendimiento

Resultados publicados por RadixArk para los pesos originales en BF16/FP8, comparando DaisyRose-27B con Qwen3.8-27B:

| Benchmark | DaisyRose-27B | Qwen3.8-27B |
|---|---:|---:|
| Terminal Bench 4.1 | 12,0 | 5,6 |
| Terminal Bench 2.1 | 75,5 | 73,0 |
| DeepSWE v1.1 | 46,2 | 42,2 |
| SWE Bench Pro v2 | 94,7 | 91,3 |
| HLE (solo texto) | 34,3 | 33,9 |
| IFBench | 82,4 | 79,5 |
| GPQA Diamond | 90,7 | 89,2 |

Métricas de fidelidad de esta build de 4 bits frente a bf16, medidas por el publicador:

| Metrica | Valor |
|---|---|
| Coincidencia en el siguiente token con bf16 | 95,8 % |
| Divergencia KL frente a bf16 | 0,0207 |
| GSM8K (50 preguntas, thinking off, greedy) | 45/50 |
| Pico de memoria con prompt de 8K tokens | 17,1 GB |
| Bits por peso | 4,70 |
| Mac recomendado | 32 GB o más |

La model card indica que las pruebas de tool call, codigo, thinking y vision pasan en esta build (pass / 3/3 / 2/2 / pass).

## Requisitos de hardware

- VRAM (memoria unificada) estimada: 17,1 GB de pico con prompt de 8K tokens en texto; el repo pesa 16,3 GB.
- Mac recomendado: 32 GB o más, según el límite de memoria GPU por defecto de macOS (aproximadamente dos tercios de la RAM hasta 36 GB y tres cuartos por encima).
- En Macs de 24 GB puede funcionar elevando el límite de memoria GPU, por ejemplo `sudo sysctl iogpu.wired_limit_mb=27000` en un Mac de 32 GB, dejando varios GB para macOS y aplicaciones.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; esta build está pensada para Apple Silicon con MLX.
- Despliegue: `mlx-lm>=0.32.2` para texto y servidor compatible con OpenAI; `mlx-vlm>=0.7.11` para imagen; decodificación especulativa con `--draft-model` y `--draft-kind mtp`.
- Latencia y throughput: no disponible; la model card solo indica que MTP acelera la decodificación sin cifras concretas.
- Muestreo recomendado en modo pensamiento: temperatura 1,0, top_p 0,95, top_k 20, min_p 0.

## Comparativa con modelos similares

Comparativa entre las builds MLX del mismo modelo publicadas por netprojects:

| Build | Tamano | Bits por peso | Coincidencia con bf16 | KL vs bf16 | GSM8K (50) | Pico de memoria (8K) | Mac recomendado |
|---|---:|---:|---:|---:|---:|---:|---|
| 6 bits (recomendada) | 23,1 GB | 6,66 | 98,7 % | 0,0014 | 44/50 | 23,4 GB | 36 GB+ |
| 8 bits | 29,9 GB | 8,63 | 99,5 % | 0,0004 | 45/50 | 29,7 GB | 48 GB+ |
| 4 bits (esta build) | 16,3 GB | 4,70 | 95,8 % | 0,0207 | 45/50 | 17,1 GB | 32 GB+ |
| 3 bits | 13,8 GB | 3,91 | 92,1 % | 0,0814 | 43/50 | 14,6 GB | 24 GB+ |
| 2,5 bits | 11,8 GB | 3,65 | 87,6 % | 0,2138 | 42/50 | 13,8 GB | 24 GB+ |
| bf16 | 55,6 GB | 16 | referencia | – | – | 53,4 GB | 96 GB+ |

Comparación con modelos de la misma categoría (otras familias de 27B): no disponible en la información proporcionada.

## Limitaciones y advertencias

- Existe una build más reciente, DaisyRose-27B-LayerFit-MLX-4bit, con bits elegidos por capa mediante LayerFit; esta build se mantiene solo para configuraciones existentes.
- La cuantización a 4 bits reduce la fidelidad: 95,8 % de coincidencia en el siguiente token y KL de 0,0207 frente a bf16, con posible divergencia en respuestas largas al usar MTP con decodificación greedy.
- El modelo piensa por defecto, lo que consume tokens y latencia adicionales; en problemas difíciles hay que reservar espacio para el razonamiento.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información proporcionada; el modelo es de razonamiento y no incluye mecanismos de verificación de hechos.
- Idiomas soportados: no disponible; la model card no detalla cobertura multilingüe.
- La ventana de 256K tokens requiere más memoria que la medida con prompt de 8K; contextos largos pueden superar el límite de memoria GPU del Mac.
- mlx-vlm deja el pensamiento desactivado salvo que se pase `--enable-thinking`, a diferencia del comportamiento por defecto del modelo.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el archivo LICENSE del repositorio y las condiciones del modelo base RadixArk/DaisyRose-27B.
- Esta build está orientada exclusivamente a Apple Silicon con MLX; no es directamente utilizable en CUDA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/DaisyRose-27B-MLX-4bit
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Build LayerFit más reciente: https://huggingface.co/netprojects/DaisyRose-27B-LayerFit-MLX-4bit
- Build de 6 bits: https://huggingface.co/netprojects/DaisyRose-27B-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/DaisyRose-27B-MLX-8bit
- Build de 3 bits: https://huggingface.co/netprojects/DaisyRose-27B-MLX-3bit
- Build de 2,5 bits: https://huggingface.co/netprojects/DaisyRose-27B-MLX-2.5bit
- Build bf16: https://huggingface.co/netprojects/DaisyRose-27B-MLX-bf16
