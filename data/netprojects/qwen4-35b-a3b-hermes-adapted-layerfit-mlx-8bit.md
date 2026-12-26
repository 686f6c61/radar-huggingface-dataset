# netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-8bit

## Resumen

Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-8bit es una compilacion cuantizada en 8 bits y formato MLX de Qwen4 35B A3B, un modelo de mezcla de expertos (MoE) de la familia Qwen, con el adaptador Hermes de Harness Hub ya fusionado en los pesos. Lo publica NetProjects el 22 de diciembre de 2026 y esta pensado para ejecutarse en Apple Silicon mediante el runtime de Qwen4 incluido en oMLX 0.8.5. El adaptador Hermes ajusta el modelo base para actuar como cerebro del agente Hermes de Nous Research en todos los niveles de esfuerzo de razonamiento (`low`, `high` y `xhigh`).

La relevancia de esta build radica en que elimina la necesidad de cargar un adaptador separado, incorpora entrada de imagen, tool calling y la cabeza MTP, y aplica la receta LayerFit de NetProjects: 8 bits en las rutas siempre activas (atencion, atencion lineal, expertos compartidos y hyper-connections) y en los expertos enrutados, y 4 bits en una tabla de n-gramas de 12,8 GB que puede mapearse en memoria. El repositorio ocupa 62,1 GB y la model card declara 62,0 GB de pesos.

Segun Harness Hub, el modelo sin cuantizar reduce entre un 24 y un 29 % los tokens de salida por intento resuelto en SWE-bench Pro con una precision dentro de 3 puntos del base, y entre un 12 y un 38 % en Terminal-Bench 2.1; NetProjects no ha medido esos benchmarks sobre la build cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con atencion y atencion lineal, expertos compartidos, hyper-connections y cabeza MTP |
| Parametros totales | 35B (segun el identificador del modelo) |
| Parametros activos | 3B (segun el identificador del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LayerFit 8-bit (rutas siempre activas y expertos enrutados a 8 bits); tabla de n-gramas de 12,8 GB a 4 bits, mapeable en memoria |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx`, 8-bit) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos con atencion estandar y atencion lineal, expertos compartidos y hyper-connections, al que se anade una cabeza MTP (multi-token prediction). Sobre los pesos BF16 de Qwen4 (revision `e45bb952`, con los pesos MTP actualizados) se fusiono el adaptador de Harness Hub (revision `0f0d0679`) mediante la formula W + (alpha/r)·B·A en float32 en las 40 proyecciones de atencion que entrena. El adaptador fue entrenado para el agente Hermes de Nous Research en tres niveles de esfuerzo de razonamiento.

La cuantizacion LayerFit de NetProjects asigna mas bits donde la sensibilidad medida lo justifica y menos donde no. Las rutas siempre activas y los expertos enrutados se mantienen a 8 bits; la tabla de n-gramas de 12,8 GB se reduce a 4 bits y admite memory mapping. Frente al modelo BF16 fusionado, NetProjects reporta una concordancia top-1 del 92,8 % (KL medio top-64 de 0,019) en 24 ventanas de texto y codigo con 7.488 posiciones, y del 93,3 % (KL medio 0,038) en 12 prompts de chat con 451 posiciones. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y respuestas conversacionales multi-turno.
- Razonamiento en tres niveles de esfuerzo (`low`, `high`, `xhigh`) gracias al adaptador Hermes.
- Entrada de imagen (pipeline `image-text-to-text`); NetProjects confirma que la build pasa una pregunta sobre imagen.
- Tool calling y function calling estructurado, con uso del resultado de la herramienta; validado con `xgrammar` en el entorno de ejecucion.
- Comportamiento de agente para Hermes Agent y tareas de varios pasos.
- Generacion de codigo y resolucion de problemas de ingenieria (SWE-bench Pro, Terminal-Bench 2.1 en las mediciones del adaptador).
- Cabeza MTP incluida para decodificacion especulativa.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agente de programacion autonomo: el adaptador Hermes reduce entre un 24 y un 29 % los tokens de salida por intento resuelto en SWE-bench Pro, lo que abarata y acelera ciclos de correccion de codigo en pipelines de CI/CD.
- Automatizacion de terminal y DevOps: en Terminal-Bench 2.1 el adaptador reduce un 12 a un 38 % los tokens de salida, adecuado para agentes que ejecutan comandos y leen su salida en entornos controlados.
- Asistente de escritorio en Mac con Apple Silicon: al ser una build MLX 8-bit integra, se sirve con oMLX 0.8.5 y usa `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` para equipos con menos memoria.
- Analisis de imagenes con texto: el pipeline `image-text-to-text` permite preguntas sobre capturas, diagramas o documentos escaneados combinadas con razonamiento y tool calling.
- Agente con herramientas externas: el soporte validado de tool calling estructurado permite conectar el modelo a APIs, bases de datos o buscadores dentro de un bucle de agente.
- Generacion de codigo asistida en local: la concordancia top-1 del 92,8 % con el BF16 en texto y codigo indica que la cuantizacion apenas degrada la distribucion de salida en esas tareas.
- Prototipado de agentes Hermes: al llevar el adaptador fusionado, se puede evaluar el comportamiento del agente sin gestionar un adaptador aparte.

## Benchmarks y rendimiento

NetProjects no ha publicado resultados de benchmarks sobre esta build cuantizada. Los unicos datos disponibles son los de Harness Hub sobre el modelo sin cuantizar con el adaptador Hermes:

| Benchmark | Nivel | Cambio de precision frente al base | Reduccion de tokens de salida |
|---|---|---|---|
| SWE-bench Pro | low | +2,6 puntos | 24-29 % |
| SWE-bench Pro | high | +2,6 puntos | 24-29 % |
| SWE-bench Pro | xhigh | -0,7 puntos | 24-29 % |
| Terminal-Bench 2.1 | low | -1,0 puntos | 12-38 % |
| Terminal-Bench 2.1 | high | -5,0 puntos | 12-38 % |
| Terminal-Bench 2.1 | xhigh | -1,5 puntos | 12-38 % |

Fidelidad de la cuantizacion frente al BF16 fusionado:

| Conjunto de prueba | Posiciones | Concordancia top-1 | KL medio (top-64) |
|---|---|---|---|
| Texto y codigo (24 ventanas) | 7.488 | 92,8 % | 0,019 |
| Respuestas de chat (12 prompts) | 451 | 93,3 % | 0,038 |

## Requisitos de hardware

- Memoria: los pesos ocupan 62,0 GB; el repositorio completo, 62,1 GB. No se indica un requisito minimo de memoria unificada, pero el modelo esta disenado para Apple Silicon y las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` permiten descargar a SSD y a memoria del sistema parte de la tabla de n-gramas y de los expertos en Macs mas pequenas.
- GPU: exclusivamente Apple Silicon mediante MLX; no se mencionan GPU NVIDIA (A100, H100, RTX 4090) para esta build. Para otras plataformas existe una build GGUF del mismo modelo.
- Despliegue: runtime de Qwen4 incluido en oMLX 0.8.5 (Homebrew, `jundot/omlx/omlx`) o el runner offline `run_qwen4.py` incluido en el repositorio. Requiere `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0` y `torchvision==0.29.2`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-8bit (este) | 35B totales / 3B activos | no disponible | 92,8 % top-1 frente al BF16 en texto y codigo | Apache 2.0 | Hugging Face, requiere MLX |
| Qwen4-35B-A3B (base) | 35B / 3B | no disponible | linea base del adaptador | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-hermes-adapted (BF16) | 35B / 3B | no disponible | referencia de la cuantizacion | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit | 35B / 3B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-hermes-adapted-GGUF | 35B / 3B | no disponible | no disponible | Apache 2.0 | Hugging Face, lleva archivo de imagen |

Otras builds del mismo modelo con adaptadores distintos (OpenCode y pi) existen en MLX 4-bit y GGUF. No se dispone de datos para comparar con modelos de otras familias.

## Limitaciones y advertencias

- Los resultados de SWE-bench Pro y Terminal-Bench 2.1 son de Harness Hub sobre el modelo sin cuantizar; NetProjects no ha medido la build cuantizada y no se garantiza que el rendimiento se traslade intacto.
- La fidelidad de la cuantizacion es del 92,8 % en texto y codigo y del 93,3 % en chat: aproximadamente un 7 % de posiciones top-1 difieren del BF16, lo que puede acumularse en generaciones largas o tareas sensibles.
- En Terminal-Bench 2.1 el nivel `high` pierde 5,0 puntos de precision, la mayor degradacion reportada del adaptador.
- La cuantizacion puede aumentar la probabilidad de errores facticos o alucinaciones frente al modelo BF16, aunque no se aportan mediciones especificas.
- Sin datos de idiomas: no se puede confirmar el soporte multilingue por debajo del comportamiento del modelo base.
- Sin datos de longitud de contexto: no se debe planificar un caso de uso que dependa de ventanas largas sin verificarlo en el modelo base.
- La build depende del runtime de Qwen4 de oMLX 0.8.5 y de versiones fijas de `transformers`, `xgrammar` y `torch`; no es portable a vLLM, llama.cpp ni TGI. Para llama.cpp existe una build GGUF aparte.
- Requiere memoria unificada muy alta (62 GB de pesos) en Apple Silicon; en equipos menores el rendimiento caera al descargar a SSD o a memoria del sistema.
- Licencia Apache 2.0 permite uso comercial, pero el autor declara no estar afiliado a Alibaba Group, al equipo Qwen, a Harness Hub ni a Nous Research; los nombres Qwen y LayerFit son marcas de sus respectivos titulares.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-8bit
- Modelo base con adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-hermes-adapted
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hermes Agent (Nous Research): https://github.com/NousResearch/hermes-agent
- LayerFit: https://github.com/internet-projects/layerfit
- Guia de ejecucion de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Build LayerFit MLX 8-bit sin adaptador: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-8bit
- Builds del mismo adaptador en otros bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-2.5bit, https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-3bit, https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit, https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-5bit, https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-6bit
- Build GGUF del mismo adaptador: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF
- Builds con adaptadores OpenCode y pi: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-4bit, https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF, https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit, https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-GGUF
- NetProjects: https://netprojects.com
