# netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-5bit

## Resumen

Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-5bit es una cuantización de 5 bits en formato MLX del modelo Qwen4-35B-A3B al que se le ha fusionado el adaptador OpenCode de Harness Hub, pensada para ejecutarse en Apple Silicon. Lo publica NetProjects el 23 de diciembre de 2026 y el repositorio ocupa 41,9 GB. Al llevar el adaptador ya integrado en los pesos, no hace falta cargar un adaptador separado.

El adaptador OpenCode ajusta el modelo base para funcionar como motor del agente de programación OpenCode en los tres niveles de esfuerzo de razonamiento (`low`, `high` y `xhigh`). La cuantización emplea la receta LayerFit de NetProjects, que asigna más bits a las capas sensibles y menos a las que no lo son: las rutas siempre activas (atención, atención lineal, expertos compartidos y hiperconexiones) se mantienen en 8 bits, los expertos enrutados en 5 bits y la tabla n-gram de 12,8 GB en 4 bits con posibilidad de mapeo en memoria.

Su relevancia radica en que permite ejecutar localmente en Mac un modelo MoE de 35B con adaptación específica para agentes de código, manteniendo una alta fidelidad respecto al modelo BF16 fusionado: un 92,5% de coincidencia top-1 en texto y código (7.488 posiciones) y un 94,0% en respuestas de chat (451 posiciones), con KL medio top-64 de 0,027 y 0,041 respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (`qwen4_moe`); incluye atención, atención lineal, expertos compartidos, expertos enrutados e hiperconexiones; cabecera MTP incluida |
| Parametros totales | 35B según la denominación del modelo; recuento sin verificar (no se infiere del tamaño del repo) |
| Parametros activos | 3B según la denominación del modelo (no disponible el detalle verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LayerFit mixta: 8 bits en rutas siempre activas, 5 bits en expertos enrutados, 4 bits en tabla n-gram de 12,8 GB; build de 5 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (librería `mlx`) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de la familia Qwen4 del equipo Qwen. La model card menciona explícitamente atención lineal, expertos compartidos, hiperconexiones y una cabecera MTP (multi-token prediction). Sobre los pesos BF16 de Qwen4 (revisión `e45bb952`, con los pesos MTP actualizados) se fusionó el adaptador de Harness Hub (revisión `2061455f`) mediante la operación W + (alpha/r)·B·A en float32 sobre las 40 proyecciones de atención que entrena el adaptador.

Posteriormente NetProjects aplicó su receta LayerFit, que mide la sensibilidad de cada capa y reparte los bits en consecuencia, usando los mismos ajustes que su build Qwen4-35B-A3B-LayerFit-MLX-5bit. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo base. El adaptador de Harness Hub está orientado a mejorar la eficiencia del agente OpenCode: según sus mediciones sobre el modelo sin cuantizar, entre un 24 y un 34% menos de tokens de salida por intento resuelto en SWE-bench Pro y entre un 30 y un 45% menos en Terminal-Bench 2.1.

## Capacidades

- Generación de texto y código; el modelo está adaptado específicamente al agente de programación OpenCode.
- Entrada de imagen (pipeline `image-text-to-text`); la model card indica que la entrada de imagen está incluida.
- Llamada a herramientas (tool calling), con soporte de esquemas estructurados (la guía de ejecución menciona `xgrammar` para gramáticas de salida estructurada).
- Uso de agentes y razonamiento multi-paso, con tres niveles de esfuerzo de razonamiento (`low`, `high`, `xhigh`).
- Cabecera MTP (multi-token prediction) incluida en los pesos.
- Capacidades multilingües: no disponibles.
- Modos especiales (thinking, audio, visión más allá de la entrada de imagen): no disponibles.

## Casos de uso

- Agente de código local en macOS: ejecutar OpenCode con el modelo servido en local mediante oMLX 0.8.5, aprovechando el adaptador integrado para reducir tokens de salida en tareas de resolución de incidencias y edición de repositorios.
- Automatización de tareas de terminal: el adaptador está evaluado en Terminal-Bench 2.1, por lo que resulta adecuado para agentes que interpretan comandos y resultados de shell en entornos controlados.
- Asistencia de programación en portátil con Apple Silicon: al usar MLX y permitir mapeo en memoria de la tabla n-gram, puede ejecutarse en Macs con memoria unificada limitada valiéndose de las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX.
- Análisis de capturas y diagramas con texto asociado: con entrada de imagen y salida de texto puede describir pantallas de error, diagramas de arquitectura o documentación escaneada.
- Llamadas a herramientas con salida estructurada: usar el soporte de tool calling y gramáticas para integrar el modelo en flujos que consultan APIs o sistemas internos.
- Prototipado de agentes multi-paso en investigación: el modelo permite experimentar con distintos niveles de esfuerzo de razonamiento y medir coste en tokens frente a precisión sin depender de servicios en la nube.
- Inferencia offline: el repositorio incluye un ejecutor offline `run_qwen4.py` que permite su uso sin conexión con `HF_HUB_OFFLINE=1`.

## Benchmarks y rendimiento

Los datos de la model card corresponden al adaptador medido sobre el modelo sin cuantizar (no se han publicado benchmarks del build cuantizado):

| Benchmark | Nivel de esfuerzo | Cambio de precisión | Reducción de tokens de salida |
|---|---|---|---|
| SWE-bench Pro | low | −2,6 puntos | 24-34% |
| SWE-bench Pro | high | −2,6 puntos | 24-34% |
| SWE-bench Pro | xhigh | +1,3 puntos | 24-34% |
| Terminal-Bench 2.1 | low | −3,0 puntos | 30-45% |
| Terminal-Bench 2.1 | high | −1,4 puntos | 30-45% |
| Terminal-Bench 2.1 | xhigh | +2,4 puntos | 30-45% |

Fidelidad de la cuantización frente al modelo BF16 fusionado (mismos token ids en ambos lados):

| Conjunto de prueba | Posiciones | Coincidencia top-1 | KL medio (top-64) |
|---|---|---|---|
| Texto y código (24 ventanas) | 7.488 | 92,5% | 0,027 |
| Respuestas de chat (12 prompts) | 451 | 94,0% | 0,041 |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- Peso del repositorio: 41,9 GB. La model card no infiere tamaño de pesos ni VRAM a partir del recuento de parámetros; la memoria necesaria debe calcularse a partir de los ficheros reales.
- Plataforma objetivo: Apple Silicon (formato MLX). No se indica compatibilidad con CUDA.
- Opciones de despliegue: runtime Qwen4 de oMLX 0.8.5 (instalación vía Homebrew `jundot/omlx/omlx`), ya sea sirviendo el modelo con oMLX o mediante el ejecutor offline `run_qwen4.py` incluido. Para llama.cpp existe una build GGUF separada del mismo modelo (`netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF`).
- Dependencias declaradas en la guía de ejecución: `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0`, `torchvision==0.29.2`.
- Para Macs con menos memoria unificada, oMLX ofrece `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled`, y la tabla n-gram de 12,8 GB puede mapearse en memoria.
- Latencia y throughput: no disponibles.
- GPU compatibles (A100, H100, RTX 4090, etc.): no disponibles para este build; las build GGUF publicadas por el mismo autor están orientadas a llama.cpp.

## Comparativa con modelos similares

| Build | Cuantización | Formato / runtime | Tamaño del repo | Licencia |
|---|---|---|---|---|
| netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-5bit | 5 bits LayerFit | MLX (Apple Silicon) | 41,9 GB | Apache 2.0 |
| netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-2.5bit | 2,5 bits LayerFit | MLX | no disponible | Apache 2.0 |
| netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-3bit | 3 bits LayerFit | MLX | no disponible | Apache 2.0 |
| netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-4bit | 4 bits LayerFit | MLX | no disponible | Apache 2.0 |
| netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-6bit | 6 bits LayerFit | MLX | no disponible | Apache 2.0 |
| netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-8bit | 8 bits LayerFit | MLX | no disponible | Apache 2.0 |
| netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF | no disponible | GGUF / llama.cpp | no disponible | Apache 2.0 |
| harness-hub/Qwen4-35B-A3B-opencode-adapted | BF16 (sin cuantizar) | no disponible | no disponible | Apache 2.0 |
| netprojects/Qwen4-35B-A3B-LayerFit-MLX-5bit | 5 bits LayerFit | MLX | no disponible | Apache 2.0 |

Diferencias: los builds GGUF están orientados a llama.cpp y el resto usa MLX. Las variantes 2,5/3/4/6/8 bits permiten ajustar el equilibrio memoria-fidelidad. Los builds con adaptador `pi` y `hermes` en lugar de `opencode` existen en MLX 4-bit y GGUF. No se dispone de datos comparativos de rendimiento entre builds.

## Limitaciones y advertencias

- No se han publicado benchmarks del build cuantizado; las cifras de SWE-bench Pro y Terminal-Bench 2.1 son mediciones de Harness Hub sobre el modelo sin cuantizar. La fidelidad medida (92,5% y 94,0% de coincidencia top-1) implica una pérdida frente al BF16, mayor en tareas largas o sensibles.
- El campo de idiomas no está disponible; no se puede asumir cobertura multilingüe sin comprobación.
- Solo hay soporte MLX; no se indica compatibilidad con CUDA ni con GPUs NVIDIA en este repositorio. Para llama.cpp debe usarse la build GGUF.
- La longitud de contexto no está publicada en la información disponible.
- Riesgo de alucinación y sesgos: no hay informes específicos para este modelo; se recomienda evaluación propia antes de usarlo en producción.
- Licencia Apache 2.0 igual que Qwen4 y el adaptador; no se detallan restricciones adicionales de uso comercial.
- El recuento de parámetros figura sin verificar; el tamaño del repo (41,9 GB) no debe usarse como estimación directa de peso o VRAM.
- NetProjects no está afiliado a Alibaba Group, el equipo Qwen, Harness Hub ni el proyecto OpenCode. LayerFit es una marca registrada de NetProjects.
- Los requisitos de la guía de ejecución fijan versiones concretas de `transformers` (5.25.1) y `xgrammar` (0.2.9); otras versiones no están verificadas por el autor.

## Enlaces

- Repositorio HF: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-5bit
- Modelo base (adaptado): https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted
- Modelo Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- OpenCode: https://opencode.ai
- Guía de ejecución Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Receta LayerFit: https://github.com/internet-projects/layerfit
- NetProjects: https://netprojects.com
- Builds alternativos del mismo autor:
  - https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-2.5bit
  - https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-3bit
  - https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-4bit
  - https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-6bit
  - https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-8bit
  - https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF
  - https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-5bit
  - https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit
  - https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-GGUF
  - https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit
  - https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF
