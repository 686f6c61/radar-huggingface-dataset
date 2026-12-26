# netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-3bit

## Resumen

Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-3bit es una compilación cuantizada a 3 bits en formato MLX del modelo Qwen4-35B-A3B de la familia Qwen, con el adaptador OpenCode de Harness Hub fusionado en los pesos. La publica NetProjects el 23 de diciembre de 2026 y está orientada a Apple Silicon, con un tamaño de repositorio de 30,9 GB y sin necesidad de cargar un adaptador aparte.

El adaptador OpenCode entrena al modelo para actuar como motor del agente de programación OpenCode en los tres niveles de esfuerzo de razonamiento (low, high y xhigh). Según Harness Hub, medido sobre el modelo sin cuantizar, reduce entre un 24 y un 34 % los tokens de salida por intento resuelto en SWE-bench Pro (con un cambio de precisión de −2,6 / −2,6 / +1,3 puntos) y entre un 30 y un 45 % en Terminal-Bench 2.1 (−3,0 / −1,4 / +2,4 puntos). Es relevante porque demuestra que una cuantización agresiva (3 bits en expertos enrutados, 8 bits en rutas críticas) puede mantener una fidelidad alta respecto al BF16 fusionado en hardware de consumo con memoria unificada.

La arquitectura es MoE (qwen4_moe) con 35B parámetros totales y 3B activos, e incluye entrada de imagen, tool calling y cabeza MTP. La cuantización LayerFit de NetProjects mantiene a 8 bits atención, atención lineal, expertos compartidos e hiperconexiones, mientras que los expertos enrutados quedan a 3 bits y la tabla n-gram de 12,8 GB queda a 4 bits con posibilidad de mapeo en memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con atencion lineal y cabeza MTP |
| Parametros totales | 35B (segun denominacion del modelo) |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit LayerFit (routed experts 3 bits; atencion, atencion lineal, shared experts e hyper-connections 8 bits; tabla n-gram 4 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (librearía mlx) |

## Arquitectura y entrenamiento

Modelo base Qwen4-35B-A3B (revision e45bb952, con pesos MTP actualizados), un Mixture-of-Experts con 35B parámetros totales y 3B activos. Sobre los pesos BF16 se fusionó el adaptador OpenCode de Harness Hub (revision 2061455f) mediante W + (alpha/r)·B·A en float32 sobre las 40 proyecciones de atención que entrena el adaptador. Posteriormente se aplicó la receta LayerFit de NetProjects, que asigna más bits a las capas medidas como sensibles y menos a las demás; en esta build los caminos siempre activos (atención, atención lineal, expertos compartidos, hiperconexiones) quedan a 8 bits y los expertos enrutados a 3 bits. La tabla n-gram de 12,8 GB se almacena a 4 bits y puede mapearse en memoria.

La model card detalla la fidelidad frente al modelo BF16 fusionado, medidas con los mismos token ids en ambos lados: 85,5 % de acuerdo top-1 y KL media (top-64) de 0,102 sobre texto plano y código (7.488 posiciones en 24 ventanas); 89,6 % de acuerdo top-1 y KL media de 0,140 sobre respuestas de chat (451 posiciones en 12 prompts). El adaptador sintoniza el modelo para operar como motor de OpenCode en los niveles low, high y xhigh de esfuerzo de razonamiento.

## Capacidades

- Generación de texto y conversación multi-turno.
- Entrada de imagen (pipeline image-text-to-text, probado con una pregunta sobre una imagen según la tarjeta).
- Generación de código y adaptación específica al agente de programación OpenCode en tres niveles de esfuerzo de razonamiento (low, high, xhigh).
- Tool calling y function calling, incluido uso del resultado de la herramienta (verificado en la tarjeta).
- Razonamiento multi-paso propio de un agente de código.
- Cabeza MTP incluida, compatible con decodificación especulativa.
- No se indica soporte de audio ni capacidades adicionales.

## Casos de uso

- Agente de programación local en Mac con Apple Silicon: uso directo como motor de OpenCode para tareas de edición y refactor de código, aprovechando el adaptador ya fusionado y los niveles de esfuerzo de razonamiento.
- Automatización de tareas en terminal: el adaptador está sintonizado para Terminal-Bench y reduce el número de tokens de salida por intento, lo que abarata y acelera ciclos agente-herramienta.
- Pipelines de CI/CD con tool calling: el soporte verificado de llamada a herramienta y de lectura de su resultado permite integrar el modelo en flujos que ejecutan scripts, parsean errores y proponen parches.
- Asistencia de código sobre hardware de consumo: con macos con memoria unificada amplia, la combinación de expertos enrutados a 3 bits y offload (qwen4_ple_ssd_offload, moe_expert_offload_enabled) permite ejecutar un MoE de 35B totales en equipos más pequeños que los estrictamente exigidos.
- Análisis de capturas o diagramas junto a texto: la modalidad imagen-texto permite consultas sobre imágenes dentro de un flujo conversacional.
- Investigación sobre cuantización: la build sirve como referencia reproducible de la receta LayerFit, con métricas de fidelidad (top-1 y KL) publicadas frente al BF16.

## Benchmarks y rendimiento

Resultados reportados por Harness Hub sobre el modelo sin cuantizar; NetProjects no ha evaluado la build cuantizada.

| Benchmark | Esfuerzo | Cambio de precisión | Reducción de tokens de salida |
|---|---|---|---|
| SWE-bench Pro | low | −2,6 puntos | 24–34 % |
| SWE-bench Pro | high | −2,6 puntos | 24–34 % |
| SWE-bench Pro | xhigh | +1,3 puntos | 24–34 % |
| Terminal-Bench 2.1 | low | −3,0 puntos | 30–45 % |
| Terminal-Bench 2.1 | high | −1,4 puntos | 30–45 % |
| Terminal-Bench 2.1 | xhigh | +2,4 puntos | 30–45 % |

Fidelidad de la build 3-bit frente al BF16 fusionado (mismos token ids):

| Conjunto de prueba | Posiciones | Acuerdo top-1 | KL media (top-64) |
|---|---|---|---|
| Texto plano y código (24 ventanas) | 7.488 | 85,5 % | 0,102 |
| Respuestas de chat (12 prompts) | 451 | 89,6 % | 0,140 |

No hay resultados propios (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Plataforma objetivo: Apple Silicon; requiere el runtime Qwen4 de la instalación de oMLX 0.8.5 (Homebrew) o el runner offline run_qwen4.py incluido.
- Tamaño de pesos: 30,9 GB (repositorio). No se dispone de estimación de VRAM por cuantización distinta de la indicada en la tarjeta.
- Memoria: no cabe en GPUs de consumo estándar por tamaño; está pensada para Macs con memoria unificada amplia. Las opciones qwen4_ple_ssd_offload y moe_expert_offload_enabled permiten ejecutarla en Macs más pequeños descargando componentes a SSD.
- Mapeo en memoria de la tabla n-gram de 12,8 GB (4 bits) para reducir presión de RAM.
- Despliegue: oMLX (servidor), run_qwen4.py (runner offline). Existe una build GGUF del mismo modelo para llama.cpp con archivo de imagen.
- Dependencias verificadas: transformers 5.25.1, xgrammar 0.2.9, torch 2.15.0, torchvision 0.29.2.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-opencode-adapted LayerFit MLX 3-bit (esta build) | 35B / 3B activos | no disponible | Top-1 85,5 % (texto y codigo), 89,6 % (chat) frente a BF16 | Apache 2.0 | Hugging Face, MLX |
| Misma build LayerFit MLX 2.5-bit | 35B / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Misma build LayerFit MLX 4-bit | 35B / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Versión GGUF para llama.cpp | 35B / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |

La model card referencia builds equivalentes en 2.5, 4, 5, 6 y 8 bits; no se han publicado métricas comparativas entre ellas. No hay otros modelos comparables con datos en la información disponible.

## Limitaciones y advertencias

- La cuantización a 3 bits introduce pérdida frente al BF16: el acuerdo top-1 es del 85,5 % en texto y código y del 89,6 % en chat, con KL media de 0,102 y 0,140 respectivamente.
- Los datos de SWE-bench Pro y Terminal-Bench 2.1 provienen de Harness Hub y corresponden al modelo sin cuantizar; la build cuantizada no ha sido evaluada en esas pruebas por NetProjects.
- Requiere Apple Silicon y el runtime Qwen4 de oMLX 0.8.5; no es portable a CUDA sin una build distinta (existe una GGUF para llama.cpp).
- La tabla n-gram de 12,8 GB consume memoria adicional; en Macs pequeños se depende de offload a SSD, con la degradación de latencia asociada.
- Riesgo de alucinación en generación de código y texto: consulte y verifique las salidas en producción, dado el 85,5 % de coincidencia top-1 respecto al modelo de referencia.
- Idioma y sesgos: no se especifican en la información disponible.
- Licencia Apache 2.0, la misma que Qwen4 y el adaptador; NetProjects no está afiliada a Alibaba Group, al equipo Qwen, a Harness Hub ni al proyecto OpenCode.
- Más allá de los resultados primarios, conviene validar el modelo en el flujo concreto de despliegue antes de producción.

## Enlaces

- [netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-3bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-3bit)
- [harness-hub/Qwen4-35B-A3B-opencode-adapted](https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted)
- [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [OpenCode](https://opencode.ai)
- [LayerFit (GitHub)](https://github.com/internet-projects/layerfit)
- [Build LayerFit MLX 3-bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-3bit)
- [Build LayerFit MLX 2.5-bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-2.5bit)
- [Build LayerFit MLX 4-bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-4bit)
- [Build LayerFit MLX 5-bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-5bit)
- [Build LayerFit MLX 6-bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-6bit)
- [Build LayerFit MLX 8-bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-8bit)
- [Build GGUF para llama.cpp](https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF)
- [pi adapted LayerFit MLX 4-bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit)
- [pi adapted GGUF](https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-GGUF)
- [Hermes adapted LayerFit MLX 4-bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit)
- [Hermes adapted GGUF](https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF)
- [Qwen4 run guide](https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md)
- [NetProjects](https://netprojects.com)
