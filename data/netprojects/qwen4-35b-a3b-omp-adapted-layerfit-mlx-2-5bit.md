# netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-2.5bit

## Resumen
Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-2.5bit es una cuantizacion de 2,5 bits en formato MLX del modelo Qwen4-35B-A3B de Qwen, con el adaptador `omp` de Harness Hub ya fusionado en los pesos base. Lo publica NetProjects (netprojects) el 25 de diciembre de 2026 y esta orientado a Apple Silicon. Su proposito es servir como modelo de codigo y agente local para `oh-my-pi` (`omp`), un agente de programacion en linea de comandos, sin necesidad de cargar un adaptador aparte.

El modelo base es un Mixture-of-Experts de 35 mil millones de parametros totales con 3 mil millones activos por token. El adaptador ajusta el comportamiento en los tres niveles de esfuerzo de razonamiento (`low`, `high` y `xhigh`) de `omp`. El paquete incluye entrada de texto e imagen, tool calling y la cabeza MTP (multi-token prediction), y ocupa 27,8 GB en disco.

La relevancia de esta build es que reduce el peso del modelo a 2,5 bits con la receta LayerFit del propio autor, manteniendo las rutas siempre activas en 8 bits y los expertos enrutados en 2 bits, lo que permite ejecutar un MoE de 35B en Macs de memoria unificada modesta mediante el runtime Qwen4 de oMLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (transformer con atencion y linear attention, shared experts y hyper-connections); libreria `mlx` |
| Parametros totales | 35B segun el nombre del modelo (recuento sin verificar) |
| Parametros activos | 3B segun el nombre del modelo (A3B) |
| Longitud de contexto | 131.072 tokens (configuracion recomendada para omp); maxTokens 65.536 |
| Tipos de cuantizacion | LayerFit MLX 2,5 bits: rutas siempre activas a 8 bits, expertos enrutados a 2 bits (16 de 120 matrices de pesos a 3 bits), tabla n-gram de 12,8 GB a 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (27,8 GB) |

## Arquitectura y entrenamiento
Se trata de un Mixture-of-Experts de Qwen4 con 35B parametros totales y 3B activos, que combina capas de atencion con linear attention, shared experts siempre activos y hyper-connections. Incluye una cabeza MTP para decodificacion especulativa. Sobre los pesos BF16 de Qwen4 (revision `e45bb952`, con los pesos MTP actualizados) se fusiono el adaptador `omp` de Harness Hub (revision `7a7e860f`) mediante la formula W + (alpha/r)·B·A en float32 en las 40 proyecciones de atencion que entrena. El resultado se cuantizo despues con la receta LayerFit, que asigna mas bits a las capas de mayor sensibilidad medida.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. Del adaptador se sabe que fue entrenado para el agente `omp` en los niveles de esfuerzo `low`, `high` y `xhigh`, con reenvio del contenido de razonamiento entre turnos (`replayReasoningContent`). Harness Hub reporta, sobre el modelo sin cuantizar con omp 19.3.0, entre un 21 y un 42% menos de tokens de salida por intento resuelto en las 51 tareas mas dificiles de SWE-bench Pro, y una precision inferior a la base en 2 de 6 configuraciones (Terminal-Bench 2.1 en `high`, -5,7 puntos, y SWE-bench Pro en `xhigh`, -5,2 puntos), dentro de 3 puntos en las otras cuatro.

## Capacidades
- Generacion de texto y respuestas conversacionales multi-turno.
- Entrada de imagen (pipeline `image-text-to-text`): el paquete admite preguntas sobre imagenes.
- Generacion de codigo y edicion de ficheros en un entorno de agente.
- Tool calling y function calling estructurado (verificado con una llamada estructurada y uso del resultado de la herramienta).
- Razonamiento con niveles de esfuerzo configurables (`low`, `high`, `xhigh`) mediante `reasoning_effort` en el chat template.
- Reenvio del contenido de razonamiento entre turnos (`replayReasoningContent`), tal como en el entrenamiento del adaptador.
- Decodificacion especulativa mediante la cabeza MTP incluida.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso
- Agente de programacion local en macOS: ejecutar `omp` contra un servidor oMLX local con las herramientas `read`, `bash`, `edit`, `write`, `grep` y `glob`; el adaptador esta ajustado para este flujo y reduce el consumo de tokens de salida.
- Edicion de codigo asistida en un portatil Apple Silicon: con 27,8 GB de pesos y descarga de expertos a SSD (`moe_expert_offload_enabled`) y de PLE (`qwen4_ple_ssd_offload`), cabe en Macs de memoria unificada menor que la necesaria para BF16.
- Revision de capturas o diagramas: la entrada de imagen permite preguntar por errores en una captura de terminal o un diagrama de arquitectura dentro del mismo flujo de agente.
- Automatizacion de tareas de terminal: el modelo puede emitir comandos `bash` estructurados y consumir su salida, util para scripts de mantenimiento o diagnostico en maquina local.
- Evaluacion offline y reproducible: el runner `run_qwen4.py` con `HF_HUB_OFFLINE=1` permite pruebas deterministas sin red, con dependencias fijadas (`transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0`, `torchvision==0.29.2`).
- Servidor compatible con OpenAI: `omlx serve` expone `/v1` con `openai-completions`, por lo que puede conectarse a clientes que hablen esa API, con esfuerzo de razonamiento por defecto configurado en `~/.omlx/model_settings.json`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks del modelo cuantizado en la informacion disponible. Los datos del adaptador (medidos por Harness Hub sobre el modelo sin cuantizar con omp 19.3.0) son los siguientes:

| Metrica | Resultado reportado |
|---|---|
| SWE-bench Pro (51 tareas mas dificiles), tokens de salida por intento resuelto | 21 a 42% menos |
| Terminal-Bench 2.1, tokens de salida | 39% menos en `low`, 49% menos en `high`, aproximadamente igual en `xhigh` |
| Terminal-Bench 2.1, precision en `high` | -5,7 puntos (IC 95%: -11,0 a -0,2) frente a la base |
| SWE-bench Pro, precision en `xhigh` | -5,2 puntos (IC 95%: -11,1 a 0,0) frente a la base |
| Resto de configuraciones (4 de 6) | dentro de 3 puntos de la base |

Fidelidad de la cuantizacion frente al modelo BF16 fusionado (mismos token ids):

| Conjunto | Posiciones | Acuerdo top-1 | KL media (top-64) |
|---|---|---|---|
| Texto y codigo plano (24 ventanas) | 7.488 | 77,5% | 0,271 |
| Respuestas de chat (12 prompts) | 451 | 83,8% | 0,297 |

## Requisitos de hardware
- Plataforma objetivo: Apple Silicon con el runtime Qwen4 de oMLX (probado con oMLX 0.8.7, instalacion de Homebrew).
- Tamano en disco: 27,8 GB de pesos; la tabla n-gram de 12,8 GB esta a 4 bits y puede mapearse en memoria.
- VRAM/memoria unificada estimada: no disponible de forma verificada; el recuento de parametros no esta verificado y no debe inferirse de el.
- Macs pequenos: el autor indica que las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` permiten ejecutar estas builds con menos memoria descargando PLE y expertos a SSD.
- GPU NVIDIA (A100, H100, RTX 4090): esta build es MLX y no es ejecutable con esos runtimes; para llama.cpp existe la variante GGUF del mismo modelo.
- Opciones de despliegue: servidor `omlx serve` (API compatible con OpenAI) o runner offline `run_qwen4.py` con Python del entorno de oMLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (omp-adapted LayerFit MLX 2,5-bit) | MLX safetensors | 35B / 3B activos | 131.072 tokens (config omp) | Apache 2.0 | Adaptador `omp` incluido; 27,8 GB |
| netprojects/Qwen4-35B-A3B-LayerFit-MLX-2.5bit | MLX safetensors | 35B / 3B activos | no disponible | Apache 2.0 (build base del mismo autor) | Misma receta LayerFit sin adaptador `omp` |
| netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-3bit | MLX safetensors | 35B / 3B activos | no disponible | Apache 2.0 | Mas bits, mas tamano |
| netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-4bit | MLX safetensors | 35B / 3B activos | no disponible | Apache 2.0 | Mas bits, mayor fidelidad esperada |
| netprojects/Qwen4-35B-A3B-omp-adapted-GGUF | GGUF | 35B / 3B activos | no disponible | Apache 2.0 | Para llama.cpp, con fichero de imagen |

## Limitaciones y advertencias
- La cuantizacion a 2,5 bits degrada la fidelidad: el acuerdo top-1 con el BF16 fusionado es del 77,5% en texto y codigo y del 83,8% en chat; el KL medio (top-64) es de 0,271 y 0,297 respectivamente. Para tareas sensibles a formato exacto, valorar las builds de 3 y 4 bits.
- El resultado reportado por Harness Hub incluye perdida de precision en 2 de 6 configuraciones (hasta -5,7 puntos en Terminal-Bench 2.1 en `high`), y esos numeros corresponden al modelo sin cuantizar, no a esta build.
- El adaptador esta especializado en el agente `omp`; su comportamiento fuera de ese uso (o con otros conjuntos de herramientas) no esta validado.
- Requiere el runtime Qwen4 de oMLX; no funciona con llama.cpp ni vLLM en su formato actual. Para llama.cpp hay una build GGUF aparte.
- El recuento de parametros del repositorio esta sin verificar y no se ha publicado en la model card la memoria exacta necesaria; no debe deducirse el uso de VRAM a partir del nombre del modelo.
- Idiomas soportados no disponibles; sesgos conocidos no disponibles; riesgo de alucinacion no cuantificado en esta build.
- Licencia Apache 2.0: permite uso comercial, pero el modelo hereda los terminos y advertencias del modelo base Qwen4 y del adaptador de Harness Hub.
- Descargas y likes: 0 en el momento de la consulta; comunidad practicamente inexistente para esta build.
- La configuracion recomendada para `omp` usa `supportsReasoningEffort: false` y `--thinking off`, de modo que el esfuerzo lo fija el servidor; no configurar ambos a la vez produce comportamiento no documentado.

## Enlaces
- Hugging Face (este modelo): https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-2.5bit
- Modelo base adaptado (Harness Hub): https://huggingface.co/harness-hub/Qwen4-35B-A3B-omp-adapted
- Modelo base Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Resultados del adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-omp-adapted#results
- Guia de ejecucion de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Repositorio del agente oh-my-pi: https://github.com/can1357/oh-my-pi
- Runtime oMLX: https://github.com/jundot/omlx
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Sitio del autor: https://netprojects.com
- Build MLX 3-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-3bit
- Build MLX 4-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-4bit
- Build GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-GGUF
- Build sin adaptador (LayerFit MLX 2,5-bit): https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-2.5bit
