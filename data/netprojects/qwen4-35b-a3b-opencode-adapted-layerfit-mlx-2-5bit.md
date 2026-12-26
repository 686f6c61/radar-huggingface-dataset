# netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-2.5bit

## Resumen

Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-2.5bit es una compilación cuantizada de 2,5 bits en formato MLX del modelo Qwen4-35B-A3B con el adaptador OpenCode de Harness Hub ya fusionado en los pesos. Lo publica NetProjects el 23 de diciembre de 2026 y ocupa 27,8 GB en el repositorio, sin necesidad de cargar un adaptador aparte. El objetivo concreto es ejecutar el modelo como backend del agente de programación OpenCode sobre Apple Silicon.

El adaptador de Harness Hub ajusta Qwen4-35B-A3B para operar en OpenCode en los tres niveles de esfuerzo de razonamiento (`low`, `high` y `xhigh`). Según las cifras del autor del adaptador —no verificadas por NetProjects en la versión cuantizada— se consigue entre un 24 y un 34 % menos de tokens de salida por intento resuelto en SWE-bench Pro, con variaciones de precisión de −2,6 / −2,6 / +1,3 puntos en low / high / xhigh, y entre un 30 y un 45 % menos de tokens en Terminal-Bench 2.1, con −3,0 / −1,4 / +2,4 puntos respectivamente.

La relevancia de esta publicación está en la cuantización asimétrica: las rutas siempre activas (atención, atención lineal, expertos compartidos y hyper-connections) permanecen a 8 bits, mientras que los expertos enrutados se rebajan a 2,5 bits, lo que permite mover un MoE de la clase de 35B en Macs de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE base `qwen4_moe` (Qwen4) con rutas siempre activas y expertos enrutados; cuantización LayerFit MLX; composición de etiquetas de razonamiento (razonamiento multi-nivel low/high/xhigh) no detallada |
| Parametros totales | 35B según la denominación del modelo (recuento sin verificar; no se ha inferido del tamaño de los pesos) |
| Parametros activos | A3B: ~3B activos por token según la denominación del modelo (no disponible un valor verificado en la ficha) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 2,5 bits en expertos enrutados y 8 bits en rutas siempre activas; tabla n-gram de 12,8 GB a 4 bits; etiqueta `2-bit` en el repo |
| Idiomas soportados | no disponible (la información de HF indica "no disponibles") |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `mlx`) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de la familia Qwen4: las rutas de atención, atención lineal, expertos compartidos y hyper-connections están siempre activas, mientras que los expertos enrutados aportan la mayor parte de los parámetros del MoE. Incorpora además una cabeza MTP (multi-token prediction) presente en el repo base (`e45bb952`, con pesos MTP actualizados).

El adaptador de Harness Hub (`harness-hub/Qwen4-35B-A3B-opencode-adapted`, revisión `2061455f`) se fusionó sobre los pesos BF16 de Qwen4 mediante la fórmula W + (alpha/r)·B·A en float32, sobre las 40 proyecciones de atención ajustadas. Sobre ese modelo fusionado, NetProjects aplica su receta LayerFit: más bits donde la sensibilidad medida lo justifica (8 bits en rutas activas), menos en los expertos enrutados (2,5 bits), con la tabla n-gram de 12,8 GB a 4 bits y mapeable en memoria. Las etiquetas de razonamiento (think) y los niveles de esfuerzo low/high/xhigh forman parte del flujo esperado. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y respuesta conversacional multi-turno.
- Entrada de imagen junto con texto (pipeline `image-text-to-text`).
- Llamada a herramientas y function calling estructurado; la ficha indica que el paquete pasó una prueba de tool call estructurado y uso del resultado.
- Comportamiento de agente de programación bajo OpenCode en los niveles de esfuerzo low, high y xhigh.
- Modo de razonamiento con etiquetas think y niveles de esfuerzo configurables.
- Capacidades multilingües: no disponible.
- Cabeza MTP (multi-token prediction) incluida en los pesos.
- Compatibilidad con el runtime de Qwen4 en oMLX 0.8.5 sobre Apple Silicon, incluidas las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` para equipos con menos memoria.
- La ficha no documenta visión más allá de la entrada de imagen indicada ni otras capacidades (audio, vídeo) por lo que no disponible.

## Casos de uso

- Agente de programación en local sobre Mac: ejecutar OpenCode con esta compilación permite trabajar sin red con un MoE adaptado al harness y con menor consumo de tokens de salida que el modelo sin adaptador, según las cifras del autor del adaptador.
- Resolución de incidencias en repositorios de código: el MTP y el adaptador OpenCode apuntan a tareas del tipo SWE-bench / Terminal-Bench, útiles para tasks de corrección de bugs y comandos de shell.
- Integración con herramientas externas vía function calling: el formato estructurado permite encadenar llamadas a APIs o scripts desde el agente.
- Análisis de capturas y documentos con imagen: para tareas donde el modelo debe leer una captura de error y proponer un arreglo de código.
- Automatización de trabajo de CI/CD asistida: generación y revisión de parches en pipelines, aprovechando el soporte de tool calling y el modo de esfuerzo de razonamiento.
- Evaluación de calidad de la cuantización en proyectos de investigación: comparar la fidelidad frente a los pesos BF16 fusionados usando los conjuntos documentados (texto/código y respuestas de chat).
- Despliegue privado en portátiles y Macs de gama alta: con mapeo de la tabla n-gram y offload a SSD puede operar en equipos de memoria moderada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo cuantizado en la información disponible. Las cifras del adaptador corresponden al modelo sin cuantizar y las reporta Harness Hub:

| Conjunto | Métrica | low | high | xhigh |
|---|---|---|---|---|
| SWE-bench Pro (unquantized, under OpenCode) | Reducción de tokens de salida por intento resuelto | 24-34% | 24-34% | 24-34% |
| SWE-bench Pro (unquantized, under OpenCode) | Cambio de precisión (puntos) | −2,6 | −2,6 | +1,3 |
| Terminal-Bench 2.1 (unquantized, under OpenCode) | Reducción de tokens de salida | 30-45% | 30-45% | 30-45% |
| Terminal-Bench 2.1 (unquantized, under OpenCode) | Cambio de precisión (puntos) | −3,0 | −1,4 | +2,4 |

Métricas de fidelidad de esta compilación frente al BF16 fusionado (mismos token ids):

| Conjunto | Posiciones | Top-1 | KL media (top-64) |
|---|---|---|---|
| Texto plano y código (24 ventanas) | 7.488 | 77,4% | 0,272 |
| Respuestas de chat (12 prompts) | 451 | 83,1% | 0,321 |

## Requisitos de hardware

- Repo de 27,8 GB; el propio autor advierte de que no hay una cifra de VRAM verificada por este motivo. El tamaño de pesos no debe inferirse del recuento de parámetros.
- Orientado a Apple Silicon (MLX); requiere el runtime de Qwen4 incluido en oMLX 0.8.5 vía Homebrew.
- Para Macs con menos memoria hay offload: `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled`.
- La tabla n-gram de 12,8 GB es mapeable en memoria, lo que reduce la presión de RAM en disco y SSD.
- No se indican GPU de NVIDIA; el despliegue está pensado para chips Apple. Opciones de ejecución: oMLX 0.8.5, o el ejecutor offline incluido `run_qwen4.py` con `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0`, `torchvision==0.29.2`.
- Existen otras compilaciones del mismo modelo: LayerFit MLX 3/4/5/6/8-bit, GGUF para llama.cpp con archivo de imagen, y variantes pi-adapted y Hermes-adapted.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Cuantización | Tamaño de repo | Estado del adaptador | Licencia |
|---|---|---|---|---|
| Este modelo | LayerFit MLX 2,5-bit | 27,8 GB | OpenCode fusionado | Apache 2.0 |
| Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-3bit | LayerFit MLX 3-bit | no disponible | OpenCode fusionado | Apache 2.0 |
| Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-4bit | LayerFit MLX 4-bit | no disponible | OpenCode fusionado | Apache 2.0 |
| Qwen4-35B-A3B-opencode-adapted-GGUF | GGUF (archivo de imagen) | no disponible | OpenCode fusionado | Apache 2.0 |
| Qwen4-35B-A3B-pi-adapted (MLX 4-bit / GGUF) | LayerFit MLX 4-bit / GGUF | no disponible | pi-adapted | Apache 2.0 |
| Qwen4-35B-A3B-hermes-adapted (MLX 4-bit / GGUF) | LayerFit MLX 4-bit / GGUF | no disponible | Hermes-adapted | Apache 2.0 |

La variante 2,5-bit es la más agresiva de la familia y la más ligera en tamaño de peso; las variantes de 3, 4, 5, 6 y 8 bits no incluyen tamaño de repo en la información disponible. Los benchmarks base de Qwen4-35B-A3B y las cifras de la familia sin adaptar no se detallan en la ficha, por lo que no se puede comparar rendimiento numérico entre variantes.

## Limitaciones y advertencias

- Quantización 2,5-bit en expertos: la fidelidad medida frente al BF16 fusionado es 77,4% de top-1 en texto y código y 83,1% en chat, con KL media de 0,272 y 0,321; hay divergencia no trivial frente al modelo original y conviene validar tareas críticas.
- El autor no ha ejecutado benchmarks sobre la versión cuantizada; las cifras de SWE-bench Pro y Terminal-Bench 2.1 son del adaptador sobre el modelo sin cuantizar.
- No hay información de idiomas soportados; no se puede asumir cobertura multilingüe sin verificarla.
- Longitud de contexto no disponible; no apta para tareas que exijan un contexto largo sin comprobación previa.
- Riesgo de alucinación inherente a modelos generativos: aplica igualmente al modo de agente de programación, con especial atencción en tool calls encadenadas.
- Sesgos conocidos no documentados en la información disponible.
- Licencia Apache 2.0, igual que Qwen4 y el adaptador; requiere respetar los términos de la licencia aunque no se documentan restricciones de uso comercial adicionales.
- Requiere conocer el runtime oMLX/Qwen4: no funciona con llama.cpp ni con vLLM en el formato entregado (las variantes GGUF están en otro repositorio).
- Repositorio con 47 descargas y 0 likes en el momento de la consulta: poca verificación comunitaria.
- No afiliado con Alibaba Group, el equipo Qwen, Harness Hub ni el proyecto OpenCode; no se provide soporte oficial.
- El modelo está etiquetado como `2-bit` en las etiquetas de HF aunque se describe como 2,5-bit en el nombre y en la ficha; discrepancias de etiquetado a tener en cuenta por los scripts de carga.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-2.5bit
- Modelo base: https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted
- Modelo Qwen4 base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- OpenCode: https://opencode.ai
- LayerFit (repositorio): https://github.com/internet-projects/layerfit
- NetProjects: https://netprojects.com
- Guía de ejecución de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Variantes OpenCode adapted: [MLX 3-bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-3bit), [MLX 4-bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-4bit), [MLX 5-bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-5bit), [MLX 6-bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-6bit), [MLX 8-bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-8bit), [GGUF](https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF)
- Variante sin adaptador: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-2.5bit
- Variantes pi-adapted: [MLX 4-bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit), [GGUF](https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-GGUF)
- Variantes Hermes-adapted: [MLX 4-bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit), [GGUF](https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF)
- Licencia: `LICENSE` dentro del repositorio
