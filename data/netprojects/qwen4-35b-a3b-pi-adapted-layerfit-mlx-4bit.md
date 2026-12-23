# netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit

## Resumen

Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo Qwen4-35B-A3B, un modelo MoE (Mixture of Experts) de 35.000 millones de parámetros totales y unos 3.000 millones activos por token, creado por el equipo Qwen de Alibaba. La build ha sido producida por NetProjects el 22 de diciembre de 2026 y combina los pesos del modelo base con el adaptador pi de Harness Hub, que ajusta el modelo para funcionar como motor del agente de programación pi en todos los niveles de esfuerzo de razonamiento (`low`, `high` y `xhigh`).

El objetivo de esta build es ofrecer una versión optimizada para Apple Silicon que pueda ejecutarse en Macs con memoria unificada, reduciendo el peso de los pesos a 35,2 GB mediante la receta LayerFit de NetProjects: las rutas siempre activas (atención, atención lineal, expertos compartidos y hyper-connections) se mantienen en 8 bits, mientras que los expertos enrutados se cuantizan a 4 bits. El adaptador pi ya está fusionado en los pesos, por lo que no se necesita un adaptador separado.

La relevancia de esta ficha radica en que documenta una build especializada para un caso de uso concreto (agente de código pi sobre Apple Silicon) con datos medidos de fidelidad frente al modelo BF16 fusionado, lo que permite evaluar si la pérdida de precisión por cuantización es aceptable para tareas de programación agéntica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo transformer con atención lineal y hyper-connections; incluye cabeza MTP |
| Parámetros totales | 35.000 millones (35B) |
| Parámetros activos | 3.000 millones (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits (expertos enrutados) y 8 bits (rutas siempre activas); tabla n-gram de 12,8 GB en 4 bits con memory-mapping |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); 35,2 GB en disco; repo de 70,4 GB |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer MoE con atención lineal, expertos compartidos y hyper-connections, además de una cabeza MTP (Multi-Token Prediction). La build cuantizada mantiene las rutas siempre activas en 8 bits y los expertos enrutados en 4 bits, siguiendo la receta LayerFit de NetProjects, que asigna más bits a las capas con mayor sensibilidad medida y menos a las que la toleran. La tabla n-gram de 12,8 GB se cuantiza a 4 bits y admite memory-mapping para reducir la presión de memoria.

El adaptador pi de Harness Hub (revisión `a611deb0`) se fusionó en los pesos BF16 de Qwen4 (revisión `e45bb952`, con pesos MTP actualizados) mediante la operación W + (alpha/r)·B·A en float32 sobre las 40 proyecciones de atención que entrena. Según Harness Hub, el adaptador mantiene la misma precisión que el modelo base dentro del ruido en cada nivel de esfuerzo, con entre un 9 y un 11 % menos de tokens de salida en Terminal-Bench 2.1 y entre un 19 y un 33 % menos en SWE-bench Pro, además de menos llamadas a herramientas por intento resuelto. Estos datos corresponden al modelo sin cuantizar medido bajo pi; NetProjects no ha medido benchmarks sobre la build cuantizada.

## Capacidades

- Generación de texto y código, con soporte de razonamiento en tres niveles de esfuerzo (`low`, `high`, `xhigh`) gracias al adaptador pi.
- Entrada de imágenes (pipeline `image-text-to-text`) y texto.
- Tool calling y function calling estructurado (la build incluye una llamada a herramienta estructurada verificada).
- Uso de resultados de herramientas y razonamiento multi-paso orientado a agentes de código.
- Cabeza MTP incluida, lo que habilita decodificación especulativa en el runtime compatible.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento ajustado específicamente para el agente pi (no es un ajuste genérico).

## Casos de uso

- Agente de programación pi en Mac: usar esta build como motor del agente pi en un Apple Silicon con memoria unificada suficiente, aprovechando el adaptador ya fusionado y los tres niveles de esfuerzo para equilibrar latencia y calidad según la tarea.
- Resolución de issues en repositorios: el adaptador reduce un 19-33 % los tokens de salida en SWE-bench Pro según Harness Hub, lo que abarata y acelera ciclos de parcheo iterativo en pipelines de CI/CD.
- Automatización de tareas de terminal: con un 9-11 % menos de tokens en Terminal-Bench 2.1, la build es adecuada para agentes que ejecutan comandos y verifican resultados en entornos de desarrollo.
- Asistente de código con entrada de imagen: al soportar image-text-to-text, puede analizar capturas de pantalla de errores, diagramas de arquitectura o interfaces para sugerir cambios de código.
- Despliegue local en estaciones de trabajo Apple: cuantización 4/8 bits y tabla n-gram con memory-mapping permiten ejecutar el modelo en Macs con memoria unificada, usando las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX en equipos más pequeños.
- Evaluación de fidelidad de cuantización: investigadores pueden usar las métricas de acuerdo top-1 (90,3 % en texto/código y 93,1 % en respuestas de chat) como referencia para validar recetas LayerFit frente a BF16.
- Integración en flujos de tool calling estructurado: la build ha pasado una llamada a herramienta estructurada y el uso del resultado, por lo que es apta para orquestadores que requieren salidas JSON conformes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de la build cuantizada en la información disponible. Los únicos datos de rendimiento son los reportados por Harness Hub sobre el modelo sin cuantizar bajo pi (misma precisión que el base dentro del ruido, 9-11 % menos tokens en Terminal-Bench 2.1 y 19-33 % menos en SWE-bench Pro). Se incluyen además métricas de fidelidad de la cuantización frente al BF16 fusionado:

| Conjunto de prueba | Posiciones | Acuerdo top-1 | KL media (top-64) |
|---|---|---|---|
| Texto y código plano (24 ventanas) | 7.488 | 90,3 % | 0,046 |
| Respuestas de chat (12 prompts) | 451 | 93,1 % | 0,077 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos ocupan 35,2 GB; el repo completo mide 70,4 GB. La tabla n-gram de 12,8 GB puede mapearse en memoria, lo que reduce el pico. No se dispone de una cifra oficial de memoria total necesaria.
- GPU recomendadas: Apple Silicon exclusivamente (MLX). No hay soporte documentado para A100, H100 ni RTX 4090 en esta build; para esas GPUs existe la variante GGUF del mismo modelo.
- Cabe en GPU de consumo: sí, en Macs con memoria unificada suficiente; las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX permiten ejecutarlo en Macs más pequeños.
- Opciones de despliegue: runtime Qwen4 de oMLX 0.8.5 (instalación vía Homebrew `jundot/omlx/omlx`), o el runner offline incluido `run_qwen4.py` con dependencias `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0` y `torchvision==0.29.2`. Para llama.cpp existe una build GGUF separada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (Qwen4-35B-A3B-pi-adapted LayerFit MLX 4-bit) | 35B totales / 3B activos | no disponible | Acuerdo top-1 90,3 % texto/código y 93,1 % chat frente a BF16 | Apache 2.0 | MLX, Apple Silicon |
| Qwen4-35B-A3B-pi-adapted (BF16, Harness Hub) | 35B / 3B activos | no disponible | Referencia sin cuantizar; 9-11 % menos tokens en Terminal-Bench 2.1 y 19-33 % en SWE-bench Pro | Apache 2.0 | BF16, cualquier runtime compatible |
| Qwen4-35B-A3B-pi-adapted LayerFit MLX 2.5-bit / 3-bit / 5-bit | 35B / 3B activos | no disponible | No disponible | Apache 2.0 | MLX, Apple Silicon |
| Qwen4-35B-A3B-pi-adapted GGUF | 35B / 3B activos | no disponible | No disponible | Apache 2.0 | llama.cpp, multiplataforma |

## Limitaciones y advertencias

- La build cuantizada no ha sido evaluada con benchmarks por NetProjects; las métricas de rendimiento del adaptador provienen del modelo sin cuantizar.
- La cuantización a 4 bits introduce pérdida medible: 90,3 % de acuerdo top-1 en texto/código y 93,1 % en chat frente al BF16 fusionado, con KL media de 0,046 y 0,077 respectivamente.
- El adaptador pi está ajustado para el agente pi y sus niveles de esfuerzo; su comportamiento fuera de ese harness no está documentado.
- No se dispone de información sobre sesgos, idiomas soportados ni longitud de contexto.
- Licencia Apache 2.0 permite uso comercial, pero NetProjects no está afiliado a Alibaba, al equipo Qwen, a Harness Hub ni a Earendil; LayerFit es marca registrada de NetProjects.
- El modelo está limitado a Apple Silicon (MLX); para otras plataformas debe usarse la variante GGUF.
- El tamaño del repo (70,4 GB) y de los pesos (35,2 GB) exige planificación de memoria y almacenamiento; el offload a SSD puede afectar la latencia.
- Riesgo de alucinación no cuantificado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit
- Modelo base (adaptador pi): https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted
- Modelo Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio LayerFit: https://github.com/internet-projects/layerfit
- Agente pi: https://github.com/earendil-works/pi
- Guía de ejecución de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Build LayerFit MLX 4-bit sin adaptador: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Builds alternativas: 2.5-bit, 3-bit, 5-bit, MLX 6-bit, MLX 8-bit, GGUF y variantes OpenCode y Hermes (enlaces en la model card del repositorio)
- Web de NetProjects: https://netprojects.com
