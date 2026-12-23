# netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-6bit

## Resumen

`netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-6bit` es una cuantizacion de 6 bits en formato MLX del modelo Qwen4 35B A3B (arquitectura MoE) con el adaptador Hermes de Harness Hub ya fusionado en los pesos. Lo publica NetProjects el 22 de diciembre de 2026 y esta pensado para ejecutarse en Apple Silicon mediante el runtime de Qwen4 incluido en oMLX 0.8.5. El repositorio ocupa 48,7 GB y no requiere cargar un adaptador por separado.

El adaptador Hermes ajusta Qwen4 para operar como modelo base del agente Hermes Agent en todos los niveles de esfuerzo de razonamiento (`low`, `high`, `xhigh`). Segun los datos de Harness Hub sobre el modelo sin cuantizar, reduce entre un 24 y un 29 % los tokens de salida por intento resuelto en SWE-bench Pro manteniendo la precision a menos de 3 puntos del modelo base, y entre un 12 y un 38 % en Terminal-Bench 2.1. La cuantizacion LayerFit mantiene las rutas siempre activas (atencion, atencion lineal, expertos compartidos, hiperconexiones) en 8 bits y los expertos enrutados en 6 bits, con una tabla n-gram de 12,8 GB en 4 bits mapeable en memoria.

Su relevancia practica es que permite ejecutar un modelo MoE de 35B parametros totales con soporte de texto, imagen, tool calling y cabeza MTP en equipos Mac con memoria unificada, con una fidelidad medida frente al BF16 fusionado del 92,5 % de coincidencia top-1 en texto y codigo y del 94,5 % en respuestas de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (`qwen4_moe`) con atencion lineal, hiperconexiones y cabeza MTP |
| Parametros totales | 35B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | A3B, aproximadamente 3B activos (segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (LayerFit: rutas siempre activas en 8 bits, expertos enrutados en 6 bits, tabla n-gram en 4 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria `mlx` |
| Tamano del repositorio | 48,7 GB |
| Modelo base | `harness-hub/Qwen4-35B-A3B-hermes-adapted` (revision `0f0d0679`), sobre `Qwen/Qwen4-35B-A3B` (revision `e45bb952`) |
| Pipeline | `image-text-to-text` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4 35B A3B, un transformer de mezcla de expertos con atencion lineal, expertos compartidos e hiperconexiones, mas una cabeza de prediccion multi-token (MTP). El adaptador Hermes de Harness Hub se fusiono en los pesos BF16 de Qwen4 mediante la formula `W + (alpha/r)·B·A` en float32 sobre las 40 proyecciones de atencion que entrena. El resultado se cuantizo con la receta LayerFit de NetProjects, que asigna mas bits a las capas de mayor sensibilidad medida y menos a las de menor impacto.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base ni en el adaptador. La innovacion tecnica destacable de esta build es la cuantizacion selectiva por sensibilidad (LayerFit) combinada con el mapeo en memoria de la tabla n-gram de 12,8 GB, que permite reducir el uso de memoria en Macs de menor capacidad.

## Capacidades

- Generacion de texto y codigo con soporte de razonamiento en tres niveles de esfuerzo (`low`, `high`, `xhigh`).
- Entrada de imagen (pipeline `image-text-to-text`), con pregunta sobre imagen verificada por el autor.
- Tool calling y function calling estructurado (llamada estructurada verificada con `xgrammar`).
- Uso del resultado de herramientas en flujos de agente (integracion con Hermes Agent).
- Cabeza MTP incluida para decodificacion especulativa.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de pensamiento: la model card no menciona etiquetas think de forma explicita; los niveles de esfuerzo de razonamiento se gestionan a traves del adaptador Hermes.

## Casos de uso

- Agente de programacion autonomo: el adaptador Hermes reduce el numero de tokens de salida por intento resuelto en SWE-bench Pro y Terminal-Bench 2.1, lo que abarata y acelera bucles de agente multi-paso sobre repositorios y terminal.
- Asistente de desarrollo en local en Apple Silicon: al estar en formato MLX y sin adaptador separado, se puede servir con oMLX en un Mac con memoria unificada suficiente, sin depender de la nube.
- Automatizacion con tool calling: la llamada estructurada verificada permite integrar el modelo en pipelines que invocan APIs o funciones con esquemas JSON validados mediante `xgrammar`.
- Analisis de imagenes con texto: el pipeline `image-text-to-text` permite tareas de pregunta-respuesta sobre imagenes combinadas con generacion de texto y codigo.
- Ejecucion en equipos con memoria limitada: las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX permiten descargar a SSD partes del modelo y de los expertos en Macs mas pequenos.
- Despliegue offline reproducible: el runner `run_qwen4.py` incluido permite ejecuciones sin conexion (`HF_HUB_OFFLINE=1`) con dependencias fijadas (`transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0`, `torchvision==0.29.2`).
- Evaluacion comparativa de cuantizaciones: al existir builds de 2.5, 3, 4, 5, 6 y 8 bits del mismo modelo, sirve para medir el compromiso entre memoria y fidelidad.

## Benchmarks y rendimiento

Fidelidad de la cuantizacion frente al modelo BF16 fusionado con el adaptador Hermes (mismos token ids en ambos lados):

| Conjunto de prueba | Posiciones | Coincidencia top-1 | KL media (top-64) |
|---|---|---|---|
| Texto y codigo plano (24 ventanas) | 7.488 | 92,5 % | 0,021 |
| Respuestas de chat (12 prompts) | 451 | 94,5 % | 0,040 |

Rendimiento del adaptador Hermes medido por Harness Hub sobre el modelo sin cuantizar (no medido por NetProjects sobre esta build cuantizada):

| Benchmark | Nivel de esfuerzo | Cambio en tokens de salida | Cambio en precision |
|---|---|---|---|
| SWE-bench Pro | low | −24 a −29 % | +2,6 puntos |
| SWE-bench Pro | high | −24 a −29 % | +2,6 puntos |
| SWE-bench Pro | xhigh | −24 a −29 % | −0,7 puntos |
| Terminal-Bench 2.1 | low | −12 a −38 % | −1,0 puntos |
| Terminal-Bench 2.1 | high | −12 a −38 % | −5,0 puntos |
| Terminal-Bench 2.1 | xhigh | −12 a −38 % | −1,5 puntos |

No se han publicado resultados de benchmarks del modelo base Qwen4 35B A3B (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 48,7 GB en disco; la memoria necesaria en inferencia sera del orden de esa cifra mas el overhead de contexto y KV cache, aunque no se proporciona una cifra exacta.
- GPU recomendadas: Apple Silicon exclusivamente, dado que el formato es MLX. No se especifican modelos concretos de chip (M1/M2/M3/M4 ni configuraciones de memoria).
- Cabe en GPU consumer: si, en equipos Apple Silicon con memoria unificada suficiente; no aplica a GPUs NVIDIA o AMD en este formato (existe una build GGUF para llama.cpp enlazada por el autor).
- Opciones de despliegue: oMLX 0.8.5 (instalacion Homebrew `jundot/omlx/omlx`) o el runner offline `run_qwen4.py`. Para llama.cpp existe la build GGUF del mismo modelo.
- Ajustes de memoria: `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` permiten descargar a SSD en Macs mas pequenos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen4 35B A3B Hermes LayerFit MLX 6-bit) | 35B totales / ~3B activos | no disponible | MLX safetensors, 6 bits | Apache 2.0 | Adaptador Hermes fusionado, 48,7 GB |
| Qwen4 35B A3B Hermes LayerFit MLX 4-bit | 35B / ~3B activos | no disponible | MLX, 4 bits | Apache 2.0 | Menor memoria, mayor perdida de fidelidad que 6 bits (no cuantificada en la informacion) |
| Qwen4 35B A3B Hermes LayerFit MLX 8-bit | 35B / ~3B activos | no disponible | MLX, 8 bits | Apache 2.0 | Mayor fidelidad, mayor consumo de memoria |
| Qwen4 35B A3B Hermes GGUF | 35B / ~3B activos | no disponible | GGUF | Apache 2.0 | Para llama.cpp, incluye archivo de imagen |
| Qwen4 35B A3B sin adaptador (base) | 35B / ~3B activos | no disponible | BF16 | Apache 2.0 | Sin el ajuste Hermes para el agente |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, salvo los cambios relativos del adaptador Hermes frente al modelo base.

## Limitaciones y advertencias

- Los numeros de mejora del adaptador Hermes (SWE-bench Pro y Terminal-Bench 2.1) fueron medidos por Harness Hub sobre el modelo sin cuantizar; NetProjects no ha evaluado esta build cuantizada en esos benchmarks.
- La cuantizacion introduce perdida de fidelidad: 92,5 % de coincidencia top-1 en texto y codigo y 94,5 % en chat frente al BF16 fusionado, con KL media de 0,021 y 0,040 respectivamente.
- El recuento de parametros del nombre (35B A3B) no esta verificado; no se debe inferir el tamano de pesos ni la VRAM a partir de el.
- El modelo esta limitado al ecosistema Apple Silicon (MLX); para otros entornos hay que usar la build GGUF o el modelo base.
- No se especifican idiomas soportados ni sesgos conocidos en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor declara no estar afiliado a Alibaba Group, al equipo Qwen, a Harness Hub ni a Nous Research.
- Riesgo de alucinacion: no documentado en la informacion disponible; aplican las precauciones habituales de un modelo de lenguaje en produccion.
- Los niveles `high` y `xhigh` de esfuerzo muestran degradacion de precision en Terminal-Bench 2.1 (−5,0 y −1,5 puntos), por lo que conviene validar el nivel de esfuerzo elegido en cada tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-6bit
- Modelo base con adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-hermes-adapted
- Qwen4 35B A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hermes Agent (Nous Research): https://github.com/NousResearch/hermes-agent
- Repositorio LayerFit: https://github.com/internet-projects/layerfit
- Guia de ejecucion de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Build 2.5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-2.5bit
- Build 3-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-3bit
- Build 4-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit
- Build 5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-5bit
- Build 8-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-8bit
- Build GGUF (llama.cpp): https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF
- Otras builds con adaptadores: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit , https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-GGUF , https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF
- Web de NetProjects: https://netprojects.com
