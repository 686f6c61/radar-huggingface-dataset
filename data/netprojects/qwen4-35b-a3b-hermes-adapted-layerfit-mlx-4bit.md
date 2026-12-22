# netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit

## Resumen

netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit es una cuantizacion en 4 bits con la receta LayerFit sobre el modelo Qwen4-35B-A3B de la familia Qwen, con el adaptador Hermes de Harness Hub ya fusionado en los pesos. El paquete lo publica NetProjects el 22 de diciembre de 2026 y esta pensado para ejecutarse en Apple Silicon mediante MLX y el runtime de Qwen4 de oMLX 0.8.5. El adaptador Hermes ajusta el modelo para operar como cerebro del agente Hermes Agent de Nous Research en todos los niveles de esfuerzo de razonamiento (low, high y xhigh).

El modelo base es un MoE de 35B parametros totales con 3B activos, capacidad de entrada de imagen y texto, tool calling y una cabeza MTP (multi-token prediction). El repo ocupa 35,2 GB e incluye una tabla n-gram de 12,8 GB cuantizada a 4 bits que puede mapearse en memoria. La cuantizacion LayerFit mantiene las rutas siempre activas (atencion, linear attention, expertos compartidos y hyper-connections) en 8 bits y deja los expertos enrutados en 4 bits, lo que segun el autor mejora notablemente la fidelidad frente a un 4-bit uniforme del mismo tamano.

Su relevancia practica es doble: por un lado demuestra una tecnica de cuantizacion selectiva aplicada a un MoE grande para consumo en hardware de Apple Silicon; por otro, ofrece un modelo listo para agentes de codigo y terminal con un adaptador que reduce el numero de tokens de salida sin degradar la precision de forma significativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (qwen4_moe) con atencion, linear attention, expertos compartidos y hyper-connections |
| Parametros totales | 35B (segun el nombre del modelo; el recuento no esta verificado) |
| Parametros activos | 3B (segun el nombre A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit LayerFit (rutas siempre activas en 8-bit, expertos enrutados en 4-bit, tabla n-gram en 4-bit) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts (MoE) con 35B parametros totales y 3B activos por token. La model card menciona explicitamente atencion estandar, linear attention, expertos compartidos y hyper-connections como componentes presentes en las rutas siempre activas. Incluye una cabeza MTP (multi-token prediction), lo que permite decodificacion especulativa interna. El adaptador Hermes de Harness Hub se entrena sobre las 40 proyecciones de atencion del modelo y se fusiona en BF16 como W + (alpha/r)·B·A en float32 antes de cuantizar.

La cuantizacion LayerFit es una receta propia de NetProjects para MLX que asigna mas bits a las capas o componentes con mayor sensibilidad medida y menos a los que la toleran. En este build las rutas siempre activas quedan en 8-bit y los expertos enrutados en 4-bit. Segun las mediciones del autor frente al BF16 fusionado, LayerFit alcanza un 89,8% de acuerdo top-1 y un KL medio de 0,046 en texto y codigo, frente al 74,6% y 0,375 de un 4-bit uniforme del mismo tamano; en respuestas de chat, 92,0% de acuerdo top-1 y KL 0,080 frente a 87,8% y 0,187. La tabla n-gram de 12,8 GB incluida en el repo esta cuantizada a 4 bits y puede mapearse en memoria.

El adaptador Hermes, segun cifras reportadas por Harness Hub sobre el modelo sin cuantizar, reduce entre un 24% y un 29% los tokens de salida por intento resuelto en SWE-bench Pro con una precision dentro de 3 puntos del base (+2,6 / +2,6 / −0,7 en low / high / xhigh), y entre un 12% y un 38% en Terminal-Bench 2.1 con cambios de precision de −1,0 / −5,0 / −1,5 puntos. El autor indica que no ha evaluado el build cuantizado con esos benchmarks.

## Capacidades

- Generacion de texto y razonamiento en varios niveles de esfuerzo (low, high, xhigh).
- Entrada de imagen y texto (pipeline image-text-to-text), con capacidad de responder preguntas sobre imagenes.
- Tool calling y function calling estructurado; la model card confirma que el paquete paso una llamada estructurada a herramienta y el uso del resultado.
- Operacion como agente multi-paso, disenado especificamente como backend de Hermes Agent.
- Cabeza MTP para decodificacion especulativa.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Thinking mode: no disponible en la informacion proporcionada.

## Casos de uso

- Agente de codigo autonomo en Mac: el modelo actua como cerebro de Hermes Agent ejecutando tareas de edicion y parcheo de repositorios, aprovechando el adaptador que reduce tokens de salida por intento resuelto en SWE-bench Pro.
- Automatizacion de terminal y operaciones: con soporte de tool calling y el ajuste de Hermes para Terminal-Bench 2.1, puede encadenar comandos, interpretar resultados y corregir errores en tareas de shell.
- Asistente de escritorio con vision: al aceptar imagen y texto, sirve para responder preguntas sobre capturas de pantalla, diagramas o documentos escaneados en local sin salida a la nube.
- Desarrollo asistido en Apple Silicon: integrado via oMLX 0.8.5 o el runner `run_qwen4.py`, permite generar codigo y completar tareas en un Mac sin GPU dedicada, con offload de expertos y de la tabla PLE a SSD en equipos con menos memoria.
- Prototipado de agentes en investigacion: el paquete ya fusiona el adaptador, de modo que un investigador puede evaluar el efecto del adaptador Hermes sin gestionar dos artefactos ni fusionar pesos manualmente.
- Inferencia offline en entornos aislados: el runner incluido funciona con `HF_HUB_OFFLINE=1`, lo que encaja en entornos sin acceso a red o con requisitos de privacidad.
- Evaluacion de tecnicas de cuantizacion: las metricas de acuerdo top-1 y KL frente a BF16 lo convierten en una referencia practica para comparar recetas de cuantizacion selectiva en MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del build cuantizado en la informacion disponible. El autor reporta cifras del adaptador Hermes medidas sobre el modelo sin cuantizar, no sobre este paquete:

| Benchmark | Nivel de esfuerzo | Cambio de precision vs. base | Reduccion de tokens de salida |
|---|---|---|---|
| SWE-bench Pro | low | +2,6 puntos | 24-29% |
| SWE-bench Pro | high | +2,6 puntos | 24-29% |
| SWE-bench Pro | xhigh | −0,7 puntos | 24-29% |
| Terminal-Bench 2.1 | low | −1,0 puntos | 12-38% |
| Terminal-Bench 2.1 | high | −5,0 puntos | 12-38% |
| Terminal-Bench 2.1 | xhigh | −1,5 puntos | 12-38% |

Fidelidad de la cuantizacion frente al BF16 fusionado (medida por el autor):

| Conjunto | Posiciones | LayerFit top-1 | LayerFit KL | 4-bit uniforme top-1 | 4-bit uniforme KL |
|---|---|---|---|---|---|
| Texto y codigo (24 ventanas) | 7.488 | 89,8% | 0,046 | 74,6% | 0,375 |
| Respuestas de chat (12 prompts) | 451 | 92,0% | 0,080 | 87,8% | 0,187 |

## Requisitos de hardware

- El repo ocupa 35,2 GB, de los cuales 12,8 GB corresponden a la tabla n-gram cuantizada a 4 bits y mapeable en memoria; el resto son los pesos del modelo en 4-bit LayerFit.
- Disenado para Apple Silicon con MLX; requiere el runtime de Qwen4 incluido en oMLX 0.8.5 (instalacion via Homebrew).
- En Macs con menos memoria unificada, la model card indica que funcionan los ajustes `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX, que descargan la tabla PLE y expertos MoE a SSD.
- VRAM o memoria unificada exacta recomendada: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible; el paquete no esta pensado para CUDA, sino para Apple Silicon. Existe una build GGUF separada para llama.cpp.
- Opciones de despliegue: oMLX 0.8.5 (servidor), runner offline `run_qwen4.py` incluido en el repo, y la build GGUF para llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit | 35B totales / 3B activos | no disponible | 4-bit LayerFit MLX | Apache 2.0 | Apple Silicon (MLX) |
| netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-3bit | 35B totales / 3B activos | no disponible | 3-bit LayerFit MLX | Apache 2.0 | Apple Silicon (MLX) |
| netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF | 35B totales / 3B activos | no disponible | GGUF (nivel no indicado) | Apache 2.0 | llama.cpp |
| netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit | 35B totales / 3B activos | no disponible | 4-bit LayerFit MLX | Apache 2.0 | Apple Silicon (MLX) |
| harness-hub/Qwen4-35B-A3B-hermes-adapted | 35B totales / 3B activos | no disponible | BF16 sin cuantizar | Apache 2.0 | Multiplataforma |

Las diferencias entre las builds de NetProjects son la precision de cuantizacion y el formato de ejecucion; la build GGUF esta orientada a llama.cpp y las MLX a Apple Silicon. La build BF16 del adaptador sirve como referencia de fidelidad. No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El autor no ha evaluado el build cuantizado con los benchmarks del adaptador; las cifras de SWE-bench Pro y Terminal-Bench 2.1 corresponden al modelo sin cuantizar.
- La cuantizacion introduce perdida de fidelidad: un 89,8% de acuerdo top-1 en texto y codigo implica que aproximadamente una de cada diez predicciones difiere del BF16, con un KL medio de 0,046.
- La reduccion de tokens de salida del adaptador Hermes viene acompanada de caidas de precision de hasta 5 puntos en Terminal-Bench 2.1 en nivel high; conviene validar en la tarea concreta antes de produccion.
- El paquete esta atado al runtime de Qwen4 de oMLX 0.8.5 y a versiones concretas de transformers (5.25.1), xgrammar (0.2.9), torch (2.15.0) y torchvision (0.29.2); otras versiones pueden no funcionar.
- No hay informacion sobre sesgos, idiomas soportados ni longitud de contexto en la model card.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero NetProjects no esta afiliado a Alibaba Group, al equipo Qwen, a Harness Hub ni a Nous Research; LayerFit es marca registrada de NetProjects.
- El recuento de parametros del repo no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Repo en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit
- Modelo base con adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-hermes-adapted
- Modelo Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hermes Agent: https://github.com/NousResearch/hermes-agent
- LayerFit: https://github.com/internet-projects/layerfit
- Build LayerFit MLX 4-bit sin adaptador: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Build LayerFit MLX 3-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-3bit
- Build GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF
- Guia de ejecucion de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- NetProjects: https://netprojects.com
