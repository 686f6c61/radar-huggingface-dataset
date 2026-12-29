# netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-2.5bit

## Resumen

Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-2.5bit es una cuantizacion de 2,5 bits en formato MLX del modelo Qwen4-35B-A3B de la familia Qwen, con el adaptador OpenCode de Harness Hub ya fusionado en los pesos. Lo produce NetProjects (23 de diciembre de 2026) para Apple Silicon, mediante su receta de cuantizacion LayerFit, que asigna mas bits a las capas mas sensibles y menos a las demas. No requiere adaptador externo y ocupa 27,8 GB en el repositorio.

El adaptador OpenCode entrena al modelo para funcionar como motor del agente de programacion OpenCode en tres niveles de esfuerzo de razonamiento (`low`, `high` y `xhigh`). Segun Harness Hub, sobre el modelo sin cuantizar reduce un 24-34 % los tokens de salida por intento resuelto en SWE-bench Pro y un 30-45 % en Terminal-Bench 2.1, con variaciones de precision de entre -3,0 y +2,4 puntos. La cuantizacion mantiene un 77,4 % de acuerdo top-1 en texto y codigo y un 83,1 % en respuestas de chat respecto al modelo BF16 fusionado.

Este build es relevante porque permite ejecutar un modelo MoE de 35B parametros totales y 3B activos en Macs con memoria unificada, incluyendo entrada de imagen, tool calling y la cabeza MTP, sin necesidad de GPU dedicada ni de adaptadores separados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con atencion estandar y atencion lineal, expertos compartidos y hyper-connections |
| Parametros totales | 35B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2,5 bits LayerFit MLX (rutas siempre activas a 8 bits, expertos enrutados a 2 bits con 16 de 120 matrices a 3 bits, tabla n-gram de 12,8 GB a 4 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (27,8 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parametros totales y 3B activos, que combina atencion estandar con atencion lineal, expertos compartidos y hyper-connections. Incluye una cabeza MTP (multi-token prediction) que se conserva en este build. Sobre ese base, Harness Hub entreno un adaptador LoRA para el agente OpenCode en los 40 proyectores de atencion, con tres niveles de esfuerzo de razonamiento. NetProjects fusiono el adaptador en los pesos BF16 como W + (alpha/r)·B·A en float32 y despues aplico LayerFit.

LayerFit es una receta de cuantizacion MLX que asigna bits segun la sensibilidad medida de cada capa: las rutas siempre activas (atencion, atencion lineal, expertos compartidos y hyper-connections) se mantienen a 8 bits; los expertos enrutados bajan a 2 bits, salvo 16 de sus 120 matrices que quedan a 3 bits; y la tabla n-gram de 12,8 GB se cuantiza a 4 bits y puede mapearse en memoria. No se detallan los datos de entrenamiento del modelo base (tokens, composicion, RLHF/DPO) ni los del adaptador.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Entrada de imagen (pipeline image-text-to-text).
- Tool calling y function calling estructurado (el build paso una prueba de llamada estructurada y uso del resultado).
- Uso como agente de programacion mediante el adaptador OpenCode, con niveles de esfuerzo `low`, `high` y `xhigh`.
- Prediccion multi-token mediante la cabeza MTP incluida.
- Razonamiento y codigo (el adaptador esta entrenado especificamente para tareas de SWE-bench Pro y Terminal-Bench 2.1).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de programacion en local: usar el modelo como motor de OpenCode en un Mac para tareas de edicion y resolucion de issues. El adaptador reduce el numero de tokens de salida por intento resuelto, lo que abarata y acelera cada intento.
- Automatizacion de tareas de terminal: el adaptador esta entrenado contra Terminal-Bench 2.1, por lo que encaja en flujos donde el modelo ejecuta comandos y corrige errores iterativamente.
- Asistencia de codigo con imagenes: al aceptar entrada de imagen, puede interpretar capturas de pantalla de errores, diagramas o interfaces junto a texto.
- Pipelines de tool calling estructurado: el build paso una prueba de llamada estructurada, por lo que es apto para integrar funciones locales (lectura de ficheros, consultas a APIs) con salida validada.
- Prototipado en Apple Silicon sin GPU: con 27,8 GB de pesos y mapeo en memoria de la tabla n-gram, permite probar un MoE de 35B en Macs con memoria unificada amplia, activando offload de PLE a SSD y de expertos MoE en equipos mas pequenos.
- Evaluacion comparativa de cuantizacion: el acuerdo top-1 del 77,4 % en texto y codigo y del 83,1 % en chat frente al BF16 proporciona una referencia para medir la perdida de calidad antes de adoptar el build en produccion.

## Benchmarks y rendimiento

Resultados del adaptador OpenCode medidos por Harness Hub sobre el modelo sin cuantizar bajo OpenCode (no medidos sobre este build cuantizado):

| Benchmark | Esfuerzo | Cambio en tokens de salida por intento resuelto | Cambio de precision (puntos) |
|---|---|---|---|
| SWE-bench Pro | low | -24 a -34 % | -2,6 |
| SWE-bench Pro | high | -24 a -34 % | -2,6 |
| SWE-bench Pro | xhigh | -24 a -34 % | +1,3 |
| Terminal-Bench 2.1 | low | -30 a -45 % | -3,0 |
| Terminal-Bench 2.1 | high | -30 a -45 % | -1,4 |
| Terminal-Bench 2.1 | xhigh | -30 a -45 % | +2,4 |

Fidelidad de la cuantizacion frente al modelo BF16 fusionado, con los mismos token ids:

| Conjunto de prueba | Posiciones | Acuerdo top-1 | KL media (top-64) |
|---|---|---|---|
| Texto y codigo plano (24 ventanas) | 7.488 | 77,4 % | 0,272 |
| Respuestas de chat (12 prompts) | 451 | 83,1 % | 0,321 |

No se publican resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Memoria: los pesos ocupan 27,8 GB; la tabla n-gram de 12,8 GB es de 4 bits y puede mapearse en memoria, lo que reduce la presion sobre la RAM unificada.
- Plataforma: exclusivamente Apple Silicon (formato MLX).
- Macs pequenos: el build admite las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX para descargar a SSD la PLE y los expertos MoE.
- Runtime: runtime Qwen4 de la instalacion Homebrew de oMLX 0.8.5, o el runner offline incluido `run_qwen4.py`.
- Dependencias probadas: transformers 5.25.1, xgrammar 0.2.9, torch 2.15.0 y torchvision 0.29.2.
- Latencia y throughput: no disponibles. No se indica tampoco el minimo de memoria unificada requerido, solo que este build paso generacion de texto, una pregunta sobre imagen, una llamada a herramienta estructurada y uso del resultado.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Plataforma |
|---|---|---|---|---|---|
| netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-2.5bit (este) | 35B totales, 3B activos | 2,5 bits MLX (27,8 GB) | no disponible | Apache 2.0 | Apple Silicon |
| netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-3bit | 35B totales, 3B activos | 3 bits MLX | no disponible | Apache 2.0 | Apple Silicon |
| netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-4bit | 35B totales, 3B activos | 4 bits MLX | no disponible | Apache 2.0 | Apple Silicon |
| netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF | 35B totales, 3B activos | GGUF | no disponible | Apache 2.0 | llama.cpp (incluye fichero de imagen) |
| harness-hub/Qwen4-35B-A3B-opencode-adapted | 35B totales, 3B activos | BF16 sin cuantizar | no disponible | Apache 2.0 | general |

El build de 2,5 bits es la variante mas agresiva de la familia MLX publicada por NetProjects (existen tambien 3, 4, 5, 6 y 8 bits) y la que menor huella de memoria ofrece, a cambio de menor acuerdo top-1 con el BF16. La version GGUF cubre llama.cpp, y existen builds con otros adaptadores de Harness Hub (pi y Hermes).

## Limitaciones y advertencias

- Perdida de calidad por cuantizacion: el acuerdo top-1 con el BF16 es del 77,4 % en texto y codigo y del 83,1 % en chat, con KL media de 0,272 y 0,321; es una degradacion medible frente al modelo sin cuantizar.
- Los cambios de precision y de tokens del adaptador (-2,6 a +2,4 puntos; -24 a -45 % de tokens) fueron medidos por Harness Hub sobre el modelo sin cuantizar, no sobre este build.
- La cuantizacion a 2 bits de los expertos enrutados puede afectar de forma desproporcionada a tareas de razonamiento o codigo no cubiertas por los conjuntos de prueba citados.
- Exclusivo de Apple Silicon: no funciona en CUDA ni en entornos sin MLX.
- El recuento de parametros (35B totales, 3B activos) procede del nombre del modelo y no esta verificado; no debe usarse para inferir el tamano real de los pesos.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto.
- Licencia Apache 2.0, la misma que Qwen4 y el adaptador; conviene revisar el fichero `LICENSE` para los terminos exactos.
- El proyecto no esta afiliado a Alibaba Group, al equipo Qwen, a Harness Hub ni a OpenCode; LayerFit es marca registrada de NetProjects.
- Riesgo de alucinacion y fiabilidad en produccion: no disponible en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-2.5bit
- Modelo base (adaptador OpenCode): https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted
- Repositorio LayerFit: https://github.com/internet-projects/layerfit
- Qwen4-35B-A3B LayerFit MLX 2.5-bit (sin adaptador): https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-2.5bit
- OpenCode: https://opencode.ai
- NetProjects: https://netprojects.com
- Guia de ejecucion de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Variantes del mismo modelo: 3 bits (https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-3bit), 4 bits (https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-4bit), 5 bits (https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-5bit), 6 bits (https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-6bit), 8 bits (https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-8bit), GGUF (https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF)
- Variantes con otros adaptadores: pi 4-bit (https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit), pi GGUF (https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-GGUF), Hermes 4-bit (https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit), Hermes GGUF (https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF)
