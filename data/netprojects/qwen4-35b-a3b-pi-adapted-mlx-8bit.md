# netprojects/Qwen4-35B-A3B-pi-adapted-MLX-8bit

## Resumen

`netprojects/Qwen4-35B-A3B-pi-adapted-MLX-8bit` es una cuantización en 8 bits para Apple Silicon (formato MLX) del modelo Qwen4-35B-A3B, un modelo MoE de la familia Qwen4 al que se ha fusionado el adaptador "pi" de Harness Hub. El adaptador ajusta el modelo base para operar como motor del agente de programación pi en todos sus niveles de esfuerzo de razonamiento (low, high y xhigh). La cuantización la publica NetProjects el 23 de diciembre de 2026 mediante su receta LayerFit, con pesos de 62,0 GB y sin necesidad de cargar un adaptador aparte.

El interés de esta build reside en que ofrece un modelo de razonamiento y programación de gran tamaño (35B parámetros totales, 3B activos) ejecutable en Macs con memoria unificada, con soporte de entrada de imagen, tool calling y cabeza MTP. La cuantización mantiene las rutas siempre activas (atención, atención lineal, expertos compartidos y hyper-connections) en 8 bits, mientras que la tabla n-gram de 12,8 GB se comprime a 4 bits y puede mapearse en memoria. Frente a los pesos BF16 fusionados, la build conserva un 93,2 % de acuerdo top-1 en texto y código y un 96,0 % en respuestas de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer con atención lineal y hyper-connections (según la model card) |
| Parametros totales | 35B (según el nombre del modelo; el recuento no está verificado) |
| Parametros activos | 3B (según el nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 8-bit (LayerFit); tabla n-gram en 4-bit mapeable en memoria |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (librería mlx); tamaño de pesos 62,0 GB |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un MoE de la familia Qwen4 con 35B parámetros totales y 3B activos. La build incorpora atención lineal, expertos compartidos y hyper-connections, además de una cabeza MTP (multi-token prediction) y una tabla n-gram de 12,8 GB. Sobre los pesos BF16 de Qwen4 (revisión `e45bb952`, con pesos MTP actualizados) se fusionó el adaptador pi de Harness Hub (revisión `a611deb0`) mediante la operación W + (alpha/r)·B·A en float32 sobre las 40 proyecciones de atención que entrena el adaptador.

La cuantización aplica la receta LayerFit de NetProjects: asigna más bits a las capas de mayor sensibilidad medida y menos a las de menor impacto. Las rutas siempre activas (atención, atención lineal, expertos compartidos y hyper-connections) permanecen en 8 bits, los expertos enrutados también en 8 bits y la tabla n-gram se reduce a 4 bits. Según Harness Hub, el adaptador pi, medido sobre el modelo sin cuantizar, mantiene la precisión del modelo base dentro del margen de ruido en cada nivel de esfuerzo, reduce entre un 9 y un 11 % los tokens de salida en Terminal-Bench 2.1 y entre un 19 y un 33 % en SWE-bench Pro, y realiza menos llamadas a herramientas por intento resuelto. NetProjects no ha evaluado la build cuantizada en esos benchmarks.

## Capacidades

- Generación de texto y código, con modo de razonamiento configurable en tres niveles de esfuerzo (low, high y xhigh).
- Entrada de imagen (pipeline image-text-to-text); la model card indica que el paquete pasa una pregunta sobre imagen.
- Tool calling y function calling estructurado; la model card confirma una llamada a herramienta estructurada y el uso del resultado.
- Operación como agente de programación multi-paso bajo el arnés pi.
- Cabeza MTP (multi-token prediction) incluida en los pesos.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agente de programación en local sobre Mac: el modelo está ajustado para el arnés pi en los tres niveles de esfuerzo, de modo que puede resolver tareas de edición de repositorio con menos tokens de salida y menos llamadas a herramientas que el modelo base, según los datos de Harness Hub.
- Asistencia de código en un IDE o CLI: con tool calling estructurado y cabeza MTP, puede integrarse en flujos de edición de ficheros, ejecución de tests y parcheo iterativo sin salir del equipo del desarrollador.
- Análisis de capturas y diagramas: al aceptar imagen como entrada, sirve para interpretar errores en pantalla, diagramas de arquitectura o capturas de interfaces y devolver código o diagnósticos.
- Automatización de tareas de terminal: el adaptador reporta mejoras en Terminal-Bench 2.1, por lo que encaja en agentes que ejecutan comandos y verifican resultados en shell.
- Prototipado de pipelines agénticos: al ser una build MLX con runtime oMLX, permite probar arneses propios (tool calling, multi-step) en Apple Silicon sin depender de GPUs dedicadas.
- Despliegue en equipos con memoria unificada limitada: las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX permiten descargar parte de los expertos a SSD en Macs más pequeños.
- Evaluación de cuantizaciones: la tabla de fidelidad frente a BF16 (93,2 % top-1 en texto y código, 96,0 % en chat) lo hace útil como referencia para comparar recetas de cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo cuantizado en la información disponible. La model card incluye métricas de fidelidad frente a los pesos BF16 fusionados y cifras del adaptador medidas por Harness Hub sobre el modelo sin cuantizar:

| Prueba | Posiciones | Acuerdo top-1 | KL media (top-64) |
|---|---|---|---|
| Texto y código (24 ventanas) | 7.488 | 93,2 % | 0,019 |
| Respuestas de chat (12 prompts) | 451 | 96,0 % | 0,025 |

Datos del adaptador pi reportados por Harness Hub (modelo sin cuantizar, bajo pi): misma precisión que el modelo base dentro del ruido en cada nivel de esfuerzo, 9-11 % menos tokens de salida en Terminal-Bench 2.1 y 19-33 % menos en SWE-bench Pro, con menos llamadas a herramientas por intento resuelto.

## Requisitos de hardware

- Pesos de 62,0 GB en MLX 8-bit; el repositorio ocupa 114,7 GB, por lo que se necesita ese espacio en disco para descargarlo.
- Diseñado para Apple Silicon con memoria unificada; el tamaño de pesos implica un Mac con al menos 64 GB de memoria unificada para carga completa, y más si se quiere margen para contexto y KV cache.
- En Macs más pequeños, oMLX ofrece `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` para descargar parte de los expertos a SSD.
- La tabla n-gram de 12,8 GB en 4-bit es mapeable en memoria, lo que reduce la presión sobre la RAM.
- Opciones de despliegue: oMLX 0.8.5 (instalación Homebrew con runtime Qwen4) o el runner offline incluido `run_qwen4.py`, con dependencias `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0` y `torchvision==0.29.2`.
- GPU dedicadas (A100, H100, RTX 4090): no aplica a esta build, que es específica de MLX/Apple Silicon; para esas plataformas existen otras builds del mismo modelo (GGUF, otras cuantizaciones LayerFit).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| netprojects/Qwen4-35B-A3B-pi-adapted-MLX-8bit | 35B totales / 3B activos (no verificado) | no disponible | MLX safetensors 8-bit | Apache 2.0 | Esta build; 62,0 GB de pesos |
| netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit | 35B / 3B | no disponible | MLX 4-bit | Apache 2.0 | Misma receta, menos bits; menor tamaño |
| netprojects/Qwen4-35B-A3B-pi-adapted-GGUF | 35B / 3B | no disponible | GGUF | Apache 2.0 | Para llama.cpp; incluye fichero de imagen |
| Qwen/Qwen4-35B-A3B | 35B / 3B | no disponible | BF16 | Apache 2.0 | Modelo base sin adaptador ni cuantizar |
| harness-hub/Qwen4-35B-A3B-pi-adapted | 35B / 3B | no disponible | BF16 con adaptador | Apache 2.0 | Base directa de esta build |

No hay datos de benchmarks comparativos publicados para estas builds en la información disponible.

## Limitaciones y advertencias

- La build está restringida a MLX y Apple Silicon; no es directamente desplegable en CUDA ni en GPUs dedicadas.
- El recuento de parámetros (35B totales, 3B activos) procede del nombre del modelo y no está verificado; no debe inferirse VRAM ni tamaño de pesos a partir de él.
- NetProjects no ha evaluado la build cuantizada en Terminal-Bench 2.1 ni en SWE-bench Pro; las cifras de mejora del adaptador corresponden al modelo sin cuantizar.
- La cuantización introduce pérdida de fidelidad medible: 93,2 % de acuerdo top-1 en texto y código y 96,0 % en chat frente a BF16, con KL media de 0,019 y 0,025 respectivamente.
- La longitud de contexto y los idiomas soportados no están documentados en la información disponible.
- Riesgo de alucinación y sesgos: no documentados en la model card; deben evaluarse antes de uso en producción.
- Licencia Apache 2.0, igual que Qwen4 y el adaptador; el proyecto no está afiliado a Alibaba Group, al equipo Qwen, a Harness Hub ni a Earendil.
- El repositorio ocupa 114,7 GB, muy por encima de los 62,0 GB de pesos, lo que exige planificar el espacio en disco.
- El runtime requiere versiones concretas de dependencias (`transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0`, `torchvision==0.29.2`) y oMLX 0.8.5; otras combinaciones no están validadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador pi de Harness Hub: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted
- Repositorio LayerFit: https://github.com/internet-projects/layerfit
- Agente pi: https://github.com/earendil-works/pi
- Guía de ejecución de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Build LayerFit MLX 8-bit sin adaptador: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-8bit
- Build pi adapted LayerFit MLX 2.5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-2.5bit
- Build pi adapted LayerFit MLX 3-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-3bit
- Build pi adapted LayerFit MLX 4-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit
- Build pi adapted LayerFit MLX 5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-5bit
- Build pi adapted MLX 6-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-MLX-6bit
- Build pi adapted GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-GGUF
- Build OpenCode adapted LayerFit MLX 4-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-4bit
- Build OpenCode adapted GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF
- Build Hermes adapted LayerFit MLX 4-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit
- Build Hermes adapted GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF
- Sitio de NetProjects: https://netprojects.com
