# netprojects/Qwen4-35B-A3B-pi-adapted-MLX-6bit

## Resumen

Qwen4 35B A3B pi adapted MLX 6-bit es una compilación cuantizada a 6 bits en formato MLX del modelo Qwen4-35B-A3B de la familia Qwen, con el adaptador pi de Harness Hub ya fusionado en los pesos. Lo publica NetProjects, que aplica su receta de cuantización LayerFit para Apple Silicon: mantiene las rutas siempre activas a 8 bits y deja los expertos enrutados a 6 bits. Los pesos ocupan 48,7 GB y no requieren cargar un adaptador por separado.

El adaptador pi ajusta el modelo base para funcionar como motor del agente de programación pi en los niveles de esfuerzo de razonamiento `low`, `high` y `xhigh`. Según Harness Hub, sobre el modelo sin cuantizar mantiene la precisión del base dentro del margen de ruido y reduce entre un 9 y un 11 % los tokens de salida en Terminal-Bench 2.1 y entre un 19 y un 33 % en SWE-bench Pro, con menos llamadas a herramientas por intento resuelto. NetProjects no ha replicado esos benchmarks sobre esta versión cuantizada.

La ficha es relevante porque ofrece una ruta de despliegue local en Macs con Apple Silicon (vía oMLX) para un modelo MoE de 35B con entrada de imagen, tool calling y cabeza MTP, con métricas de fidelidad frente al BF16 fusionado (92,6 % de acuerdo top-1 en texto y código, 95,8 % en respuestas de chat).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4, con atención lineal y hyper-connections según la receta LayerFit) |
| Parametros totales | 35B (según la denominación del modelo; recuento no verificado en la información disponible) |
| Parametros activos | 3B (según la denominación A3B; recuento no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits MLX (LayerFit): rutas siempre activas a 8 bits, expertos enrutados y tabla n-gram a 6 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 48,7 GB |

## Arquitectura y entrenamiento

El modelo es una variante de Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B de parámetros totales y 3B activos por token, según la nomenclatura del autor. La receta LayerFit de NetProjects asigna más bits a las capas que muestran mayor sensibilidad medida: atención, atención lineal, expertos compartidos y hyper-connections se conservan a 8 bits, mientras que los expertos enrutados se cuantizan a 6 bits. La tabla n-gram de 17,9 GB también está a 6 bits y se puede mapear en memoria.

El adaptador pi de Harness Hub (revisión `a611deb0`) se fusionó en los pesos BF16 de Qwen4 (revisión `e45bb952`, con los pesos MTP actualizados) mediante la operación W + (alpha/r)·B·A en float32 sobre las 40 proyecciones de atención que entrena. El ajuste cubre los tres niveles de esfuerzo de razonamiento de pi. No se han publicado en la información disponible el número de tokens de entrenamiento del base, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto y respuestas conversacionales multi-turno.
- Entrada de imagen (pipeline `image-text-to-text`).
- Tool calling y function calling; la model card indica que la build incluye soporte de herramientas y pasó una prueba de llamada estructurada con uso del resultado.
- Uso como agente de programación integrado en pi, con niveles de razonamiento `low`, `high` y `xhigh`.
- Cabeza MTP (multi-token prediction) incluida en los pesos.
- Razonamiento multi-paso orientado a tareas de ingeniería de software.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agente de programación local en Apple Silicon: usar el modelo como backend de pi en un Mac para resolver tareas de edición de código con tool calling y reducción de tokens de salida medida en Terminal-Bench 2.1 y SWE-bench Pro.
- Revisión de código en pipelines de CI: el modelo puede recibir diffs y contexto de repositorio y emitir llamadas estructuradas a herramientas para consultar ficheros o ejecutar comprobaciones antes de comentar el cambio.
- Preguntas sobre capturas o diagramas técnicos: al aceptar entrada de imagen, permite describir pantallas de error, diagramas de arquitectura o capturas de interfaz dentro de un flujo de soporte a desarrollo.
- Asistente de terminal y automatización de shell: el soporte de function calling permite encadenar comandos y leer sus resultados dentro de un agente con nivel de esfuerzo configurable.
- Prototipado de agentes en local sin GPU NVIDIA: la build MLX se sirve con oMLX en macOS y permite iterar sobre prompts y herramientas sin subir datos a la nube.
- Despliegue en Macs con poca memoria unificada: las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX descargan parte de la tabla n-gram y de los expertos a SSD, lo que permite ejecutar la build en equipos más pequeños que los 48,7 GB de pesos.
- Evaluación de cuantizaciones: útil para comparar fidelidad y latencia frente al BF16 fusionado antes de adoptar una versión de menor precisión (2,5, 3, 4, 5 u 8 bits) del mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo base en la información disponible. La model card incluye las cifras que Harness Hub reporta para el adaptador pi sobre el modelo sin cuantizar, y una tabla de fidelidad de esta build frente al BF16 fusionado:

| Prueba | Posiciones | Acuerdo top-1 | KL media (top-64) |
|---|---|---|---|
| Texto y código plano (24 ventanas) | 7.488 | 92,6 % | 0,022 |
| Respuestas de chat (12 prompts) | 451 | 95,8 % | 0,035 |

| Métrica reportada por Harness Hub (modelo sin cuantizar, bajo pi) | Resultado |
|---|---|
| Precisión frente al modelo base en cada nivel de esfuerzo | Igual dentro del margen de ruido |
| Tokens de salida en Terminal-Bench 2.1 | 9-11 % menos |
| Tokens de salida en SWE-bench Pro | 19-33 % menos |
| Llamadas a herramientas por intento resuelto | Menos que el base |

NetProjects indica explícitamente que no ha medido los benchmarks sobre la versión cuantizada.

## Requisitos de hardware

- Pesos: 48,7 GB en formato MLX de 6 bits; requiere memoria unificada suficiente para cargar el modelo completo o usar las opciones de descarga a SSD de oMLX.
- Plataforma: Apple Silicon exclusivamente, con el runtime de Qwen4 incluido en la instalación de oMLX 0.8.5 vía Homebrew.
- En Macs con menos memoria unificada que los pesos, la model card menciona `qwen4_ple_ssd_offload` (tabla n-gram) y `moe_expert_offload_enabled` (expertos) para descargar a SSD.
- Despliegue: oMLX para servir el modelo, o el runner offline incluido `run_qwen4.py` con dependencias `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0` y `torchvision==0.29.2`.
- GPU NVIDIA (A100, H100, RTX) y servidores vLLM, TGI o llama.cpp: no disponibles para esta build MLX; el autor publica una versión GGUF separada para llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| netprojects/Qwen4-35B-A3B-pi-adapted-MLX-6bit | 35B totales, 3B activos (denominación) | No disponible | 6 bits MLX, 48,7 GB | Apache 2.0 | Apple Silicon (oMLX) |
| netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit | Mismo base | No disponible | 4 bits MLX | Apache 2.0 | Apple Silicon |
| netprojects/Qwen4-35B-A3B-pi-adapted-MLX-8bit | Mismo base | No disponible | 8 bits MLX | Apache 2.0 | Apple Silicon |
| netprojects/Qwen4-35B-A3B-pi-adapted-GGUF | Mismo base | No disponible | GGUF | Apache 2.0 | llama.cpp |
| harness-hub/Qwen4-35B-A3B-pi-adapted | Mismo base | No disponible | BF16 | Apache 2.0 | Multiplataforma |
| Qwen/Qwen4-35B-A3B | Mismo base sin adaptador pi | No disponible | BF16 | Apache 2.0 | Multiplataforma |

No se dispone de datos de modelos de otras familias para comparar en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al tratarse de un derivado de Qwen4, hereda los del modelo base.
- Riesgo de alucinación: no cuantificado; el adaptador pi está orientado a tareas de agente con herramientas, donde la verificación recae en las propias herramientas.
- Fidelidad limitada de la cuantización: el acuerdo top-1 frente al BF16 es del 92,6 % en texto y código, lo que implica divergencias en una parte de las posiciones generadas.
- Los benchmarks de Terminal-Bench 2.1 y SWE-bench Pro son cifras de Harness Hub sobre el modelo sin cuantizar y no han sido reproducidos por NetProjects en esta build.
- Alcance de plataforma: solo Apple Silicon con MLX y el runtime Qwen4 de oMLX; no es desplegable directamente en vLLM, TGI o llama.cpp (para ello existe la build GGUF separada).
- El repositorio indica 92,6 GB de tamaño total frente a 48,7 GB de pesos; conviene comprobar el espacio en disco antes de la descarga.
- Longitud de contexto e idiomas soportados no están documentados en la información disponible, lo que impide garantizar el comportamiento en ventanas largas o en idiomas distintos del inglés.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de cambios; NetProjects no está afiliado a Alibaba, al equipo Qwen, a Harness Hub ni a Earendil.
- Los pesos se actualizaron el 23 de diciembre de 2026 a la nueva versión «all-effort» del adaptador; los repositorios fueron creados el 9 de diciembre, así que conviene fijar la revisión en producción.

## Enlaces

- Repositorio principal: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-MLX-6bit
- Modelo base con adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted
- Modelo Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Agente pi: https://github.com/earendil-works/pi
- Guía de ejecución de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Build LayerFit MLX 6-bit sin adaptador: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-6bit
- Builds alternativas: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-2.5bit, https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-3bit, https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit, https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-5bit, https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-MLX-8bit, https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-GGUF
- Otras adaptaciones de Harness Hub: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-4bit, https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF, https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit, https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF
- Sitio de NetProjects: https://netprojects.com
