# netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-3bit

## Resumen

Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo Qwen4-35B-A3B (familia Qwen4 del equipo Qwen, de arquitectura MoE) con el adaptador pi de Harness Hub ya fusionado en los pesos. Lo publica NetProjects en diciembre de 2026 y está pensado exclusivamente para Apple Silicon, donde se sirve mediante el runtime Qwen4 de oMLX 0.8.5 o con el runner offline incluido `run_qwen4.py`.

El adaptador pi ajusta el modelo base para funcionar como cerebro del agente de programación pi en todos los niveles de esfuerzo de razonamiento (low, high y xhigh). Según Harness Hub, en el modelo sin cuantizar mantiene la precisión del base dentro del ruido y reduce entre un 9 y un 11 % los tokens de salida en Terminal-Bench 2.1 y entre un 19 y un 33 % en SWE-bench Pro, además de requerir menos llamadas a herramientas por intento resuelto.

La relevancia de este build es doble: por un lado, permite ejecutar un MoE de 35B con 3B activos en Macs de gama alta gracias a la receta LayerFit de NetProjects (rutas siempre activas en 8 bits, expertos enrutados en 3 bits y tabla n-gram de 12,8 GB en 4 bits mapeable en memoria); por otro, incluye entrada de imagen, tool calling y la cabeza MTP. El repo ocupa 30,9 GB y no requiere adaptador separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con atención, linear attention, expertos compartidos y hyper-connections; cabeza MTP incluida |
| Parametros totales | 35B (según nomenclatura del modelo; recuento sin verificar) |
| Parametros activos | 3B (según nomenclatura A3B; sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (LayerFit: rutas siempre activas en 8 bits, expertos enrutados en 3 bits, tabla n-gram de 12,8 GB en 4 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (librería mlx); también existe build GGUF para llama.cpp |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35B parámetros totales y 3B activos por token. La arquitectura combina capas de atención estándar con linear attention, expertos compartidos siempre activos, hyper-connections y una cabeza MTP (multi-token prediction) que se conserva en este build. El adaptador pi de Harness Hub se fusionó sobre los pesos BF16 de Qwen4 (revisión `e45bb952`, con los pesos MTP actualizados) mediante la fórmula W + (alpha/r)·B·A en float32 para las 40 proyecciones de atención que entrena.

La cuantización LayerFit de NetProjects asigna precisión según la sensibilidad medida de cada componente: atención, linear attention, expertos compartidos y hyper-connections permanecen en 8 bits, mientras que los expertos enrutados bajan a 3 bits. La tabla n-gram de 12,8 GB se cuantiza a 4 bits y puede mapearse en memoria. Frente a los pesos BF16 fusionados, el build mantiene un 85,8 % de acuerdo top-1 y un KL medio de 0,102 sobre texto y código (7.488 posiciones), y un 90,9 % de acuerdo top-1 con KL 0,141 en respuestas de chat (451 posiciones). No se dispone de datos sobre el número de tokens de entrenamiento ni sobre el proceso de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto y código con modo de razonamiento configurable en tres niveles de esfuerzo (low, high, xhigh).
- Entrada de imagen (pipeline image-text-to-text), verificada en el paquete con una pregunta sobre una imagen.
- Tool calling y function calling estructurado (verificado con `xgrammar` en las dependencias del runner).
- Uso de resultados de herramientas y razonamiento multi-paso orientado a agentes, específicamente optimizado para el agente de programación pi.
- Cabeza MTP para decodificación especulativa.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agente de programación en local sobre Mac: el adaptador pi está entrenado para Terminal-Bench 2.1 y SWE-bench Pro, con menos tokens de salida y menos llamadas a herramientas, lo que reduce el coste por tarea en flujos agénticos de edición de código.
- Asistente de código en IDE con privacidad total: al ejecutarse en Apple Silicon vía oMLX, ningún prompt ni fragmento de código sale de la máquina, adecuado para entornos con requisitos de confidencialidad.
- Automatización de tareas de terminal: el modelo puede emitir tool calls estructurados y consumir sus resultados, integrándose en scripts de shell o pipelines de CI ejecutados localmente.
- Análisis de capturas y diagramas técnicos: la entrada de imagen permite preguntar sobre errores en pantalla, diagramas de arquitectura o capturas de interfaces dentro de un flujo conversacional.
- Prototipado de agentes multi-paso en investigación: los tres niveles de esfuerzo permiten ajustar el presupuesto de razonamiento según la dificultad de la tarea sin cambiar de modelo.
- Despliegue en Macs con memoria limitada: las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX permiten descargar parte de los expertos a SSD para equipos con menos RAM unificada.
- Evaluación comparativa de cuantizaciones: el repo publica métricas de fidelidad frente al BF16 fusionado (acuerdo top-1 y KL), útil para decidir entre los builds de 2,5, 3, 4, 5, 6 y 8 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del build cuantizado en la información disponible. El autor cita cifras de Harness Hub medidas sobre el modelo sin cuantizar bajo pi:

| Benchmark | Resultado reportado (modelo BF16 con adaptador pi) |
|---|---|
| Terminal-Bench 2.1 | Misma precisión que el base dentro del ruido; 9-11 % menos tokens de salida |
| SWE-bench Pro | Misma precisión que el base dentro del ruido; 19-33 % menos tokens de salida |
| Llamadas a herramientas | Menos llamadas por intento resuelto |

Métricas de fidelidad del build 3-bit frente al BF16 fusionado:

| Conjunto de prueba | Posiciones | Acuerdo top-1 | KL medio (top-64) |
|---|---|---|---|
| Texto y código (24 ventanas) | 7.488 | 85,8 % | 0,102 |
| Respuestas de chat (12 prompts) | 451 | 90,9 % | 0,141 |

## Requisitos de hardware

- VRAM/RAM unificada: el repo pesa 30,9 GB, por lo que se necesita al menos esa cantidad de memoria unificada para cargar todos los pesos; la tabla n-gram de 12,8 GB puede mapearse en memoria y las opciones de offload a SSD reducen el pico en Macs más pequeños.
- GPU: exclusivamente Apple Silicon (MLX); no hay soporte CUDA en este build. Para GPUs NVIDIA existe el build GGUF del mismo autor.
- Cabe en consumer GPU: sí, en Macs con memoria unificada de 32 GB o superior (con margen para el contexto y el runtime); en 32 GB conviene usar las opciones de offload.
- Despliegue: oMLX 0.8.5 (instalación Homebrew `jundot/omlx/omlx`) o el runner offline incluido `run_qwen4.py`; requiere `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0` y `torchvision==0.29.2`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-3bit (este) | 35B totales / 3B activos | no disponible | 3 bits LayerFit | Apache 2.0 | Apple Silicon (MLX) |
| Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit | 35B / 3B | no disponible | 4 bits LayerFit | Apache 2.0 | Apple Silicon (MLX) |
| Qwen4-35B-A3B-pi-adapted-MLX-8bit | 35B / 3B | no disponible | 8 bits | Apache 2.0 | Apple Silicon (MLX) |
| Qwen4-35B-A3B-pi-adapted-GGUF | 35B / 3B | no disponible | GGUF (varias) | Apache 2.0 | llama.cpp (CPU/GPU) |

Los builds alternativos del mismo autor permiten intercambiar tamaño en disco y fidelidad: el de 2,5 bits ocupa menos memoria, el de 4 y 5 bits aumentan la fidelidad, y el de 6 y 8 bits se acercan al BF16. El build GGUF es la opción para entornos fuera de Apple Silicon. No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El autor no ha evaluado el build cuantizado en benchmarks; las cifras de Terminal-Bench y SWE-bench corresponden al modelo sin cuantizar y no deben extrapolarse sin verificación.
- La cuantización de 3 bits introduce divergencia frente al BF16: un 14,2 % de desacuerdo top-1 en texto y código y un 9,1 % en chat, lo que puede degradar tareas sensibles a la precisión.
- Exclusivo para Apple Silicon: no funciona en CUDA ni en CPU x86 sin usar el build GGUF.
- El adaptador está especializado en el agente pi; su comportamiento fuera de ese harness puede diferir del modelo base.
- No se dispone de información sobre idiomas soportados, sesgos, riesgo de alucinación ni longitud de contexto.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no está afiliado a Alibaba Group, al equipo Qwen, a Harness Hub ni a Earendil; LayerFit es marca registrada de NetProjects.
- El recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-3bit
- Modelo base con adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build LayerFit MLX 3-bit sin adaptador: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-3bit
- Builds alternativos: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-2.5bit, https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit, https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-5bit, https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-MLX-6bit, https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-MLX-8bit
- Build GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-GGUF
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Agente pi: https://github.com/earendil-works/pi
- Guía de ejecución de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- NetProjects: https://netprojects.com
