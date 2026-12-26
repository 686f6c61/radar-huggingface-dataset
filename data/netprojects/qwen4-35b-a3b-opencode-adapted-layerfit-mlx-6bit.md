# netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-6bit

## Resumen

Qwen4 35B-A3B OpenCode adapted LayerFit MLX 6-bit es una cuantización en formato MLX de 6 bits, publicada por NetProjects el 23 de diciembre de 2026, del modelo Qwen4 35B-A3B con el adaptador OpenCode de Harness Hub ya fusionado en los pesos. Está pensada para ejecutarse en Apple Silicon mediante la librería MLX y el runtime Qwen4 de oMLX 0.8.5, de modo que no hace falta cargar un adaptador aparte.

El modelo base es un MoE de Qwen con 35.000 millones de parámetros totales y 3.000 millones activos por token (según la nomenclatura A3B). El adaptador ajusta el modelo para funcionar como cerebro del agente de programación OpenCode en todos los niveles de esfuerzo de razonamiento (low, high y xhigh). Según Harness Hub, en el modelo sin cuantizar esto reduce entre un 24% y un 34% los tokens de salida por intento resuelto en SWE-bench Pro y entre un 30% y un 45% en Terminal-Bench 2.1, con variaciones de precisión de entre -3,0 y +2,4 puntos.

La relevancia de esta ficha radica en que combina tres piezas: el modelo MoE multimodal de Qwen, un adaptador de agente de código y una receta de cuantización selectiva (LayerFit) que mantiene las rutas críticas en 8 bits y los expertos enrutados en 6 bits. El resultado ocupa 48,7 GB en disco y conserva una concordancia top-1 del 93,3% en texto y código y del 95,8% en respuestas de chat frente al modelo BF16 fusionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atención, atención lineal, expertos compartidos y hyper-connections |
| Parametros totales | 35B (35.000 millones, segun nomenclatura del modelo) |
| Parametros activos | 3B (A3B, segun nomenclatura del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LayerFit MLX: rutas siempre activas en 8 bits, expertos enrutados en 6 bits, tabla n-gram de 12,8 GB en 4 bits; build global de 6 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), tamano del repo 48,7 GB |

## Arquitectura y entrenamiento

El modelo es un MoE de tipo qwen4_moe con 35B parámetros totales y 3B activos, que incluye atención estándar, atención lineal, expertos compartidos y hyper-connections. Dispone de cabeza MTP (multi-token prediction), lo que sugiere decodificación especulativa nativa. La model card indica que el build conserva texto, entrada de imagen y tool calling, coherente con el pipeline image-text-to-text.

El adaptador de Harness Hub (revisión 2061455f) se fusionó sobre los pesos BF16 de Qwen4 (revisión e45bb952, con pesos MTP actualizados) mediante la fórmula W + (alpha/r)·B·A en float32, aplicada a las 40 proyecciones de atención que entrena. NetProjects aplicó después su receta LayerFit: asigna más bits donde la sensibilidad medida es mayor y menos donde no lo es, manteniendo atención, atención lineal, expertos compartidos y hyper-connections en 8 bits, los expertos enrutados en 6 bits y la tabla n-gram de 12,8 GB en 4 bits con posibilidad de memory-mapping. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y código, con soporte de razonamiento en tres niveles de esfuerzo (low, high, xhigh) gracias al adaptador OpenCode.
- Entrada de imagen (pipeline image-text-to-text confirmado en la model card y validado con una pregunta sobre imagen).
- Tool calling y function calling, incluido el uso del resultado devuelto por la herramienta (validado en el paquete exacto).
- Uso como agente de programación multi-paso dentro de OpenCode, con reducción medida de tokens de salida por intento resuelto.
- Cabeza MTP incluida, orientada a decodificación especulativa.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking explícito: no disponible como dato separado; el razonamiento se controla mediante los niveles low, high y xhigh del adaptador.

## Casos de uso

- Agente de programación autónomo en OpenCode: el adaptador está entrenado específicamente para este harness, de modo que se puede usar como backend del agente sin reentrenamiento y con menos tokens de salida por tarea resuelta (24-34% menos en SWE-bench Pro según Harness Hub).
- Resolución de tareas en terminal (Terminal-Bench 2.1): el adaptador reporta 30-45% menos tokens de salida por intento, lo que reduce coste y latencia en flujos de shell automatizados.
- Desarrollo local en Mac Apple Silicon: al ser un build MLX con tabla n-gram memory-mappeable y opciones de offload (qwen4_ple_ssd_offload, moe_expert_offload_enabled), permite ejecutar el modelo en equipos con memoria unificada menor que los 48,7 GB del repo.
- Asistente de código con entrada de imagen: útil para explicar capturas de errores, diagramas de arquitectura o interfaces de usuario junto a una consulta de código.
- Integración en pipelines con tool calling: el modelo emite llamadas estructuradas y consume sus resultados, apto para orquestadores que consulten APIs, repositorios o sistemas de ficheros.
- Evaluación comparativa de cuantizaciones: al existir builds de 2,5, 3, 4, 5, 6 y 8 bits con la misma receta, sirve para medir el compromiso entre tamaño, concordancia top-1 y calidad percibida antes de fijar una versión de producción.
- Servicio local con oMLX: se puede servir mediante oMLX 0.8.5 o mediante el runner offline run_qwen4.py incluido en el repo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del build cuantizado en la información disponible. Los datos siguientes son mediciones de Harness Hub sobre el modelo sin cuantizar bajo OpenCode, y NetProjects indica explícitamente que no ha medido el build cuantizado:

| Benchmark | Nivel | Cambio en tokens de salida por intento resuelto | Cambio en precisión |
|---|---|---|---|
| SWE-bench Pro | low | -24% a -34% | -2,6 puntos |
| SWE-bench Pro | high | -24% a -34% | -2,6 puntos |
| SWE-bench Pro | xhigh | -24% a -34% | +1,3 puntos |
| Terminal-Bench 2.1 | low | -30% a -45% | -3,0 puntos |
| Terminal-Bench 2.1 | high | -30% a -45% | -1,4 puntos |
| Terminal-Bench 2.1 | xhigh | -30% a -45% | +2,4 puntos |

Fidelidad del build 6-bit frente al modelo BF16 fusionado, con los mismos token ids:

| Conjunto de prueba | Posiciones | Concordancia top-1 | KL media (top-64) |
|---|---|---|---|
| Texto y código (24 ventanas) | 7.488 | 93,3% | 0,021 |
| Respuestas de chat (12 prompts) | 451 | 95,8% | 0,030 |

## Requisitos de hardware

- Tamaño del repo: 48,7 GB en disco, con la tabla n-gram de 12,8 GB en 4 bits apta para memory-mapping.
- Plataforma objetivo: Apple Silicon, mediante MLX y el runtime Qwen4 de oMLX 0.8.5.
- VRAM o memoria unificada estimada: no disponible de forma oficial; el repo ocupa 48,7 GB y se ofrecen opciones de offload a SSD (qwen4_ple_ssd_offload) y de expertos (moe_expert_offload_enabled) para Macs más pequeños.
- GPU recomendadas para el formato MLX: Apple Silicon; no está previsto para CUDA. Para el modelo base en otros formatos, no disponible en la información proporcionada.
- Cabe en GPU de consumidor: sí, en equipos Apple Silicon con memoria unificada suficiente o mediante los mecanismos de offload citados; no se especifican modelos concretos de Mac ni de GPU NVIDIA.
- Opciones de despliegue: oMLX 0.8.5 (Homebrew), runner offline run_qwen4.py incluido, y build GGUF alternativo del mismo adaptador para llama.cpp. No se menciona soporte para vLLM, TGI ni Ollama.
- Dependencias declaradas para el runner: transformers 5.25.1, xgrammar 0.2.9, torch 2.15.0 y torchvision 0.29.2.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (OpenCode adapted LayerFit MLX 6-bit) | 35B totales / 3B activos | no disponible | Concordancia top-1 93,3% texto/código y 95,8% chat frente a BF16 fusionado | Apache 2.0 | MLX, Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B | no disponible | No se aportan benchmarks del base en la información disponible | Apache 2.0 | Hugging Face |
| harness-hub/Qwen4-35B-A3B-opencode-adapted (BF16 fusionado) | 35B / 3B | no disponible | SWE-bench Pro y Terminal-Bench 2.1 con los deltas de la tabla anterior | Apache 2.0 | Hugging Face |
| Mismos pesos en LayerFit MLX 2,5 / 3 / 4 / 5 / 8 bits y GGUF | 35B / 3B | no disponible | No disponible por variante | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El autor no ha medido benchmarks sobre el build cuantizado; los datos de SWE-bench Pro y Terminal-Bench 2.1 corresponden al modelo sin cuantizar.
- La cuantización introduce deriva: 93,3% de concordancia top-1 en texto/código y 95,8% en chat implican un porcentaje no trivial de tokens divergentes frente al BF16 fusionado.
- El adaptador reduce la precisión en los niveles low y high (hasta -2,6 y -3,0 puntos en los benchmarks reportados), por lo que conviene validar la tarea concreta en cada nivel de esfuerzo.
- No se dispone de datos sobre idiomas soportados, longitud de contexto ni sesgos conocidos; deben verificarse antes de uso en producción.
- El build está atado a Apple Silicon y a la librería MLX; para otros entornos hay que usar la variante GGUF o los pesos BF16.
- Requiere instalar el runtime Qwen4 de oMLX 0.8.5 y versiones concretas de transformers (5.25.1) y xgrammar (0.2.9); otras versiones pueden romper la carga.
- Licencia Apache 2.0 en pesos, modelo base y adaptador; NetProjects no está afiliado a Alibaba, al equipo Qwen, a Harness Hub ni al proyecto OpenCode. LayerFit es una marca registrada de NetProjects.
- El recuento de parámetros del Hub está sin verificar y no debe usarse para inferir el tamaño de los pesos ni la VRAM.
- El modelo puede alucinar; no hay datos publicados sobre tasas de alucinación específicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-6bit
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted
- Qwen4 35B A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de LayerFit: https://github.com/internet-projects/layerfit
- Builds alternativos LayerFit MLX: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-6bit (y variantes de 2,5, 3, 4, 5 y 8 bits)
- Build GGUF del mismo adaptador: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF
- Guía de ejecución de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- OpenCode: https://opencode.ai
- NetProjects: https://netprojects.com
