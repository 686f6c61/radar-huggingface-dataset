# netprojects/Qwen3.8-27B-think-pi-adapted-MLX-4bit

## Resumen

`netprojects/Qwen3.8-27B-think-pi-adapted-MLX-4bit` es una cuantización en 4 bits (afín, grupo de 64) del adaptador LoRA `harness-hub/Qwen3.8-27B-think-pi-adapted` fusionado sobre `Qwen/Qwen3.8-27B`, convertida a formato MLX para Apple Silicon con `mlx-vlm`, incluyendo el codificador de visión y la capa MTP de Qwen. El resultado es un modelo multimodal de tipo image-text-to-text de 27.000 millones de parámetros nominales y 16,3 GB de pesos, pensado para ejecutarse en Macs con 32 GB de memoria unificada o más.

El adaptador base fue entrenado con aprendizaje por refuerzo (AsyncGRPO en TRL) dentro del agente de programación `pi`, con el modo de razonamiento activado (etiquetas think), esfuerzo de razonamiento `xhigh` y un límite de salida de 32.768 tokens. Su relevancia radica en que mantiene las puntuaciones del modelo base en tareas de agentes de programación (SWE-bench Pro, Terminal-Bench 2.1) reduciendo de forma notable el número de tokens de salida: alrededor de un 42 % menos en SWE-bench Pro y un 35 % menos en Terminal-Bench 2.1 frente al adaptador `pi-adapted` con razonamiento activado.

El autor advierte de que esta build está superada por `Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-4bit`, de tamaño similar y con un error KL un 36 % menor frente a bf16; esta versión se mantiene publicada por compatibilidad con configuraciones existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.8-27B) con codificador de visión y capa MTP; cuantización MLX de capas lineales |
| Parametros totales | 27B nominales (no disponible el recuento exacto verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el adaptador se entrenó con un límite de salida de 32.768 tokens) |
| Tipos de cuantizacion | 4-bit afín, grupo de 64 (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (16,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.8-27B` (revisión `3756181`), sobre el que se fusiona el LoRA `harness-hub/Qwen3.8-27B-think-pi-adapted` (revisión `c85fad6`). La conversión a MLX se realizó con `mlx-vlm` e incluye el codificador de visión y la capa MTP (multi-token prediction) de Qwen. Las capas lineales se cuantizan a 4 bits con cuantización afín y grupo de 64. No se dispone de datos sobre el número de tokens de entrenamiento del modelo base ni sobre la composición de su dataset.

El adaptador se entrenó mediante RL con AsyncGRPO en TRL dentro del agente `pi`, con razonamiento activado, esfuerzo `xhigh` y un tope de 32.768 tokens de salida. Se publicó el checkpoint del paso 90, elegido entre los pasos 70, 90, 120 y 150. Es el hermano con razonamiento activado de `Qwen3.8-27B-pi-adapted`, y según el autor mantiene las puntuaciones del modelo base con un consumo de tokens de salida significativamente menor.

## Capacidades

- Generación de texto y razonamiento con modo de razonamiento activado (etiquetas think), entrenado para esfuerzo `xhigh`.
- Comprensión de imágenes y texto (pipeline `image-text-to-text`), gracias al codificador de visión incluido en la conversión MLX.
- Programación y uso como agente de código dentro del arnés `pi`, con tareas multi-paso sobre repositorios.
- Integración mediante API compatible con OpenAI Chat Completions a través de `mlx_lm.server`.
- Compatibilidad con LM Studio (builds MLX), `mlx-lm` y `mlx-vlm`.
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada.

## Casos de uso

- Agente de programación local en Mac: servir el modelo con `mlx_lm.server` y conectarlo a `pi` mediante el proveedor `local` con `"api": "openai-completions"` y `"maxTokens": 32768`, de modo que el agente diagnostique fallos de tests y aplique parches sin salir del equipo.
- Reducción de coste en tareas de razonamiento largo: al generar aproximadamente un 42 % menos de tokens en SWE-bench Pro que el adaptador `pi-adapted` con razonamiento activado, es adecuado para flujos donde la latencia y el consumo de tokens de salida son críticos.
- Revisión de código asistida por visión: al incluir codificador de visión, puede analizar capturas de pantalla de errores, diagramas de arquitectura o interfaces para generar explicaciones y cambios de código.
- Automatización de tareas de terminal: con un rendimiento de 57,5 % en Terminal-Bench 2.1, puede emplearse en agentes que ejecutan comandos y resuelven incidencias en entornos de shell.
- Prototipado de aplicaciones multimodales en Python: cargando el modelo con `mlx_lm.load` y aplicando la plantilla de chat con `enable_thinking=True`, se pueden construir asistentes que combinen texto e imagen en local.
- Despliegue en equipos con 32 GB de memoria unificada: es la build recomendada por el autor para Macs de 32 GB, lo que permite ejecutar un modelo de 27B en hardware de consumo Apple sin depender de la nube.

## Benchmarks y rendimiento

Resultados publicados por el autor del adaptador base, con razonamiento activado y un intento por tarea:

| Benchmark | Qwen3.8-27B, thinking | pi-adapted, thinking | think-pi |
|---|---|---|---|
| SWE-bench Pro (hard 51) | 74,5 % | 74,5 % | 76,5 % |
| Terminal-Bench 2.1 (87 tareas) | 60,9 % | 59,8 % | 57,5 % |

El autor indica que las diferencias no son significativas y que `think-pi` alcanza puntuaciones equivalentes con aproximadamente un 42 % menos de tokens de salida (media) en SWE-bench Pro y un 35 % menos (mediana) en Terminal-Bench 2.1.

Métricas de fidelidad de la cuantización frente a bf16:

| Build | Tamano | Mismo siguiente token que bf16 | KL vs bf16 | GSM8K (50 preguntas) | Memoria pico, prompt de 8K tokens | Memoria de Mac sugerida |
|---|---|---|---|---|---|---|
| MLX-6bit (recomendada) | 23,1 GB | 98,8 % | 0,0014 | 46/50 | 23,4 GB | 36 GB+ |
| MLX-8bit | 30,0 GB | 99,1 % | 0,0004 | 44/50 | 29,7 GB | 48 GB+ |
| MLX-4bit (esta build) | 16,3 GB | 96,0 % | 0,0187 | 46/50 | 17,1 GB | 32 GB+ |
| MLX-adapter | 638 MB | LoRA solo, para mlx-lm | — | — | — | — |

## Requisitos de hardware

- Memoria pico medida con un prompt de 8.000 tokens: 17,1 GB para esta build de 4 bits.
- Memoria de Mac sugerida por el autor: 32 GB o más.
- Tamaño de descarga: 16,3 GB (el autor recomienda que la descarga no supere aproximadamente el 60 % de la memoria del equipo).
- GPU recomendadas: Apple Silicon con memoria unificada; no aplica a GPU NVIDIA/AMD en esta build MLX.
- Cabe en Mac de 32 GB; para 48 GB el autor recomienda la build de 6 bits y para 64 GB o más la de 8 bits.
- Opciones de despliegue: `mlx-lm` (servidor compatible con OpenAI), `mlx-vlm`, LM Studio (builds MLX) y el agente `pi`. El autor publica además una build GGUF para llama.cpp, Ollama y LM Studio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Build | Tamano | Fidelidad vs bf16 (KL) | GSM8K (50) | Memoria pico (8K) | Memoria de Mac |
|---|---|---|---|---|---|
| MLX-4bit (esta build) | 16,3 GB | 0,0187 | 46/50 | 17,1 GB | 32 GB+ |
| MLX-6bit | 23,1 GB | 0,0014 | 46/50 | 23,4 GB | 36 GB+ |
| MLX-8bit | 30,0 GB | 0,0004 | 44/50 | 29,7 GB | 48 GB+ |
| LayerFit-MLX-4bit (sucesora) | similar | KL un 36 % menor que 4-bit plano | no disponible | no disponible | 32 GB+ |
| GGUF Q4_K_M | 16,8 GB | no disponible | no disponible | no disponible | 32 GB |

Frente al adaptador `pi-adapted` sin modo de razonamiento, `think-pi` mantiene puntuaciones equivalentes en SWE-bench Pro y Terminal-Bench 2.1 con menos tokens de salida.

## Limitaciones y advertencias

- Build superada: el autor recomienda `Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-4bit`, con un error KL un 36 % menor frente a bf16; esta versión solo se mantiene por compatibilidad.
- La cuantización a 4 bits reduce la fidelidad: solo el 96,0 % de los siguientes tokens coinciden con bf16 y el KL es de 0,0187, muy superior al de las builds de 6 y 8 bits.
- El adaptador se entrenó y evaluó con el modo de razonamiento activado; desactivarlo puede degradar el comportamiento esperado.
- El adaptador se entrenó mediante la API Chat Completions, no la Responses API; usar la API incorrecta puede alterar los resultados.
- El límite de salida de entrenamiento es de 32.768 tokens; configurar un `maxTokens` menor puede truncar razonamientos largos.
- Solo es ejecutable en Apple Silicon mediante MLX; para otros entornos debe usarse la build GGUF o el modelo base.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe.
- No se han publicado datos sobre sesgos, tasas de alucinación ni evaluación de seguridad en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.8-27B y del adaptador original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-4bit
- Modelo base (adaptador): https://huggingface.co/harness-hub/Qwen3.8-27B-think-pi-adapted
- Modelo base (Qwen): https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador sin razonamiento: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Build sucesora LayerFit: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-4bit
- Build MLX 6-bit: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-6bit
- Build MLX 8-bit: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-8bit
- Adaptador MLX LoRA: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-adapter
- Build GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-GGUF
- Repositorio del agente pi: https://github.com/earendil-works/pi
- Perfil del autor: https://huggingface.co/netprojects
