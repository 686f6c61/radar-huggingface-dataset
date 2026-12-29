# netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-5bit

## Resumen

Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-5bit es una cuantización en 5 bits del modelo Qwen4-35B-A3B (140B de parámetros totales, 3B activos) con el adaptador Hermes de Harness Hub ya fusionado en los pesos, empaquetada en formato MLX para Apple Silicon por NetProjects el 22 de diciembre de 2026. El modelo resuelve un problema práctico: ejecutar sobre Mac un modelo MoE grande con capacidades de agente y visión, sin necesidad de cargar el adaptador por separado ni de exportar a un formato distinto de MLX.

El resultado ocupa 41,9 GB en el repositorio e incluye entrada de texto e imagen, tool calling y la cabeza MTP (multi-token prediction). La receta LayerFit de NetProjects asigna mayor precisión a las rutas sensibles (expertos compartidos y hyper-connections a 8 bits, atención entre 6 y 8 bits por capa) y deja los expertos enrutados y la tabla n-gram de 15,4 GB en 5 bits, con esta última mapeable en memoria.

Es relevante ahora porque el adaptador Hermes está sintonizado para funcionar con Hermes Agent en todos los niveles de esfuerzo de razonamiento y reporta reducciones de tokens de salida de entre el 12 % y el 38 % en tareas de agentes, con cambios de precisión de pocos puntos, lo que interesa a quien quiera desplegar agentes sobre hardware Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según la model card, Qwen4 con hyper-connections y MTP head), con adaptador Hermes fusionado |
| Parametros totales | 140B |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5-bit LayerFit MLX (expertos enrutados 5-bit, expertos compartidos y hyper-connections 8-bit, atención 6-8 bits por capa) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La model card describe Qwen4-35B-A3B como un modelo MoE con 140B de parámetros totales y 3B activos, con rutas de expertos compartidos, hyper-connections y una cabeza MTP de predicción multi-token. El adaptador Hermes de Harness Hub (revisión `0f0d0679`) se fusionó en los pesos BF16 de Qwen4 (revisión `e45bb952`, con los pesos MTP actualizados) mediante W + (alpha/r)·B·A en float32 sobre las 40 proyecciones de atención que entrena, por lo que no hace falta cargar el adaptador por separado.

La cuantización aplica la receta LayerFit de NetProjects, con los mismos ajustes que su build Qwen4 LayerFit MLX 5-bit: bits distribuidos según la sensibilidad medida por capa. La tabla n-gram de 15,4 GB también está en 5 bits y admite mapeo en memoria. No se ha informado del número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card no publica benchmarks propios de la versión cuantizada, sólo las cifras del adaptador medida sobre el modelo sin cuantizar.

## Capacidades

- Entrada de texto e imagen (pipeline `image-text-to-text`): la model card indica que la entrada de imagen está incluida.
- Generación de texto y respuestas conversacionales multi-turno.
- Tool calling y function calling: el autor confirma que la build pasó una llamada estructurada a herramienta y el uso de su resultado.
- Uso como agente dentro de Hermes Agent en los niveles de esfuerzo `low`, `high` y `xhigh`.
- Predicción multi-token (cabeza MTP) incluida en la build.
- Razonamiento con distintos niveles de esfuerzo, mediado por el adaptador Hermes.
- Capacidades multilingües: no disponibles; la model card no lista idiomas.
- Modelo MoE con 3B de parámetros activos, orientado a inferencia eficiente en un Mac.

## Casos de uso

- Agente de programación en macOS: el modelo puede sustituir al LLM de Hermes Agent en el flujo de parcheo de código dentro de un editor o terminal, con niveles de esfuerzo ajustables (`low`, `high`, `xhigh`) según la dificultad del ticket.
- Automatización de terminal y tareas de shell: dado que el adaptador se sintoniza en Terminal-Bench, encaja en flujos donde el agente ejecuta comandos, lee salidas y decide el siguiente paso.
- Servidor personal de inferencia en Apple Silicon: con oMLX 0.8.5 o el runner `run_qwen4.py`, el modelo se sirve localmente en un Mac para uso offline (la guía admite `HF_HUB_OFFLINE=1`).
- Preguntas sobre imágenes dentro de un asistente conversacional: el modelo acepta entrada de imagen y genera respuestas textuales, útil para revisar capturas o diagramas en local.
- Integración con herramientas estructuradas: la llamada a herramientas validada permite conectar el modelo a APIs internas y bases de datos con esquemas de entrada bien definidos.
- Reducción de coste en tokens de salida para agentes: los datos de Harness Hub indican entre un 12 % y un 38 % menos de tokens de salida en SWE-bench Pro y Terminal-Bench 2.1 con cambios de precisión de pocos puntos, útil cuando el coste por token o la latencia de salida son el cuello de botella.
- Experimentación en Mac de escritorio y portátiles: el offload de MoE y de la tabla PLE a SSD (`qwen4_ple_ssd_offload`, `moe_expert_offload_enabled`) permite ejecutarlo en equipos con menos memoria unificada que el tamaño completo del repositorio.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de esta build cuantizada. Sí recoge cifras de Harness Hub medidas sobre el modelo sin cuantizar con el adaptador Hermes; se reproducen aquí tal cual y no se atribuyen a la versión de 5 bits:

| Benchmark (modelo sin cuantizar, Hermes) | Reducción de tokens de salida | Cambio de precisión (low / high / xhigh) |
|---|---|---|
| SWE-bench Pro | 24-29 % por intento resuelto | +2,6 / +2,6 / -0,7 puntos |
| Terminal-Bench 2.1 | 12-38 % | -1,0 / -5,0 / -1,5 puntos |

Fidelidad frente a BF16 fusionado, medida con los mismos token ids:

| Conjunto | Posiciones | Concordancia top-1 | KL media (top-64) |
|---|---|---|---|
| Texto plano y código (24 ventanas) | 7.488 | 92,1 % | 0,027 |
| Respuestas de chat (12 prompts) | 451 | 92,7 % | 0,053 |

## Requisitos de hardware

- Repositorio de 41,9 GB: es el piso aproximado de memoria unificada o disco necesarios para los pesos de esta cuantización.
- Hardware objetivo: Apple Silicon (MLX). La model card no da cifras de VRAM ni de memoria unificada mínima por configuración.
- No hay soporte CUDA publicado para esta build; para GPU NVIDIA habría que usar la build GGUF del autor.
- En Macs con menos memoria unificada que el tamaño del modelo, la model card remite a los ajustes `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX, que descargan la tabla PLE y expertos MoE a SSD.
- Despliegue: oMLX 0.8.5 (instalación Homebrew `jundot/omlx/omlx`) o el runner incluido `run_qwen4.py`, que requiere `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0` y `torchvision==0.29.2`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión / formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-5bit | 140B / 3B activos | no disponible | 5-bit MLX safetensors | Apache 2.0 | Target Apple Silicon, adaptador Hermes fusionado |
| netprojects/Qwen4-35B-A3B-LayerFit-MLX-5bit (sin adaptador) | 140B / 3B activos | no disponible | 5-bit MLX safetensors | Apache 2.0 | Misma receta LayerFit, sin ajuste Hermes |
| netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF | 140B / 3B activos | no disponible | GGUF (cuantización no especificada) | Apache 2.0 | Para llama.cpp, incluye fichero de imagen |
| netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-{2.5,3,4,6,8}bit | 140B / 3B activos | no disponible | 2,5 a 8 bits MLX | Apache 2.0 | Variantes de precisión del mismo binomio |
| netprojects/Qwen4-35B-A3B-opencode-adapted / pi-adapted | 140B / 3B activos | no disponible | MLX y GGUF | Apache 2.0 | Mismo Qwen4 con otros adaptadores de Harness Hub |

## Limitaciones y advertencias

- No hay datos de benchmarks de la versión cuantizada; las cifras citadas corresponden al modelo sin cuantizar con el adaptador Hermes.
- La concordancia top-1 frente al BF16 fusionado es del 92,1 % en texto/código y del 92,7 % en chat, de modo que hay una divergencia medible respecto al modelo de referencia.
- La model card no lista idiomas soportados ni longitud de contexto; hay que verificarlos antes de usarlo en producción multilingüe o con prompts muy largos.
- Es una build exclusiva de Apple Silicon (MLX); no se distribuye para CUDA ni CPU. Para esos entornos hay que recurrir a la build GGUF.
- Requiere un stack específico (oMLX 0.8.5 y versiones fijadas de transformers, torch, torchvision y xgrammar); versiones distintas no están validadas según el autor.
- La cabeza MTP está incluida, pero la model card no documenta su uso en producción ni el impacto en latencia.
- Licencia Apache 2.0 permisiva, compatible con uso comercial, tanto del modelo base como del adaptador; NetProjects declara no estar afiliado a Alibaba Group, Qwen, Harness Hub ni Nous Research.
- LayerFit es una marca registrada de NetProjects: la receta de cuantización no es un formato estándar de MLX y depende de su flujo de generación.
- Riesgo de alucinación propio de un modelo de 3B activos en tareas de agentes: las cifras de Terminal-Bench 2.1 muestran pérdidas de hasta 5 puntos en esfuerzo `high`, lo que advierte de degradación en tareas largas y complejas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-5bit
- Modelo base con adaptador (Harness Hub): https://huggingface.co/harness-hub/Qwen4-35B-A3B-hermes-adapted
- Modelo Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de LayerFit: https://github.com/internet-projects/layerfit
- Hermes Agent (Nous Research): https://github.com/NousResearch/hermes-agent
- Build sin adaptador (LayerFit MLX 5-bit): https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-5bit
- Build GGUF con adaptador: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF
- Variantes Hermes adaptado: [2.5-bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-2.5bit), [3-bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-3bit), [4-bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit), [6-bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-6bit), [8-bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-8bit)
- Guía de ejecución de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Web de NetProjects: https://netprojects.com
