# netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-3bit

## Resumen

Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo Qwen4-35B-A3B (arquitectura MoE, 35.000 millones de parámetros totales y 3.000 millones activos) con el adaptador OpenCode de Harness Hub fusionado en los pesos. Lo publica NetProjects el 22 de diciembre de 2026 y está pensado exclusivamente para Apple Silicon, donde se ejecuta con el runtime de Qwen4 incluido en oMLX 0.8.5 o con el runner offline `run_qwen4.py`.

El adaptador OpenCode ajusta el modelo base para operar como motor del agente de programación OpenCode en todos los niveles de esfuerzo de razonamiento (`low`, `high`, `xhigh`). Según Harness Hub, medido sobre el modelo sin cuantizar, reduce entre un 24 % y un 34 % los tokens de salida por intento resuelto en SWE-bench Pro y entre un 30 % y un 45 % en Terminal-Bench 2.1, con variaciones de precisión de entre −3,0 y +2,4 puntos según el nivel. NetProjects no ha replicado esos benchmarks sobre la versión cuantizada.

La relevancia de esta ficha radica en que combina tres capas de optimización: cuantización selectiva LayerFit (8 bits en rutas críticas, 3 bits en expertos enrutados), fusión del adaptador sin necesidad de cargarlo aparte y soporte nativo de entrada de imagen, tool calling y la cabeza MTP. El resultado ocupa 30,9 GB en disco y está orientado a Macs con memoria unificada amplia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atención lineal y hyper-connections |
| Parámetros totales | 35B (nombre del modelo; recuento no verificado) |
| Parámetros activos | 3B (nombre del modelo; recuento no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | LayerFit MLX 3-bit (expertos enrutados a 3 bits; atención, atención lineal, expertos compartidos y hyper-connections a 8 bits; tabla n-gram de 12,8 GB a 4 bits) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 30,9 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token. Incluye rutas de atención estándar y atención lineal, expertos compartidos, hyper-connections y una cabeza MTP (multi-token prediction). La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

Sobre los pesos BF16 de Qwen4 (revisión `e45bb952`, con pesos MTP actualizados) se fusionó el adaptador de Harness Hub (revisión `2061455f`) mediante la fórmula W + (alpha/r)·B·A en float32 en las 40 proyecciones de atención que entrena. Después se aplicó LayerFit, la receta de cuantización de NetProjects: asigna más bits donde la sensibilidad medida lo justifica y menos donde no. Las rutas siempre activas quedan en 8 bits, los expertos enrutados en 3 bits y la tabla n-gram de 12,8 GB en 4 bits con posibilidad de mapeo en memoria.

## Capacidades

- Generación de texto y código con soporte de razonamiento en tres niveles de esfuerzo (`low`, `high`, `xhigh`).
- Entrada de imagen (pipeline `image-text-to-text`).
- Tool calling y function calling estructurado; la model card confirma que el paquete pasó una llamada estructurada a herramienta y el uso del resultado.
- Uso como agente de programación multi-paso dentro de OpenCode.
- Cabeza MTP para decodificación especulativa.
- Capacidades multilingües: no detalladas en la información disponible.

## Casos de uso

- Agente de programación autónomo en local: el modelo está ajustado específicamente para OpenCode y puede ejecutar tareas de edición de código en varios pasos con tool calling, sin depender de APIs externas, en un Mac con memoria unificada suficiente.
- Resolución de incidencias en repositorios (estilo SWE-bench): el adaptador reduce los tokens de salida por intento resuelto, lo que abarata el coste por tarea en flujos de integración continua que invocan al agente repetidamente.
- Automatización de terminal: el ajuste sobre Terminal-Bench 2.1 indica que el modelo maneja comandos y salidas de shell como parte de un bucle de agente, útil para scripts de mantenimiento y diagnóstico.
- Asistente de código con entrada visual: al aceptar imágenes, puede interpretar capturas de errores, diagramas de arquitectura o interfaces para generar código o explicaciones.
- Prototipado offline en Apple Silicon: con el runner `run_qwen4.py` y las dependencias fijadas (transformers 5.25.1, xgrammar 0.2.9, torch 2.15.0, torchvision 0.29.2), se puede desplegar sin conexión con `HF_HUB_OFFLINE=1`.
- Despliegue en Macs de gama media: las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX permiten descargar parte de los expertos a SSD cuando la memoria unificada no alcanza para los 30,9 GB.
- Evaluación de cuantizaciones: la tabla de fidelidad frente al BF16 fusionado (85,5 % de acuerdo top-1 en texto y código; 89,6 % en respuestas de chat) sirve como referencia para decidir si la pérdida de precisión es aceptable en una tarea concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del build cuantizado en la información disponible. Los únicos datos son del adaptador sobre el modelo sin cuantizar, medidos por Harness Hub bajo OpenCode:

| Benchmark | Nivel | Tokens de salida | Cambio de precisión |
|---|---|---|---|
| SWE-bench Pro | low | −24 a −34 % por intento resuelto | −2,6 puntos |
| SWE-bench Pro | high | −24 a −34 % por intento resuelto | −2,6 puntos |
| SWE-bench Pro | xhigh | −24 a −34 % por intento resuelto | +1,3 puntos |
| Terminal-Bench 2.1 | low | −30 a −45 % | −3,0 puntos |
| Terminal-Bench 2.1 | high | −30 a −45 % | −1,4 puntos |
| Terminal-Bench 2.1 | xhigh | −30 a −45 % | +2,4 puntos |

Fidelidad del build 3-bit frente al BF16 fusionado, con los mismos token ids:

| Conjunto de prueba | Posiciones | Acuerdo top-1 | KL media (top-64) |
|---|---|---|---|
| Texto y código (24 ventanas) | 7.488 | 85,5 % | 0,102 |
| Respuestas de chat (12 prompts) | 451 | 89,6 % | 0,140 |

## Requisitos de hardware

- VRAM/memoria unificada: el repo pesa 30,9 GB; se necesita un Mac con memoria unificada por encima de esa cifra más margen para el runtime y el contexto.
- GPU: exclusivamente Apple Silicon (MLX). No hay build para CUDA en este repositorio.
- Consumer GPU: no aplica; no está pensado para GPUs NVIDIA o AMD.
- Despliegue: oMLX 0.8.5 (instalación Homebrew `jundot/omlx/omlx`) o el runner offline `run_qwen4.py` incluido en el repo. Existe una build GGUF para llama.cpp publicada por el mismo autor.
- Offload: `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` permiten ejecutarlo en Macs con menos memoria descargando expertos a SSD.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-3bit | 35B totales / 3B activos | No disponible | MLX safetensors 3-bit | Apache 2.0 | Este modelo; 30,9 GB |
| Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-4bit | 35B / 3B | No disponible | MLX 4-bit | Apache 2.0 | Misma familia, más precisión y más tamaño |
| Qwen4-35B-A3B-opencode-adapted-GGUF | 35B / 3B | No disponible | GGUF | Apache 2.0 | Para llama.cpp, incluye fichero de imagen |
| harness-hub/Qwen4-35B-A3B-opencode-adapted | 35B / 3B | No disponible | BF16 | Apache 2.0 | Modelo base con adaptador sin cuantizar |

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con MLX; no es portable a CUDA sin recurrir a la build GGUF del mismo autor.
- La cuantización a 3 bits en expertos enrutados introduce pérdida medible: 85,5 % de acuerdo top-1 en texto y código y 89,6 % en chat frente al BF16 fusionado. En tareas sensibles a la precisión conviene valorar la build de 4 bits.
- Los benchmarks de SWE-bench Pro y Terminal-Bench 2.1 son del adaptador sobre el modelo sin cuantizar y los reporta Harness Hub, no NetProjects; no se han verificado sobre este build.
- El recuento de parámetros (35B/3B) procede del nombre del modelo y no está verificado; no debe usarse para inferir tamaño de pesos o VRAM.
- No se detallan los idiomas soportados ni la longitud de contexto.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no está afiliado a Alibaba Group, al equipo Qwen, a Harness Hub ni al proyecto OpenCode; LayerFit es marca registrada de NetProjects.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un build reciente sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-3bit
- Modelo base con adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build LayerFit MLX 3-bit sin adaptador: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-3bit
- Build OpenCode LayerFit MLX 4-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-4bit
- Build OpenCode GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF
- Build Hermes adaptado: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit
- Build pi adaptado: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit
- Repositorio LayerFit: https://github.com/internet-projects/layerfit
- Guía de ejecución de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- OpenCode: https://opencode.ai
- NetProjects: https://netprojects.com
