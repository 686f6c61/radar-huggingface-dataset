# netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-6bit

## Resumen

Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-6bit es una cuantizacion de 6 bits en formato MLX del modelo Qwen4-35B-A3B de Alibaba, con el adaptador Hermes de Harness Hub ya fusionado, destinada a Apple Silicon. El modelo resultante pesa 48,7 GB y no requiere cargar un adaptador por separado. Lo publica NetProjects el 22 de diciembre de 2026 bajo licencia Apache 2.0.

El modelo base es un MoE de Qwen4 con 35B de parametros totales y 3B activos, adaptado por Harness Hub para funcionar como motor del Hermes Agent en los tres niveles de esfuerzo de razonamiento (low, high y xhigh). Soporta entrada de texto e imagen, tool calling y mantiene la cabeza MTP del modelo original.

Su relevancia practica radica en que permite ejecutar un modelo de 35B MoE con capacidad multimodal y agentica en Macs de Apple Silicon, con cuantizacion selectiva por capas (LayerFit) que conserva las rutas criticas en 8 bits y reduce los expertos enrutados a 6 bits, manteniendo una concordancia top-1 del 92,5% en texto y codigo y del 94,5% en respuestas de chat respecto al modelo BF16 fusionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4) con atencion estandar, atencion lineal, expertos compartidos, hyper-connections y cabeza MTP; base inspirada en transformer |
| Parametros totales | 35B (segun el identificador y la model card; no se proporciona recuento oficial de parametros) |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion selectiva LayerFit: atencion, atencion lineal, expertos compartidos y hyper-connections en 8 bits; expertos enrutados en 6 bits; tabla n-gram de 12,8 GB en 4 bits (memory-mappable) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (48,7 GB) |

## Arquitectura y entrenamiento

El modelo esta construido sobre Qwen4-35B-A3B, un MoE con 35B de parametros de los cuales 3B se activan por token. La ficha indica que incluye caminos de atencion estandar y atencion lineal, expertos compartidos, hyper-connections y una cabeza MTP (multi-token prediction). Sobre los pesos BF16 del modelo base (revision `e45bb952`, con pesos MTP actualizados) se fusiono el adaptador de Harness Hub (revision `0f0d0679`) mediante la formula W + (alpha/r)·B·A en float32, en las 40 proyecciones de atencion que entrena.

La cuantizacion LayerFit aplica mas bits alli donde la sensibilidad medida es mayor: las rutas siempre activas (atencion, atencion lineal, expertos compartidos y hyper-connections) se mantienen en 8 bits, mientras que los expertos enrutados bajan a 6 bits. La tabla n-gram de 12,8 GB se cuantiza a 4 bits y puede mapearse en memoria. El autor no proporciona detalles del dataset de entrenamiento del modelo base ni del proceso RLHF/DPO; solo se documenta el adaptador Hermes, orientado a mejorar la eficiencia de tokens de razonamiento en tareas de agente. No se informa sobre datos de entrenamiento del adaptador mas alla de su proposito.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Entrada de imagen (pipeline image-text-to-text).
- Tool calling y function calling, con compatibilidad comprobada por el autor en una llamada estructurada y uso del resultado de la herramienta.
- Razonamiento en tres niveles de esfuerzo (low, high y xhigh) gracias al adaptador Hermes.
- Uso como modelo de agente con la cabeza MTP incluida, orientado al Hermes Agent.
- Capacidades de codigo implicitas en el modelo base Qwen4 (evaluado por Harness Hub en SWE-bench Pro y Terminal-Bench 2.1).
- Soporte multilingue no documentado en la ficha.

## Casos de uso

- Agente de programacion en local: usar el modelo como motor del Hermes Agent en una Mac equipada con Apple Silicon, aprovechando el adaptador para reducir tokens de salida por intento resuelto (24-29% segun Harness Hub en SWE-bench Pro) y el soporte de tool calling.
- Analisis de capturas e imagenes en escritorio: al aceptar entradas de imagen, puede tratarse como asistente visual que responde preguntas sobre diagramas, errores de pantalla o interfaces, siempre que el entorno oMLX proporcione el procesador de imagen.
- Automatizacion de tareas en terminal: combinado con tool calling y los niveles de razonamiento low/high/xhigh, resulta adecuado para agentes que ejecutan comandos y se adaptan al esfuerzo requerido segun la complejidad (Terminal-Bench 2.1 fue el benchmark usado por el autor del adaptador).
- Asistente personal offline en Mac: al tratarse de una compilacion MLX que corre en hardware Apple, permite conversaciones privadas sin salida a red y con la tabla n-gram mapeada en memoria para ocupar menos RAM.
- Prototipado de agentes multi-paso en investigacion: investigadores que quieran comparar el comportamiento de un MoE de 35B/3B activos en tareas de razonamiento con tres niveles de esfuerzo sin depender de GPU NVIDIA.
- Generacion de codigo asistida en IDE: mediante el runtime oMLX y el servidor integrado, puede exponerse como endpoint local para extensiones de editor que usen la API de chat o de herramientas.
- Evaluacion de tecnicas de cuantizacion selectiva: esta ficha sirve como referencia reproducible de LayerFit frente a cuantizaciones homogeneas, dado que el autor publica la concordancia top-1 y la divergencia KL contra BF16.

## Benchmarks y rendimiento

Datos publicados por Harness Hub sobre el modelo sin cuantizar con el adaptador Hermes (no medidos por NetProjects sobre esta compilacion cuantizada):

| Benchmark | Metrica | low | high | xhigh |
|---|---|---|---|---|
| SWE-bench Pro | Reduccion de tokens de salida por intento resuelto | 24-29% | 24-29% | 24-29% |
| SWE-bench Pro | Cambio de precision vs. base | +2.6 | +2.6 | -0.7 |
| Terminal-Bench 2.1 | Reduccion de tokens de salida | 12-38% | 12-38% | 12-38% |
| Terminal-Bench 2.1 | Cambio de precision vs. base | -1.0 | -5.0 | -1.5 |

Concordancia de esta compilacion frente al modelo BF16 fusionado (mismos token ids):

| Conjunto de prueba | Posiciones | Acuerdo top-1 | KL media (top-64) |
|---|---|---|---|
| Texto plano y codigo (24 ventanas) | 7.488 | 92,5% | 0,021 |
| Respuestas de chat (12 prompts) | 451 | 94,5% | 0,040 |

No se han publicado resultados de benchmarks absolutos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El repo pesa 48,7 GB en disco; es la referencia principal para estimar memoria.
- Unico entorno soportado documentado: Apple Silicon con el runtime Qwen4 incluido en oMLX 0.8.5 (instalacion via Homebrew `jundot/omlx/omlx`).
- Los ajustes `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` permiten usar el modelo en Macs menores que la memoria total requerida, segun la guia de ejecucion Qwen4.
- No se documenta soporte para GPU NVIDIA, vLLM, llama.cpp ni Ollama en esta compilacion concreta; el autor publica una version GGUF aparte para llama.cpp.
- El autor no informa de latencia ni de throughput medidos para esta compilacion.
- Requisitos de Python del ejecutor incluido (`run_qwen4.py`): transformers 5.25.1, xgrammar 0.2.9, torch 2.15.0 y torchvision 0.29.2.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / cuantizacion | Entorno | Licencia |
|---|---|---|---|---|
| netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-6bit | 35B/3B (MoE) | MLX safetensors, LayerFit 6-bit | Apple Silicon (oMLX) | Apache 2.0 |
| netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit | 35B/3B (MoE) | MLX safetensors, LayerFit 4-bit | Apple Silicon | Apache 2.0 |
| netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-8bit | 35B/3B (MoE) | MLX safetensors, LayerFit 8-bit | Apple Silicon | Apache 2.0 |
| netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF | 35B/3B (MoE) | GGUF | llama.cpp | Apache 2.0 |
| harness-hub/Qwen4-35B-A3B-hermes-adapted | 35B/3B (MoE) | BF16 (modelo base adaptado) | Generico | Apache 2.0 |

No se proporcionan datos comparativos de rendimiento entre estas variantes en la informacion disponible, salvo la concordancia top-1 y KL frente al modelo BF16 fusionado que aparece en la seccion de benchmarks.

## Limitaciones y advertencias

- La cuantizacion introduce divergencia respecto al BF16: un 7,5% de desacuerdo top-1 en texto y codigo y un 5,5% en chat, con KL media de 0,021 y 0,040 respectivamente.
- La model card advierte explicitamente de que NetProjects no ha medido benchmarks sobre la compilacion cuantizada; las cifras de SWE-bench Pro y Terminal-Bench 2.1 son del autor del adaptador sobre el modelo sin cuantizar.
- La ejecucion requiere Apple Silicon y el runtime Qwen4 de oMLX 0.8.5; no se documenta compatibilidad con otros entornos.
- La tabla n-gram de 12,8 GB anade requisitos de memoria o de mapeo en disco; en Macs con poca RAM habria que usar los ajustes de offload a SSD y de expertos.
- Los idiomas soportados no estan documentados.
- El adaptador Hermes esta disenado para el Hermes Agent; su comportamiento como asistente generico fuera de ese patron de agente no esta validado en la documentacion.
- Segun la model card, en Terminal-Bench 2.1 el nivel high pierde 5 puntos de precision frente al modelo base, lo que supone una degradacion de precision relevante.
- La licencia Apache 2.0 no impone restricciones de uso comercial, pero el autor aclara que el proyecto no esta afiliado a Alibaba Group, al equipo Qwen, a Harness Hub ni a Nous Research; LayerFit es una marca registrada de NetProjects.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-6bit
- Modelo base adaptado: https://huggingface.co/harness-hub/Qwen4-35B-A3B-hermes-adapted
- Modelo Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de LayerFit: https://github.com/internet-projects/layerfit
- Repositorio de Hermes Agent: https://github.com/NousResearch/hermes-agent
- Guia de ejecucion Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Variante GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF
- Variante MLX 2.5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-2.5bit
- Variante MLX 3-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-3bit
- Variante MLX 4-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit
- Variante MLX 5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-5bit
- Variante MLX 8-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-8bit
- Sitio de NetProjects: https://netprojects.com
