# netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-3bit

## Resumen

Qwen4 35B A3B Hermes adapted LayerFit MLX 3-bit es una compilación cuantizada en formato MLX (3 bits) del modelo Qwen4 35B A3B de Qwen, con el adaptador Hermes de Harness Hub ya fusionado en los pesos. La publica NetProjects el 22 de diciembre de 2026 y está pensada exclusivamente para Apple Silicon. El resultado son 30,9 GB de pesos safetensors en un único repositorio, sin necesidad de cargar un adaptador aparte.

El adaptador Hermes ajusta el modelo base para funcionar como cerebro del agente Hermes de Nous Research en los tres niveles de esfuerzo de razonamiento (`low`, `high` y `xhigh`). Según Harness Hub, el modelo sin cuantizar reduce entre un 24词 y un 29 % los tokens de salida por intento resuelto en SWE-bench Pro, con una precisión dentro de los 3 puntos del modelo base. La cuantización LayerFit aplica 8 bits a las rutas siempre activas (atención, atención lineal, expertos compartidos y hyper-connections) y 3 bits a los expertos enrutados, lo que permite ejecutar un modelo MoE de 35B en Macs de gama alta.

La relevancia actual es doble: por un lado, demuestra que un MoE de 35B con cabeza MTP y capacidades de imagen puede comprimirse a 3 bits manteniendo un 85,2 % de acuerdo top-1 con el modelo BF16 fusionado; por otro, ofrece una vía práctica de despliegue de un agente de programación en hardware Apple Silicon con licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE de transformer con atención lineal, hyper-connections y cabeza MTP (según model card) |
| Parámetros totales | 35B (según nomenclatura del ID; recuento sin verificar) |
| Parámetros activos | 3B (según nomenclatura del ID "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 3 bits (LayerFit: rutas siempre activas a 8 bits, expertos enrutados a 3 bits, tabla n-gram de 12,8 GB a 4 bits y mapeable en memoria) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, librería `mlx`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4 35B A3B, un MoE de Qwen que en esta versión conserva la atención lineal, las hyper-connections, los expertos compartidos, la cabeza MTP (multi-token prediction) y la entrada de imagen. La model card no detalla el número de tokens de entrenamiento ni la composición del dataset del modelo base. El adaptador Hermes de Harness Hub (revisión `0f0d0679`) se fusionó en los pesos BF16 de Qwen4 (revisión `e45bb952`, con pesos MTP actualizados) aplicando W + (alpha/r)·B·A en float32 sobre las 40 proyecciones de atención que entrena.

La innovación principal es el método de cuantización LayerFit de NetProjects: asigna más bits donde la sensibilidad medida es mayor y menos donde no lo es. Las rutas siempre activas permanecen a 8 bits, los expertos enrutados bajan a 3 bits y la tabla n-gram de 12,8 GB a 4 bits. Frente a una cuantización uniforme de 3 bits del mismo tamaño, la model card reporta un acuerdo top-1 del 85,2 % frente a 60,2 % en texto y código (7.488 posiciones, KL media 0,107 frente a 0,866) y del 88,7 % frente a 73,4 % en respuestas de chat (451 posiciones, KL media 0,168 frente a 0,685). No se especifica si el adaptador Hermes empleó RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno.
- Entrada de imagen (pipeline `image-text-to-text`).
- Tool calling y function calling estructurado (validado por el autor con una llamada estructurada y uso del resultado).
- Razonamiento en tres niveles de esfuerzo (`low`, `high`, `xhigh`) gracias al adaptador Hermes.
- Comportamiento orientado a agentes de programación (Hermes Agent), con menos tokens de salida por intento.
- Cabeza MTP incluida para decodificación especulativa.
- Capacidades multilingües: no disponibles en la información facilitada.

## Casos de uso

- Agente de programación en local: el modelo está ajustado para el agente Hermes y reduce entre un 24词 y un 29 % los tokens de salida por intento en SWE-bench Pro, lo que abarata las sesiones largas de edición de código en un Mac.
- Despliegue en Apple Silicon de gama alta: con 30,9 GB de pesos y soporte de offload de PLE y expertos en oMLX, permite ejecutar un MoE de 35B en equipos con memoria unificada de 64 GB o superior.
- Automatización de terminal: el adaptador reporta entre un 12词 y un 38 % menos de tokens de salida en Terminal-Bench 2.1, útil para agentes que ejecutan comandos y leen salidas repetitivas.
- Asistente con entrada de imagen: al incluir visión, puede responder preguntas sobre capturas de pantalla o diagramas dentro de una conversación de código.
- Integración en pipelines con tool calling: el paquete se validó con llamada estructurada y uso del resultado, lo que permite orquestar APIs y herramientas desde un servidor oMLX local.
- Prototipado de agentes en investigación: la licencia Apache 2.0 y la disponibilidad de builds de 2,5 a 8 bits permiten comparar el impacto de la cuantización en tareas agénticas antes de pasar a producción.
- Evaluación de razonamiento con presupuesto variable: los niveles `low`, `high` y `xhigh` permiten ajustar el gasto de tokens según la dificultad de la tarea.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks propios del build cuantizado; los datos de Harness Hub corresponden al modelo sin cuantizar bajo Hermes.

| Benchmark | Condición | Cambio de precisión | Tokens de salida |
|---|---|---|---|
| SWE-bench Pro | `low` | +2,6 puntos | −24 a −29 % por intento resuelto |
| SWE-bench Pro | `high` | +2,6 puntos | −24 a −29 % por intento resuelto |
| SWE-bench Pro | `xhigh` | −0,7 puntos | −24 a −29 % por intento resuelto |
| Terminal-Bench 2.1 | `low` | −1,0 puntos | −12 a −38 % |
| Terminal-Bench 2.1 | `high` | −5,0 puntos | −12 a −38 % |
| Terminal-Bench 2.1 | `xhigh` | −1,5 puntos | −12 a −38 % |

Fidelidad de la cuantización frente al BF16 fusionado:

| Conjunto | Posiciones | Acuerdo top-1 LayerFit | KL media LayerFit | Top-1 3 bits uniforme | KL media 3 bits uniforme |
|---|---|---|---|---|---|
| Texto y código (24 ventanas) | 7.488 | 85,2 % | 0,107 | 60,2 % | 0,866 |
| Respuestas de chat (12 prompts) | 451 | 88,7 % | 0,168 | 73,4 % | 0,685 |

No se han publicado resultados de benchmarks del build cuantizado en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 30,9 GB de pesos; se recomienda al menos 48 GB de memoria unificada y, para mayor comodidad, 64 GB o más.
- GPU recomendadas: Apple Silicon de gama alta (M-series Pro/Max/Ultra); no es compatible con GPUs NVIDIA ni AMD por el formato MLX.
- Cabe en GPU de consumo: sí, en Macs con memoria unificada suficiente; el autor menciona que las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX permiten ejecutarlo en Macs más pequeños.
- Opciones de despliegue: oMLX 0.8.5 (instalación vía Homebrew) o el runner offline incluido `run_qwen4.py`; requiere `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0` y `torchvision==0.29.2`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4 35B A3B Hermes adapted LayerFit MLX 3-bit (este) | 35B / 3B activos (según ID) | no disponible | Apache 2.0 | MLX safetensors | Hugging Face, 88 descargas |
| Qwen4 35B A3B Hermes adapted LayerFit MLX 4-bit | 35B / 3B activos | no disponible | Apache 2.0 | MLX safetensors | Hugging Face (netprojects) |
| Qwen4 35B A3B Hermes adapted GGUF | 35B / 3B activos | no disponible | Apache 2.0 | GGUF | Hugging Face (netprojects) |
| Qwen4 35B A3B (base) | 35B / 3B activos | no disponible | Apache 2.0 | BF16 | Hugging Face (Qwen) |

## Limitaciones y advertencias

- La cuantización de 3 bits introduce pérdida de fidelidad: el 85,2 % de acuerdo top-1 implica que aproximadamente 1 de cada 7 posiciones difiere del modelo BF16 fusionado.
- Los datos de benchmarks son del modelo sin cuantizar según Harness Hub; el autor manifiesta explícitamente que no ha evaluado el build cuantizado.
- El recuento de parámetros del ID no está verificado.
- No hay información sobre idiomas soportados ni sobre sesgos conocidos.
- Riesgo de alucinación no cuantificado en la documentación: aplican las precauciones estándar de modelos conversacionales en tareas críticas.
- Dependencia de un entorno muy concreto: oMLX 0.8.5, versiones fijadas de `transformers`, `xgrammar` y `torch`; el paquete no es portable a otros runtimes sin trabajo adicional.
- Aunque la licencia es Apache 2.0, la model card aclara que el proyecto no está afiliado a Alibaba Group, al equipo Qwen, a Harness Hub ni a Nous Research; conviene revisar marcas (LayerFit es marca registrada de NetProjects).
- Despliegue limitado a Apple Silicon; no se puede ejecutar en servidores con GPUs NVIDIA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-3bit
- Modelo base fusionado: https://huggingface.co/harness-hub/Qwen4-35B-A3B-hermes-adapted
- Modelo Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Agente Hermes: https://github.com/NousResearch/hermes-agent
- Repositorio LayerFit: https://github.com/internet-projects/layerfit
- Guía de ejecución de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Build 2.5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-2.5bit
- Build 4-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit
- Build 5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-5bit
- Build 6-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-8bit
- Build GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF
- Adaptador OpenCode (MLX 4-bit): https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-4bit
- Adaptador OpenCode (GGUF): https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF
- Adaptador pi (MLX 4-bit): https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit
- Adaptador pi (GGUF): https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-GGUF
- Web de NetProjects: https://netprojects.com
