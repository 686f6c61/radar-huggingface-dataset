# netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-4bit

## Resumen

Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-4bit es una compilación cuantizada a 4 bits en formato MLX del modelo Qwen4-35B-A3B, con el adaptador OpenCode de Harness Hub ya fusionado en los pesos. Lo publica NetProjects el 22 de diciembre de 2026 y está pensado para ejecutarse en Apple Silicon (chips M de Apple) mediante el runtime oMLX. El adaptador ajusta el modelo base para que funcione como el motor detrás del agente de programación OpenCode en todos los niveles de esfuerzo de razonamiento (`low`, `high` y `xhigh`), sin necesidad de cargar un adaptador separado.

El modelo base es un Mixture-of-Experts (MoE) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura A3B. La cuantización LayerFit de NetProjects mantiene en 8 bits las rutas siempre activas (atención, atención lineal, expertos compartidos y hyper-connections) y reduce a 4 bits los expertos enrutados, con una tabla n-gram de 12,8 GB también en 4 bits y mapeable en memoria. El repositorio ocupa 35,2 GB e incluye entrada de texto e imagen, tool calling y la cabeza MTP.

Su relevancia radica en que permite ejecutar un modelo MoE de 35B con capacidades de agente de programación en equipos Apple Silicon con memoria unificada, manteniendo una alta fidelidad respecto al modelo BF16 fusionado (90,4 % de acuerdo top-1 en texto y código, 94,2 % en respuestas de chat).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atención lineal y hyper-connections; cabeza MTP incluida |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (aproximadamente, según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits en expertos enrutados y tabla n-gram; 8 bits en rutas siempre activas (atención, atención lineal, expertos compartidos, hyper-connections) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (4 bits) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con atención lineal y hyper-connections, e incluye una cabeza MTP (multi-token prediction). El adaptador OpenCode de Harness Hub se fusionó sobre los pesos BF16 de Qwen4 (revisión `e45bb952`, con pesos MTP actualizados) mediante la operación W + (alpha/r)·B·A en float32 para las 40 proyecciones de atención que entrena. Según Harness Hub, el adaptador reduce entre un 24 y un 34 % los tokens de salida por intento resuelto en SWE-bench Pro y entre un 30 y un 45 % en Terminal-Bench 2.1, con variaciones de precisión de −2,6 / −2,6 / +1,3 puntos en low / high / xhigh (SWE-bench Pro) y −3,0 / −1,4 / +2,4 puntos (Terminal-Bench 2.1).

La cuantización LayerFit de NetProjects asigna más bits a las capas con mayor sensibilidad medida y menos a las menos sensibles. Las rutas siempre activas permanecen en 8 bits, los expertos enrutados en 4 bits y la tabla n-gram de 12,8 GB en 4 bits con soporte de memory-mapping. Frente al modelo BF16 fusionado, la compilación cuantizada logra un 90,4 % de acuerdo top-1 y una KL media (top-64) de 0,043 en texto y código (24 ventanas, 7.488 posiciones), y un 94,2 % de acuerdo top-1 con KL media de 0,064 en respuestas de chat (12 prompts, 451 posiciones). No se detallan el número de tokens de entrenamiento ni la composición del dataset del modelo base.

## Capacidades

- Generación de texto y razonamiento en múltiples niveles de esfuerzo (`low`, `high`, `xhigh`).
- Generación y edición de código orientada a agentes de programación (adaptado específicamente para OpenCode).
- Entrada de imagen (pipeline image-text-to-text).
- Tool calling y function calling estructurado.
- Uso de resultados de herramientas en flujos multi-paso.
- Cabeza MTP (multi-token prediction) incluida para decodificación especulativa.
- Capacidades multilingües: no disponible.
- Etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Agente de programación en local sobre Apple Silicon: el adaptador OpenCode está entrenado para operar como motor de OpenCode en los tres niveles de esfuerzo, reduciendo tokens de salida por tarea resuelta entre un 24 y un 45 % según los datos de Harness Hub.
- Automatización de tareas de terminal y CI/CD: el modelo puede invocar herramientas de shell y encadenar pasos multi-paso, adecuado para Terminal-Bench 2.1 y flujos de agente con tool calling.
- Asistente de código con entrada de imagen: al soportar image-text-to-text, puede analizar capturas de pantalla de errores, diagramas o interfaces para generar parches o explicaciones.
- Revisión y refactorización de código en entornos con memoria unificada limitada: la cuantización 4-bit con expertos en 4 bits y rutas activas en 8 bits permite cargar un MoE de 35B en equipos con menos memoria que un BF16 completo.
- Servicio de inferencia local con oMLX: se puede servir mediante oMLX 0.8.5 o el runner offline incluido `run_qwen4.py`, con opciones de offload a SSD (`qwen4_ple_ssd_offload`) y de expertos MoE (`moe_expert_offload_enabled`) para Macs más pequeños.
- Evaluación de adaptadores de agente: al estar fusionado el adaptador OpenCode, sirve como referencia para comparar el comportamiento del modelo con y sin adaptador en tareas de SWE-bench Pro y Terminal-Bench 2.1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del build cuantizado en la información disponible. Los datos del adaptador OpenCode (medidos por Harness Hub sobre el modelo sin cuantizar) son los siguientes:

| Benchmark | Nivel de esfuerzo | Cambio en tokens de salida | Cambio de precisión |
|---|---|---|---|
| SWE-bench Pro | low | −24 a −34 % | −2,6 puntos |
| SWE-bench Pro | high | −24 a −34 % | −2,6 puntos |
| SWE-bench Pro | xhigh | −24 a −34 % | +1,3 puntos |
| Terminal-Bench 2.1 | low | −30 a −45 % | −3,0 puntos |
| Terminal-Bench 2.1 | high | −30 a −45 % | −1,4 puntos |
| Terminal-Bench 2.1 | xhigh | −30 a −45 % | +2,4 puntos |

Fidelidad del build cuantizado frente al BF16 fusionado:

| Conjunto de prueba | Posiciones | Acuerdo top-1 | KL media (top-64) |
|---|---|---|---|
| Texto y código (24 ventanas) | 7.488 | 90,4 % | 0,043 |
| Respuestas de chat (12 prompts) | 451 | 94,2 % | 0,064 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 35,2 GB en disco; la carga completa requiere al menos esa cantidad de memoria unificada en Apple Silicon. La tabla n-gram de 12,8 GB puede mapearse en memoria.
- GPU recomendadas: Apple Silicon (chips M de Apple) con runtime oMLX 0.8.5. No se especifican modelos concretos de chip ni cantidades mínimas de memoria.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; no está pensado para GPU NVIDIA.
- Opciones de despliegue: oMLX 0.8.5 (instalación Homebrew) y el runner offline incluido `run_qwen4.py`. Para llama.cpp existe una compilación GGUF separada del mismo adaptador. No se menciona soporte para vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.
- Offload: las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX permiten ejecutar el modelo en Macs más pequeños.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-4bit | 35B totales / 3B activos | no disponible | MLX 4-bit | Apache 2.0 | Hugging Face (NetProjects) |
| Qwen4-35B-A3B-opencode-adapted-GGUF | 35B totales / 3B activos | no disponible | GGUF | Apache 2.0 | Hugging Face (NetProjects) |
| Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit | 35B totales / 3B activos | no disponible | MLX 4-bit | Apache 2.0 | Hugging Face (NetProjects) |
| Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit (pi) | 35B totales / 3B activos | no disponible | MLX 4-bit | Apache 2.0 | Hugging Face (NetProjects) |
| Qwen4-35B-A3B-LayerFit-MLX-4bit (sin adaptador) | 35B totales / 3B activos | no disponible | MLX 4-bit | Apache 2.0 | Hugging Face (NetProjects) |

La diferencia entre estas variantes es el adaptador fusionado (OpenCode, Hermes o pi) y el formato de despliegue (MLX frente a GGUF). No se dispone de datos de benchmarks comparativos entre las variantes.

## Limitaciones y advertencias

- Los benchmarks del adaptador OpenCode fueron medidos por Harness Hub sobre el modelo sin cuantizar; NetProjects no ha evaluado el build cuantizado en esos benchmarks.
- La cuantización introduce una pérdida de fidelidad medible: 90,4 % de acuerdo top-1 en texto y código y 94,2 % en chat respecto al BF16 fusionado.
- El modelo está especializado para el agente OpenCode; su comportamiento en otros agentes o tareas fuera de programación no está documentado.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación ni idiomas soportados.
- La licencia Apache 2.0 permite uso comercial, pero NetProjects no está afiliado a Alibaba Group, al equipo Qwen, a Harness Hub ni al proyecto OpenCode.
- Requiere el runtime oMLX 0.8.5 y dependencias específicas (`transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0`, `torchvision==0.29.2`); no es compatible con pilas de inferencia NVIDIA estándar.
- El tamaño del repositorio (35,2 GB) exige memoria unificada considerable en Apple Silicon; en equipos pequeños es necesario recurrir a las opciones de offload.
- LayerFit es una marca registrada de NetProjects.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-4bit
- Modelo base (adaptador OpenCode): https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- OpenCode: https://opencode.ai
- Repositorio LayerFit: https://github.com/internet-projects/layerfit
- Build LayerFit MLX 4-bit sin adaptador: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Build GGUF con adaptador OpenCode: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF
- Build con adaptador Hermes: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit
- Build con adaptador pi: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit
- Guía de ejecución de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- NetProjects: https://netprojects.com
