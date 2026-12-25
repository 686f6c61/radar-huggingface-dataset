# netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-2.5bit

## Resumen

Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-2.5bit es una cuantización de 2,5 bits en formato MLX del modelo Qwen4-35B-A3B con el adaptador Hermes de Harness Hub fusionado en los pesos. Lo publica NetProjects el 22 de diciembre de 2026 y está pensado para ejecutarse en Apple Silicon. El adaptador original de Harness Hub ajusta Qwen4 para funcionar como modelo subyacente del agente Hermes de Nous Research en todos los niveles de esfuerzo de razonamiento (`low`, `high` y `xhigh`).

La relevancia de esta build es que comprime a 27,8 GB (frente al tamaño de los pesos BF16 originales, no indicado) manteniendo las rutas siempre activas (atención, atención lineal, expertos compartidos, hyper-connections) en 8 bits y los expertos enrutados en 2,5 bits, más una tabla n-gram de 12,8 GB en 4 bits que se puede mapear en memoria. Incluye entrada de texto e imagen, tool calling y la cabeza MTP (multi-token prediction). Según el autor, mantiene una concordancia top-1 del 77,4 % en texto y código y del 82,3 % en respuestas de chat respecto al modelo fusionado en BF16.

La build es un artefacto de despliegue, no un modelo nuevo: el modelo base es `harness-hub/Qwen4-35B-A3B-hermes-adapted`, que a su vez deriva de `Qwen/Qwen4-35B-A3B` de Alibaba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atención lineal, expertos compartidos, hyper-connections y cabeza MTP |
| Parametros totales | 35B nominales (según el nombre del modelo; dato no verificado) |
| Parametros activos | 3B nominales (según el nombre del modelo; dato no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | LayerFit MLX 2,5 bits: rutas siempre activas en 8 bits, expertos enrutados en 2,5 bits, tabla n-gram en 4 bits |
| Idiomas soportados | No disponibles (la model card no los detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors) |
| Tamano del repositorio | 27,8 GB |
| Bibliotecas y pipeline | mlx; image-text-to-text |
| Modelo base | harness-hub/Qwen4-35B-A3B-hermes-adapted (revisión 0f0d0679); Qwen/Qwen4-35B-A3B (revisión e45bb952) |
| Plataforma de ejecución | Apple Silicon (runtime Qwen4 de oMLX 0.8.5 vía Homebrew) |
| Descargas y likes | 60 descargas, 0 likes |
| Fecha de creación y actualización | 2026-12-22 y 2026-12-23 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos (MoE) con atención lineal, expertos compartidos y hyper-connections, y dispone de una cabeza MTP para decodificación multi-token. Esta build añade un adaptador LoRA entrenado por Harness Hub sobre 40 proyecciones de atención, fusionado mediante W + (alpha/r)·B·A en float32 sobre los pesos BF16 de Qwen4 (revisión e45bb952, con los pesos MTP actualizados).

La cuantización la realiza NetProjects con su receta LayerFit, que asigna más bits a las capas cuya sensibilidad medida es mayor y menos a las que no los necesitan. Los detalles concretos de entrenamiento del adaptador (datos, tokens, uso de RLHF o DPO) no aparecen en la información disponible.

## Capacidades

- Generación de texto y razonamiento conversacional multirrondo.
- Entrada de imágenes (pipeline image-text-to-text) junto con texto, lo que permite preguntas sobre imágenes.
- Tool calling estructurado (la model card indica que la build pasó una llamada de herramienta estructurada y el uso del resultado).
- Uso como modelo subyacente del agente Hermes en niveles de esfuerzo `low`, `high` y `xhigh`.
- Razonamiento multi-paso orientado a tareas de desarrollo y terminal (según métricas de SWE-bench Pro y Terminal-Bench 2.1 reportadas para el modelo sin cuantizar).
- Decodificación especulativa vía la cabeza MTP incluida en el modelo.
- Capacidades multilingües: no detalladas en la información disponible.

## Casos de uso

- Agente de programación local en un Mac: con 27,8 GB de pesos y soporte de tool calling y MTP, puede gestionar tareas de parcheo de código y uso de herramientas dentro del flujo del agente Hermes sin salir del equipo.
- Asistente de terminal y automatización de operaciones: el adaptador fue entrenado para la familia Terminal-Bench, por lo que encaja en tareas de ejecución de comandos y diagnóstico en entornos de desarrollo.
- Atención al cliente con contexto visual: el pipeline image-text-to-text permite adjuntar capturas o documentos escaneados en la conversación y responder a partir de ellos.
- Análisis de imágenes en equipos de fotografía o diseño: preguntas sobre las imágenes sin subir datos a servicios externos, aprovechando el despliegue local en Apple Silicon.
- Partición de contexto para Macs con menos memoria: las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX permiten descargar a SSD partes de la posición y de los expertos MoE, de modo que el modelo puede caber en máquinas más pequeñas con mayor latencia.
- Prototipado offline: el runner `run_qwen4.py` con `HF_HUB_OFFLINE=1` permite ejecutar inferencias sin conexión con dependencias fijadas (transformers 5.25.1, xgrammar 0.2.9, torch 2.15.0, torchvision 0.29.2).
- Despliegue en producción con llama.cpp: la variante GGUF paralela de NetProjects permite llevar el mismo modelo a entornos fuera de MLX, aunque esta build concreta es solo MLX.

## Benchmarks y rendimiento

Fidelidad respecto al modelo fusionado en BF16 (medida por el autor con los mismos token ids):

| Conjunto de prueba | Posiciones | Concordancia top-1 | KL media (top-64) |
|---|---|---|---|
| Texto y código (24 ventanas) | 7.488 | 77,4 % | 0,270 |
| Respuestas de chat (12 prompts) | 451 | 82,3 % | 0,345 |

Métricas del adaptador Hermes sobre el modelo sin cuantizar, reportadas por Harness Hub (no medidas por NetProjects en esta build):

| Benchmark | Ahorro de tokens de salida | Cambio de precisión (low / high / xhigh) |
|---|---|---|
| SWE-bench Pro | 24 a 29 % menos tokens de salida por intento resuelto | +2,6 / +2,6 / −0,7 puntos |
| Terminal-Bench 2.1 | 12 a 38 % menos tokens de salida | −1,0 / −5,0 / −1,5 puntos |

El autor indica explícitamente que no ha evaluado esta build cuantizada sobre esos benchmarks.

## Requisitos de hardware

- Plataforma objetivo: Apple Silicon (runtime MLX transformado por la librería MLX y el runtime Qwen4 de oMLX 0.8.5 instalado vía Homebrew).
- Pesos: 27,8 GB en disco; la tabla n-gram de 12,8 GB en 4 bits permite mapeo en memoria.
- Memoria unificada estimada para inferencia: no disponible en la información proporcionada, pero el tamaño de pesos suprimirá requisitos por debajo de unos 28 GB de memoria unificada si no se aplican offloads.
- Macs con menos memoria: la model card menciona las opciones de oMLX `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` para descargar a SSD y reducir la huella de memoria.
- GPU NVIDIA/A100/H100: no soportado por esta build; el autor proporciona una variante GGUF para llama.cpp.
- Latencia y throughput: no disponibles.
- Despliegue: oMLX 0.8.5 (servidor) o el runner offline incluido `run_qwen4.py`; dependencias pip indicadas en la model card.

## Comparativa con modelos similares

| Modelo | Bits / tamaño | Contexto | Licencia | Plataforma |
|---|---|---|---|---|
| Qwen4-35B-A3B hermes adapted LayerFit MLX 2.5-bit (este) | 2,5 bits, 27,8 GB | No disponible | Apache 2.0 | MLX / Apple Silicon |
| Qwen4-35B-A3B hermes adapted LayerFit MLX 3-bit | 3 bits | No disponible | Apache 2.0 | MLX / Apple Silicon |
| Qwen4-35B-A3B hermes adapted LayerFit MLX 4-bit | 4 bits | No disponible | Apache 2.0 | MLX / Apple Silicon |
| Qwen4-35B-A3B hermes adapted GGUF | GGUF (bits no especificados) | No disponible | Apache 2.0 | llama.cpp |
| Qwen4-35B-A3B (base, sin adaptador ni cuantizar) | BF16 | No disponible | Apache 2.0 | Varias |

El autor publica variantes de 2,5, 3, 4, 5, 6 y 8 bits en MLX y una GGUF, además de builds con otros adaptadores de Harness Hub (OpenCode y pi). No hay datos comparativos de precisión entre esas builds en la información disponible.

## Limitaciones y advertencias

- Cuantización agresiva: los expertos enrutados están en 2,5 bits, con una concordancia top-1 del 77,4 % en texto y código respecto al BF16; puede haber degradación notable en tareas de código o razonamiento largo no cubiertas por la prueba.
- La tabla n-gram de 12,8 GB en 4 bits puede suponer un lastre de memoria significativo en Macs pequeños si se carga en RAM y no se mapea.
- Solo funciona en Apple Silicon: no hay soporte para GPU NVIDIA, CUDA ni otros aceleradores en esta build.
- El autor no ha evaluado la build cuantizada en SWE-bench Pro ni Terminal-Bench 2.1; los ahorros de tokens reportados corresponden al modelo sin cuantizar.
- La licencia Apache 2.0 cubre Qwen4, el adaptador y la cuantización, pero NetProjects no está afiliado a Alibaba, Qwen, Harness Hub ni Nous Research; es necesario mantener el aviso de licencia y la atribución.
- Riesgo de alucinación habitual en modelos de lenguaje: la model card no reporta datos específicos.
- Idiomas soportados no disponibles; conviene verificar el comportamiento en español antes de producción.
- La etiqueta `harness-adapter` y la mención de Hermes Agent implican formato esperado por ese agente; usar fuera de ese flujo puede requerir ajustes de prompt.
- El recuento de parámetros del ID no está verificado; no se debe infiere tamaño de pesos ni VRAM a partir de él.
- "LayerFit" es una marca registrada de NetProjects; no está claro el alcance de uso del nombre de la receta en derivados.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-2.5bit
- Modelo adaptado base: https://huggingface.co/harness-hub/Qwen4-35B-A3B-hermes-adapted
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del agente Hermes: https://github.com/NousResearch/hermes-agent
- Repositorio de LayerFit: https://github.com/internet-projects/layerfit
- Guía de ejecución de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Build de referencia LayerFit MLX 2.5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-2.5bit
- Variante 3-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-3bit
- Variante 4-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit
- Variante 5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-5bit
- Variante 6-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-6bit
- Variante 8-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-8bit
- Variante GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF
- Adaptador OpenCode (MLX 4-bit): https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-4bit
- Adaptador OpenCode (GGUF): https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF
- Adaptador pi (MLX 4-bit): https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit
- Adaptador pi (GGUF): https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-GGUF
- Sitio de NetProjects: https://netprojects.com
