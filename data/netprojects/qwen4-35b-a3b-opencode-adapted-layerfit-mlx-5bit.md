# netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-5bit

## Resumen
Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-5bit es una cuantizacion de 5 bits en formato MLX del modelo Qwen4 35B-A3B con el adaptador OpenCode de Harness Hub ya fusionado en los pesos. Lo publica NetProjects el 23 de diciembre de 2026 y esta pensado para ejecutarse en Apple Silicon, sin necesidad de cargar un adaptador aparte. El objetivo del adaptador es afinar el modelo base para que actue como motor del agente de programacion OpenCode en los tres niveles de esfuerzo de razonamiento (low, high y xhigh).

El modelo hereda arquitectura MoE de Qwen4, con capacidad de entrada de imagen y texto, tool calling y cabeza MTP. La cuantizacion LayerFit reparte la precision por capas segun sensibilidad medida: rutas siempre activas (expertos compartidos e hiperconexiones) a 8 bits, atencion y atencion lineal entre 6 y 8 bits segun la capa, expertos enrutados a 5 bits y una tabla n-gram de 15,4 GB a 5 bits con soporte de memory mapping. El repo ocupa 41,9 GB.

Es relevante porque combina en un solo artefacto el modelo base, el ajuste para agente de codigo y una cuantizacion optimizada para memoria unificada de Mac, con metricas publicadas de fidelidad frente al modelo BF16 fusionado (92,5% de coincidencia top-1 en texto y codigo, 94,0% en respuestas de chat).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con atencion y atencion lineal, hiperconexiones y cabeza MTP |
| Parametros totales | 35B segun el nombre del modelo (recuento sin verificar por el autor) |
| Parametros activos | 3B (A3B) segun el nombre del modelo (sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LayerFit MLX 5-bit (experto enrutados 5 bits, atencion 6-8 bits, expertos compartidos e hiperconexiones 8 bits, tabla n-gram 5 bits); existen builds hermanos de 2,5, 3, 4, 6 y 8 bits y version GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx), repo de 41,9 GB |

## Arquitectura y entrenamiento
El modelo base es Qwen4-35B-A3B, una arquitectura MoE con 35B parametros totales y del orden de 3B activos, que incluye atencion lineal, hiperconexiones, una cabeza MTP (multi-token prediction) y una tabla n-gram de 15,4 GB. Sobre los pesos BF16 de Qwen4 (revision `e45bb952`, con pesos MTP actualizados) se fusiono el adaptador OpenCode de Harness Hub (revision `2061455f`) mediante W + (alpha/r)·B·A en float32 en las 40 proyecciones de atencion que entrena el adaptador. El adaptador se entreno para OpenCode en los niveles low, high y xhigh; no se detalla en la informacion disponible el dataset ni el esquema de RLHF/DPO utilizado.

La cuantizacion LayerFit es una receta de NetProjects que asigna bits por capa segun una medida de sensibilidad. En esta build las rutas siempre activas quedan a 8 bits, la atencion y la atencion lineal usan 6 a 8 bits segun la capa, los expertos enrutados a 5 bits y la tabla n-gram a 5 bits con posibilidad de memory mapping. Frente al modelo BF16 fusionado, con los mismos token ids, se reporta 92,5% de coincidencia top-1 y KL medio (top-64) de 0,027 en un conjunto de texto y codigo de 24 ventanas (7.488 posiciones), y 94,0% de coincidencia top-1 con KL medio de 0,041 en 12 prompts de chat (451 posiciones).

## Capacidades
- Generacion de texto y razonamiento con niveles de esfuerzo configurables (low, high, xhigh) heredados del adaptador.
- Entrada de imagen y texto (pipeline image-text-to-text): el paquete indicado pasa una pregunta sobre una imagen.
- Generacion de codigo y uso como motor de un agente de programacion (OpenCode).
- Tool calling y function calling estructurado; el paquete pasa una llamada a herramienta estructurada y el uso del resultado.
- Razonamiento multi-paso orientado a tareas de agente (parches, comandos de terminal), segun las metricas del adaptador en SWE-bench Pro y Terminal-Bench 2.1.
- Cabeza MTP incluida en los pesos para decodificacion especulativa.
- Capacidades multilingues: no disponibles en la informacion proporcionada (el modelo hereda los idiomas de Qwen4, pero no se detallan).

## Casos de uso
- Agente de programacion en local en Mac: servir con oMLX y conectar a OpenCode para resolver tareas de repositorio; el adaptador reduce de un 24% a un 34% los tokens de salida por intento resuelto en SWE-bench Pro en las mediciones de Harness Hub sobre el modelo sin cuantizar.
- Revision de codigo con contexto de imagen: gracias a la entrada image-text-to-text se pueden adjuntar capturas de interfaz o diagramas a la conversacion.
- Automatizacion de terminal: el rendimiento del adaptador en Terminal-Bench 2.1 (reduccion del 30% al 45% de tokens por intento) lo hace adecuado para agentes que generan y encadenan comandos.
- Prototipos de asistentes con tool calling sobre macOS: el formato MLX y el memory mapping de la tabla n-gram permiten integrarlo en apps nativas sin servidor externo.
- Generacion asistida de parches en pipelines de desarrollo: usar `run_qwen4.py` en modo offline como paso previo a un linter o suite de tests.
- Evaluacion comparativa de cuantizaciones: los builds de 2,5 a 8 bits permiten seleccionar el equilibrio precision/memoria para benchmarks internos.
- Uso en equipos con memoria unificada limitada: las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX descargan a disco parte del modelo para Macs mas pequenas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks completos del modelo cuantizado en la informacion disponible. Si se reportan metricas del adaptador medidas por Harness Hub sobre el modelo sin cuantizar y bajo OpenCode, y metricas de fidelidad de la cuantizacion frente al BF16 fusionado:

| Metrica | Resultado | Contexto |
|---|---|---|
| SWE-bench Pro, tokens de salida | -24% a -34% por intento resuelto | Adaptador sin cuantizar, OpenCode |
| SWE-bench Pro, precision | -2,6 / -2,6 / +1,3 puntos | low / high / xhigh |
| Terminal-Bench 2.1, tokens de salida | -30% a -45% por intento resuelto | Adaptador sin cuantizar, OpenCode |
| Terminal-Bench 2.1, precision | -3,0 / -1,4 / +2,4 puntos | low / high / xhigh |
| Texto y codigo, top-1 vs BF16 | 92,5% | 24 ventanas, 7.488 posiciones, KL medio 0,027 |
| Chat, top-1 vs BF16 | 94,0% | 12 prompts, 451 posiciones, KL medio 0,041 |

## Requisitos de hardware
- El repo pesa 41,9 GB; el autor advierte que el recuento de parametros no esta verificado y que no hay que inferir el tamano de pesos ni la VRAM a partir de el. La VRAM/Virtual RAM estimada para inferencia no esta disponible de forma oficial.
- Hardware objetivo: Apple Silicon (libreria MLX, runtime de Qwen4 incluido en oMLX 0.8.5 instalado por Homebrew), con soporte de memory mapping para la tabla n-gram.
- Macs con menos memoria unificada: las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX permiten descargar a SSD partes del modelo segun la guia de ejecucion de Qwen4.
- No se describe soporte en GPU NVIDIA ni consumer GPU fuera de Apple Silicon; para esos entornos el autor publica una version GGUF para llama.cpp.
- Opciones de despliegue: oMLX o el ejecutor offline incluido `run_qwen4.py`, con dependencias `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0` y `torchvision==0.29.2`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-5bit (este) | 35B totales / ~3B activos (nombre) | MLX 5-bit LayerFit | no disponible | Apache 2.0 | safetensors MLX |
| netprojects/Qwen4-35B-A3B-LayerFit-MLX-5bit | 35B totales / ~3B activos (nombre) | MLX 5-bit LayerFit | no disponible | Apache 2.0 | safetensors MLX |
| netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF | 35B totales / ~3B activos (nombre) | GGUF | no disponible | Apache 2.0 | GGUF |
| harness-hub/Qwen4-35B-A3B-opencode-adapted | 35B totales / ~3B activos (nombre) | BF16 (base del adaptador) | no disponible | no disponible en la informacion | safetensors |

Los builds hermanos de este mismo modelo (2,5, 3, 4, 6 y 8 bits) permiten intercambiar precision por memoria sobre la misma arquitectura y adaptador. No hay datos en la informacion proporcionada para comparar con modelos de terceros.

## Limitaciones y advertencias
- El autor indica explicitamente que no ha hecho benchmarks del modelo cuantizado; las cifras de SWE-bench Pro y Terminal-Bench 2.1 corresponden al modelo sin cuantizar y a mediciones de Harness Hub, no verificadas aqui.
- El recuento de parametros (35B totales, 3B activos) no esta verificado y precede del nombre del modelo; no debe usarse para inferir memoria de pesos o VRAM.
- La cuantizacion introduce deriva: 92,5% de coincidencia top-1 en texto/codigo y 94,0% en chat frente al BF16, con KL no nulo; puede afectar a tareas de agente sensibles a errores pequeños.
- Plataforma restringida: solo MLX y Apple Silicon; no es ejecutable directamente en CUDA sin usar la version GGUF.
- Idiomas soportados no documentados en la card.
- Al ser un ajuste para OpenCode, su comportamiento fuera de ese agente y de los niveles low/high/xhigh no esta evaluado.
- Riesgo de alucinacion y sesgos: no hay evaluaciones publicadas; hereda los del modelo base, que no se detallan en la informacion disponible.
- Licencia Apache 2.0 compatible con uso comercial segun la card, pero el autor senala no tener afiliacion con Alibaba, Qwen, Harness Hub ni OpenCode.
- La etiqueta de pipeline es image-text-to-text, pero la composicion de datos de entrenamiento y el alcance real de la vision no se detallan.

## Enlaces
- Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-5bit
- Modelo base MoE: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador OpenCode: https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted
- OpenCode: https://opencode.ai
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Build LayerFit MLX 5-bit sin adaptador: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-5bit
- Guia de ejecucion de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Builds hermanos: [2.5-bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-2.5bit), [3-bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-3bit), [4-bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-4bit), [6-bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-6bit), [8-bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-8bit), [GGUF](https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF)
- Adaptador pi: [LayerFit MLX 4-bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit), [GGUF](https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-GGUF)
- Adaptador Hermes: [LayerFit MLX 4-bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit), [GGUF](https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF)
- NetProjects: https://netprojects.com
