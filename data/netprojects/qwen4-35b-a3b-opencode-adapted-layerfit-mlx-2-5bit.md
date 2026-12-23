# netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-2.5bit

## Resumen

Esta ficha describe `netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-2.5bit`, una cuantizacion de 2,5 bits en formato MLX del modelo Qwen4 35B A3B (arquitectura MoE) con el adaptador OpenCode de Harness Hub ya fusionado en los pesos. El modelo base es `harness-hub/Qwen4-35B-A3B-opencode-adapted`, que a su vez deriva de `Qwen/Qwen4-35B-A3B` de la familia Qwen. El resultado es un unico paquete de pesos de 27,8 GB pensado para Apple Silicon, sin necesidad de cargar un adaptador por separado.

El adaptador OpenCode ajusta el modelo para funcionar como motor del agente de programacion OpenCode en los tres niveles de esfuerzo de razonamiento (`low`, `high` y `xhigh`). Segun Harness Hub, medido sobre el modelo sin cuantizar, esto reduce entre un 24 y un 34 % los tokens de salida por intento resuelto en SWE-bench Pro, con una variacion de precision de -2,6 / -2,6 / +1,3 puntos, y entre un 30 y un 45 % en Terminal-Bench 2.1, con -3,0 / -1,4 / +2,4 puntos. NetProjects no ha replicado esos benchmarks sobre la version cuantizada.

La cuantizacion LayerFit concentra los bits donde la sensibilidad medida es mayor: las rutas siempre activas (atencion, atencion lineal, expertos compartidos y hyper-connections) se mantienen en 8 bits, los expertos enrutados bajan a 2,5 bits y una tabla n-gram de 12,8 GB queda en 4 bits y se puede mapear en memoria. El paquete incluye entrada de imagen, tool calling y la cabeza MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion lineal, expertos compartidos, hyper-connections y cabeza MTP; cuantizacion LayerFit |
| Parametros totales | 35B (segun el identificador del modelo; recuento no verificado) |
| Parametros activos | 3B (segun el identificador "A3B"; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2,5 bits en expertos enrutados, 8 bits en rutas siempre activas, 4 bits en tabla n-gram; build MLX |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors) |
| Tamano del repo | 27,8 GB |
| Pipeline | image-text-to-text |
| Libreria | mlx |
| Modelo base | harness-hub/Qwen4-35B-A3B-opencode-adapted (revision 2061455f); Qwen4 revision e45bb952 |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos (MoE) de la familia Qwen4, con 35B de parametros totales y 3B activos segun la nomenclatura del identificador. La model card menciona explicitamente atencion estandar, atencion lineal, expertos compartidos, hyper-connections y una cabeza MTP (multi-token prediction), lo que sugiere decodificacion especulativa nativa mediante prediccion de varios tokens. No se detalla el numero de capas, dimensiones ni la composicion del dataset de preentrenamiento.

El adaptador OpenCode de Harness Hub se fusiono en los pesos BF16 de Qwen4 mediante la formula W + (alpha/r)·B·A en float32, sobre las 40 proyecciones de atencion que entrena. La cuantizacion posterior aplica LayerFit, la receta de NetProjects que asigna bits en funcion de la sensibilidad medida por capa. La model card reporta la fidelidad frente al modelo BF16 fusionado con los mismos token ids: 77,4 % de acuerdo top-1 y KL media (top-64) de 0,272 sobre 7.488 posiciones de texto y codigo; y 83,1 % de acuerdo top-1 con KL media de 0,321 sobre 451 posiciones en 12 prompts de chat. No se especifican datos de RLHF, DPO ni el volumen de tokens de entrenamiento.

## Capacidades

- Generacion de texto y codigo, con soporte de razonamiento en tres niveles de esfuerzo (`low`, `high`, `xhigh`) heredados del adaptador OpenCode.
- Entrada de imagen (pipeline image-text-to-text); la model card confirma que el paquete paso una pregunta sobre imagen.
- Tool calling y function calling estructurados; la model card confirma una llamada estructurada y el uso del resultado de la herramienta.
- Uso como agente de programacion multi-paso en el entorno OpenCode.
- Cabeza MTP incluida para decodificacion especulativa.
- Capacidades multilingues: no disponible.
- Modo de pensamiento: el adaptador define niveles de esfuerzo, pero no se documenta el formato exacto de las etiquetas think.

## Casos de uso

- Agente de programacion en local sobre Mac: el modelo se sirve con oMLX 0.8.5 o con el runner incluido `run_qwen4.py` y actua como backend de OpenCode, con tool calling y niveles de esfuerzo ajustables segun la tarea.
- Resolucion de incidencias en repositorios (estilo SWE-bench): el adaptador OpenCode esta entrenado para reducir tokens de salida por intento resuelto, lo que abarata y acelera ciclos de correccion de bugs en pipelines de agentes.
- Automatizacion de terminal y tareas de sistema (estilo Terminal-Bench): el modelo puede ejecutar comandos via tool calling y encadenar pasos con el resultado de cada herramienta.
- Asistente de codigo con entrada visual: al aceptar imagenes, puede interpretar capturas de pantalla de errores, diagramas de arquitectura o interfaces para generar codigo o diagnosticos.
- Prototipado en Apple Silicon sin GPU dedicada: con 27,8 GB de pesos y opciones de offload (`qwen4_ple_ssd_offload`, `moe_expert_offload_enabled`) puede ejecutarse en Macs con memoria unificada limitada.
- Evaluacion de cuantizacion: util como referencia para comparar fidelidad de LayerFit 2,5 bits frente a los builds de 3 y 4 bits del mismo modelo con los mismos prompts.
- Integracion en flujos de chat multimodal: el pipeline image-text-to-text permite conversaciones con imagenes y texto en un unico modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del build cuantizado en la informacion disponible. Harness Hub reporta, sobre el modelo sin cuantizar bajo OpenCode:

| Benchmark | Metrica | low | high | xhigh |
|---|---|---|---|---|
| SWE-bench Pro | Reduccion de tokens de salida por intento resuelto | 24-34 % | 24-34 % | 24-34 % |
| SWE-bench Pro | Cambio de precision (puntos) | -2,6 | -2,6 | +1,3 |
| Terminal-Bench 2.1 | Reduccion de tokens de salida por intento resuelto | 30-45 % | 30-45 % | 30-45 % |
| Terminal-Bench 2.1 | Cambio de precision (puntos) | -3,0 | -1,4 | +2,4 |

Fidelidad del build 2,5 bits frente al BF16 fusionado:

| Conjunto | Posiciones | Acuerdo top-1 | KL media (top-64) |
|---|---|---|---|
| Texto y codigo (24 ventanas) | 7.488 | 77,4 % | 0,272 |
| Respuestas de chat (12 prompts) | 451 | 83,1 % | 0,321 |

## Requisitos de hardware

- VRAM/memoria unificada: el repo ocupa 27,8 GB; se necesita memoria suficiente para los pesos mas el overhead de ejecucion. La tabla n-gram de 12,8 GB en 4 bits se puede mapear en memoria.
- Plataforma: exclusivamente Apple Silicon (formato MLX). No es ejecutable directamente en GPU NVIDIA sin reconvertir.
- GPU recomendadas: no aplica; el runtime es oMLX 0.8.5 en macOS. En Macs con menos memoria unificada, la model card indica que funcionan `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled`.
- Opciones de despliegue: oMLX 0.8.5 (Homebrew, `jundot/omlx/omlx`) o el runner offline incluido `run_qwen4.py`, con dependencias `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0` y `torchvision==0.29.2`. Existe un build GGUF separado para llama.cpp.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Este build (Qwen4 35B A3B OpenCode LayerFit MLX 2,5 bits) | 35B totales / 3B activos (no verificado) | no disponible | 2,5 bits LayerFit | Apache 2.0 | Apple Silicon (MLX) |
| netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-3bit | 35B totales / 3B activos | no disponible | 3 bits LayerFit | Apache 2.0 | Apple Silicon (MLX) |
| netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-4bit | 35B totales / 3B activos | no disponible | 4 bits LayerFit | Apache 2.0 | Apple Silicon (MLX) |
| netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF | 35B totales / 3B activos | no disponible | GGUF (nivel no indicado) | Apache 2.0 | llama.cpp |
| harness-hub/Qwen4-35B-A3B-opencode-adapted | 35B totales / 3B activos | no disponible | BF16 (sin cuantizar) | Apache 2.0 | Generico |

No se dispone de datos comparativos de rendimiento entre estos builds en la informacion proporcionada.

## Limitaciones y advertencias

- El build cuantizado no ha sido evaluado en benchmarks por NetProjects; las cifras de SWE-bench Pro y Terminal-Bench 2.1 corresponden al modelo sin cuantizar.
- La fidelidad frente al BF16 es parcial: 77,4 % de acuerdo top-1 en texto y codigo y 83,1 % en chat, con KL media de 0,272 y 0,321 respectivamente; puede haber degradacion en tareas sensibles a precision.
- Exclusivo para Apple Silicon: requiere MLX y oMLX 0.8.5; no funciona en CUDA sin conversion.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingue.
- Longitud de contexto no disponible; no se puede planificar el uso en conversaciones o repositorios largos sin verificarla.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; aplican los riesgos habituales de un modelo de codigo cuantizado a baja precision.
- El adaptador esta orientado a OpenCode; fuera de ese flujo de agente el beneficio del ajuste puede no materializarse.
- Licencia Apache 2.0 permite uso comercial, pero el proyecto no esta afiliado a Alibaba, al equipo Qwen, a Harness Hub ni a OpenCode.
- El recuento de parametros (35B totales, 3B activos) procede del identificador y no esta verificado; no se debe inferir VRAM a partir de el.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-2.5bit
- Modelo base (adaptador OpenCode): https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted
- Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- OpenCode: https://opencode.ai
- Repositorio LayerFit: https://github.com/internet-projects/layerfit
- Guia de ejecucion de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Build LayerFit MLX 2,5 bits sin adaptador: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-2.5bit
- Build OpenCode LayerFit MLX 3 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-3bit
- Build OpenCode LayerFit MLX 4 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-4bit
- Build OpenCode GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF
- Build Hermes adaptado: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit
- Build pi adaptado: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit
- NetProjects: https://netprojects.com
