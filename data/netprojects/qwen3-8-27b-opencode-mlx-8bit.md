# netprojects/Qwen3.8-27B-opencode-MLX-8bit

## Resumen

Qwen3.8-27B-opencode-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon (formato MLX) de un modelo derivado de Qwen/Qwen3.8-27B, adaptado mediante LoRA por harness-hub para funcionar como motor del agente de programacion OpenCode. El adaptador original se entreno con aprendizaje por refuerzo (AsyncGRPO en TRL) sobre tareas de ingenieria de software y terminal, y este build lo fusiona con el modelo base y lo convierte a MLX incluyendo el codificador de vision y la capa MTP de Qwen. El resultado es un modelo de 27.781 millones de parametros (aproximadamente 27,8B) con capacidad image-text-to-text, pensado para ejecutarse localmente en Macs.

La relevancia de este build concreto reside en su fidelidad respecto al bf16: segun el autor, reproduce el 99,2% de los siguientes tokens del modelo sin cuantizar, con una divergencia KL de 0,0004, y ocupa 30,0 GB en disco. Frente a las variantes de 6, 4 y 3 bits, es la opcion mas cercana al modelo de referencia y esta orientada a equipos con 64 GB de memoria unificada o mas. La licencia es Apache 2.0.

El modelo esta especializado en tareas de agente de codigo: el adaptador mejora SWE-bench Pro (hard 51) del 35,3% al 51,0% y Terminal-Bench 2.1 del 46,4% al 52,4% respecto al modelo base, y con el modo thinking desactivado iguala al base con thinking a maximo esfuerzo generando aproximadamente una sexta parte de los tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), con codificador de vision y capa MTP; cuantizacion MLX affine de 8 bits, group size 64 |
| Parametros totales | 27.781.427.952 (aproximadamente 27,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (este build); la familia incluye 3, 4, 6 y 8 bits MLX, bf16 y GGUF (IQ2_M, Q3_K_M, Q4_K_M, Q6_K, Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 30,0 GB de repositorio |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B (revision 3756181), un transformer de la familia Qwen3.5 con codificador de vision y una capa MTP (multi-token prediction) que se conserva en esta conversion. Sobre el se aplico el adaptador LoRA de harness-hub/Qwen3.8-27B-opencode-adapted (revision b4171c0), entrenado con aprendizaje por refuerzo mediante AsyncGRPO en TRL para optimizar el comportamiento como agente de codigo en OpenCode sobre tareas de ingenieria de software y de terminal. Este build fusiona el adaptador con el base y convierte el conjunto a MLX con mlx-vlm, cuantizando las capas lineales a 8 bits en modo affine con group size 64.

El tokenizador y la plantilla de chat son los archivos originales de harness-hub, sin modificar, de modo que el vocabulario y el formato de tool calls son identicos a los de Qwen3.8-27B (formato XML de Qwen para las llamadas a herramientas). El adaptador se entreno y evaluo con el modo thinking desactivado, y el autor recomienda mantenerlo asi en produccion. La ficha no detalla el numero de tokens de entrenamiento ni la composicion del dataset, que se remiten a la model card del adaptador original.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen3.8-27B.
- Generacion y comprension de codigo, con especializacion en tareas de ingenieria de software (localizacion y correccion de bugs, cambios multi-archivo).
- Operacion como agente de terminal: ejecucion de comandos, interpretacion de salidas y resolucion de tareas de Terminal-Bench.
- Tool calling / function calling en el formato XML de Qwen, compatible con el servidor OpenAI-compatible de mlx-lm.
- Capacidades de vision (pipeline image-text-to-text): interpretacion de imagenes, incluidos pantallazos de terminal, mediante mlx-vlm.
- Modo thinking opcional (etiquetas think), aunque el adaptador esta entrenado y evaluado con thinking desactivado.
- Integracion con OpenCode como proveedor local mediante API compatible con OpenAI.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de codigo local en OpenCode: servir el modelo con `mlx_lm.server` y configurarlo como proveedor local permite lanzar tareas como "encuentra por que fallan los tests de tests/test_parser.py y corrige el bug" sin enviar codigo a la nube, algo relevante para repositorios confidenciales.
- Correccion de bugs guiada por tests: el adaptador esta optimizado para el ciclo leer test, inspeccionar codigo, aplicar parche y verificar, con mejoras medidas en SWE-bench Pro, lo que lo hace adecuado para tareas de mantenimiento en pipelines de integracion continua ejecutados en local.
- Automatizacion de terminal: al estar entrenado en Terminal-Bench, puede interpretar errores de shell y proponer o ejecutar secuencias de comandos correctivas en entornos de desarrollo.
- Analisis de pantallazos y errores visuales: con mlx-vlm puede recibir una captura de terminal o de una interfaz y describir el error mostrado, util para asistencia en soporte tecnico o depuracion remota.
- Asistente de refactorizacion en el editor: integrado via API OpenAI-compatible con LM Studio u otras herramientas, sirve para tareas de edicion multi-archivo manteniendo el contexto del repositorio en una sola maquina.
- Prototipado de agentes multi-paso: el soporte de tool calling en formato Qwen y la capa MTP permiten construir bucles de agente (planificar, llamar herramienta, observar, repetir) en un Mac de 64 GB o mas, sin coste de API.
- Desarrollo en entornos con requisitos de privacidad: al ejecutarse integramente en Apple Silicon, encaja en equipos donde el codigo no puede salir del portatil.

## Benchmarks y rendimiento

Resultados publicados por el autor del adaptador (OpenCode, thinking desactivado), comparando el adaptador frente al modelo base:

| Benchmark | Modelo base | Con adaptador opencode |
|---|---|---|
| SWE-bench Pro (hard 51) | 35,3% | 51,0% |
| Terminal-Bench 2.1 | 46,4% | 52,4% |

Fidelidad de la cuantizacion respecto a bf16, segun el autor:

| Build | Tamano | Mismo siguiente token que bf16 | KL vs bf16 |
|---|---|---|---|
| MLX 6 bits (recomendado) | 23,1 GB | 98,7% | 0,0014 |
| MLX 8 bits (este build) | 30,0 GB | 99,2% | 0,0004 |
| MLX 4 bits | 16,3 GB | 96,7% | 0,0203 |
| MLX 3 bits | 13,8 GB | 93,4% | 0,0812 |
| MLX bf16 | 55,6 GB | referencia | referencia |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales para este modelo.

## Requisitos de hardware

- Memoria: el autor situa este build de 30,0 GB en Macs de 64 GB o mas, dejando espacio para macOS y prompts largos (la descarga es como maximo el 60% de la memoria).
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o superior; para 48 GB existe el build de 6 bits (23,1 GB) y para 32 GB el de 4 bits (16,5 GB).
- Cabe en consumer GPU: si, en equipos Apple Silicon; no se mencionan GPU NVIDIA en la informacion disponible.
- Despliegue: mlx-lm (servidor OpenAI-compatible, `mlx_lm.server`), mlx-vlm (vision), LM Studio (MLX) y OpenCode como cliente. Tambien existe una familia GGUF para llama.cpp, Ollama y LM Studio.
- Ajuste opcional: `sudo sysctl iogpu.wired_limit_mb=12800` para permitir que la GPU use mas memoria (solo en builds de gama baja; se pierde al reiniciar).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-opencode-MLX-8bit (este) | 27,8B | no disponible | Agente de codigo (OpenCode), vision | Apache 2.0 | MLX 8 bits, 30,0 GB |
| Qwen3.8-27B-opencode-MLX-6bit | 27,8B | no disponible | Agente de codigo (OpenCode), vision | Apache 2.0 | MLX 6 bits, 23,1 GB |
| Qwen3.8-27B (base) | 27,8B | no disponible | Proposito general | no disponible | pesos originales |
| Qwen3.8-27B-opencode-adapted (LoRA) | 27,8B + adaptador | no disponible | Agente de codigo | Apache 2.0 | LoRA de 638 MB para mlx-lm |

La comparacion principal es interna a la familia: el build de 6 bits ofrece el mejor equilibrio tamano/fidelidad (98,7% de coincidencia, KL 0,0014) y el de 8 bits la mayor fidelidad (99,2%, KL 0,0004). No se dispone de datos de benchmarks frente a modelos de otros autores.

## Limitaciones y advertencias

- El adaptador se entreno y evaluo con thinking desactivado; el autor recomienda mantenerlo asi. Activar el modo thinking puede degradar el comportamiento esperado.
- Es una cuantizacion de 8 bits: aunque la fidelidad es alta (KL 0,0004), no es identica al bf16 y puede acumular pequenas divergencias en tareas largas.
- Requiere hardware Apple Silicon con 64 GB o mas de memoria unificada; no esta pensado para GPU NVIDIA ni para despliegue en servidores x86 convencionales.
- La model card no documenta sesgos conocidos, idiomas soportados ni evaluaciones de alucinacion; conviene validar en el dominio propio antes de produccion.
- La longitud de contexto no se especifica en la informacion disponible, lo que impide planificar el tamano de repositorio o de historial de conversacion que admite.
- El modelo esta especializado en codigo y terminal: su rendimiento en tareas generales de texto puede no igualar al del Qwen3.8-27B sin adaptar.
- Licencia Apache 2.0 permite uso comercial, pero se debe citar y respetar las condiciones del modelo base y del adaptador original.
- El repositorio tiene pocas descargas (663) y un solo like en el momento de la consulta; es un build de la comunidad, no oficial de Qwen.

## Enlaces

- Hugging Face (este build): https://huggingface.co/netprojects/Qwen3.8-27B-opencode-MLX-8bit
- Adaptador original: https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Build MLX 6 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit
- Build MLX 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-4bit
- Build MLX 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-3bit
- Build MLX bf16: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-bf16
- Adaptador LoRA MLX: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-adapter
- Familia GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-GGUF
- Build LayerFit MLX 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-3bit
- Build LayerFit MLX 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-4bit
- OpenCode: https://opencode.ai
- Catalogo de modelos del autor: https://huggingface.co/netprojects
