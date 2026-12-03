# netprojects/Inkling-2-Mini-pi-adapted-MLX-4-8bit

## Resumen

Inkling-2-Mini-pi-adapted-MLX-4-8bit es una conversión a MLX del adaptador LoRA `harness-hub/Inkling-2-Mini-pi-adapted`, que a su vez se aplica sobre el modelo base `thinkingmachines/Inkling-2-Mini`. El adaptador se entrenó con aprendizaje por refuerzo (AsyncGRPO de TRL) para operar el agente de programación `pi` con esfuerzo de razonamiento `high`, y consigue resolver más tareas de codificación agéntica consumiendo aproximadamente un 40% menos de tokens de salida y un tercio menos de llamadas a herramientas.

Este repositorio concreto integra el adaptador directamente en los pesos (merge exacto en bf16 sobre las proyecciones de atención q, k, v y o) y convierte el conjunto a formato MLX para Apple Silicon, incluyendo el codificador visual de Inkling y el borrador de decodificación especulativa DSpark (`mtp.safetensors`). El resultado es un modelo multimodal imagen-texto listo para ejecutarse en un Mac sin cargar adaptadores por separado.

El modelo tiene 26.388.641.280 parámetros totales y una arquitectura MoE (mezcla de expertos), con los expertos enrutados preservados en sus formatos nativos (NVFP4 en capas 0–19, MXFP8 en capas 20–23). El tamaño del build es de 19,5 GB más 0,64 GB del borrador, y está pensado para equipos con 64 GB de memoria unificada o más. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con codificador visual y decodificación especulativa DSpark |
| Parámetros totales | 26.388.641.280 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4/8-bit mixto (atención en bf16; expertos enrutados NVFP4 en capas 0–19 y MXFP8 en capas 20–23); variantes LayerFit adicionales en 4-bit, 3-bit, 2.5-bit y 2-bit |
| Idiomas soportados | no disponible (la evaluación de fidelidad incluye textos en inglés, griego y alemán) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), más `mtp.safetensors` para el borrador especulativo |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer con mezcla de expertos (MoE) y capacidades multimodales imagen-texto. Sobre él se aplicó un adaptador LoRA entrenado por Harness Hub mediante aprendizaje por refuerzo con AsyncGRPO de TRL, orientado a manejar el agente de programación `pi` con esfuerzo de razonamiento `high`. El adaptador solo modifica las proyecciones de atención (q, k, v, o) del modelo de lenguaje, lo que permite un merge exacto: en este build esas proyecciones se mantienen en bf16 y el merge se calcula como W + 2·B·A redondeado una sola vez a bf16. Los expertos enrutados se conservan tal cual los publicó Thinking Machines, en los formatos nativos de MLX.

La conversión a MLX incluye el codificador visual y el borrador de decodificación especulativa DSpark (`mtp.safetensors`), que permite acelerar la generación mediante decodificación especulativa (con `--draft-kind dflash --draft-block-size 4`, especialmente eficaz en edición y reescritura de código). Se verificó la integridad del merge con una comprobación independiente en NumPy (float64): las 96 proyecciones coinciden con el redondeo a bf16 y el resto de tensores y ficheros son idénticos byte a byte al build estándar 4/8-bit.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (`thinking`), devuelto por separado en el servidor.
- Codificación agéntica: resolución de tareas de programación multi-paso con el agente `pi`.
- Llamada a herramientas (tool calling / function calling) con salida en formato OpenAI `tool_calls` mediante el servidor `inkling2-mlx`.
- Capacidades multimodales imagen-texto (pipeline `image-text-to-text`), con codificador visual incluido.
- Decodificación especulativa con el borrador DSpark para acelerar la inferencia.
- Soporte multilingüe parcial (se evaluó fidelidad con textos en inglés, griego y alemán; la lista completa de idiomas no está disponible).
- Integración con LM Studio y MLX-VLM.

## Casos de uso

- Agente de programación local: ejecutar el agente `pi` contra el servidor OpenAI-compatible en un Mac, usando `openai-completions` y esfuerzo de razonamiento `high`, para resolver tareas de codificación de forma autónoma con menos tokens y llamadas a herramientas.
- Automatización de tareas de terminal: abordar benchmarks tipo Terminal-Bench (sesiones de shell, edición de ficheros, comandos) aprovechando la mejora del adaptador en tareas agénticas de terminal.
- Resolución de issues en repositorios (estilo SWE-bench Pro): el adaptador reduce un 40% los tokens de salida y un 33% las llamadas a herramientas en tareas que ambos modelos resuelven, lo que abarata y acelera el ciclo.
- Asistencia de código en local sin conexión: desplegar con MLX-VLM en Apple Silicon para autocompletado y generación de scripts (por ejemplo, one-liners de bash) sin depender de la nube.
- Procesamiento de imágenes con descripción textual: usar el codificador visual para tareas imagen-texto (descripción de imágenes, preguntas sobre capturas) en local.
- Aceleración de edición y reescritura de código: activar el borrador DSpark (`--draft-kind dflash --draft-block-size 4`) para reducir latencia en flujos de edición de código.
- Integración en LM Studio: cargar el modelo en LM Studio para prototipado rápido de agentes con tool calling en un Mac.

## Benchmarks y rendimiento

Resultados publicados por Harness Hub con el modelo bf16 y el adaptador servido por vLLM (pi 1.7.0, razonamiento `high`, comparación emparejada adaptador vs base):

| Benchmark | Inkling 2 Mini | pi-adapted | Diferencia |
|---|---|---|---|
| Terminal-Bench 2.1, avg@3, 1 h | 44,2% | 56,9% | +12,7 ± 6,4 |
| Terminal-Bench 2.1, pass@3, 1 h | 56,2% | 70,8% | +14,6 ± 8,0 |
| SWE-bench Pro (hard 51), 1 intento, 2 h | 66,7% | 70,6% | +3,9 ± 14,5 |
| Tokens de salida en tareas resueltas por ambos, Terminal-Bench 2.1 | 15,8k | 9,8k | −38% |
| Tokens de salida en tareas resueltas por ambos, SWE-bench Pro | 39,2k | 23,6k | −40% |
| Llamadas a herramientas en tareas resueltas por ambos, SWE-bench Pro | 72 | 48 | −33% |

Harness Hub advierte que los intervalos son amplios con estos recuentos de tareas y que las ganancias de eficiencia son la parte más consistente.

Fidelidad de las variantes LayerFit respecto a este build 4/8-bit (KL sobre los 64 tokens más probables, 12 textos de 256 tokens):

| Build | Tamaño | Mac necesaria | Mismo siguiente token | KL |
|---|---|---|---|---|
| 4/8-bit (este) | 19,5 GB + 0,64 GB | 64 GB o más | referencia | – |
| LayerFit 4-bit | 16,5 GB + 0,64 GB | 32 GB o más | 99,2% | 0,0013 |
| LayerFit 3-bit | 14,1 GB + 0,64 GB | 32 GB | 98,5% | 0,0055 |
| LayerFit 2.5-bit | 10,8 GB + 0,64 GB | 24 GB | 97,4% | 0,0200 |
| LayerFit 2-bit | 9,5 GB + 0,64 GB | 24 GB | 97,0% | 0,0298 |

## Requisitos de hardware

- Memoria unificada: 64 GB o más para este build (19,5 GB de pesos + 0,64 GB del borrador). Pico medido de 27,6 GB con un prompt de 8K tokens en un MacBook Pro M5 Max de 128 GB.
- Alternativas para menos memoria: builds LayerFit de 4-bit (32 GB), 3-bit (32 GB), 2.5-bit (24 GB) y 2-bit (24 GB).
- Plataforma: Apple Silicon exclusivamente (MLX); no aplica a GPU NVIDIA/AMD.
- Despliegue: MLX-VLM (desde main) con `mlx_vlm.server`; para tool calls en formato OpenAI, el paquete `inkling2-mlx` (MLX-VLM más el parser de tool calls de Inkling); también integrable en LM Studio.
- Decodificación especulativa: añadir `--draft-model ... --draft-kind dflash --draft-block-size 4` al servidor.
- Latencia y throughput: no disponibles (solo se documenta el pico de memoria).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-pi-adapted-MLX-4-8bit (este) | 26,4B (MoE) | no disponible | Apache 2.0 | MLX, Apple Silicon | Adaptado al agente pi; merge exacto |
| Inkling 2 Mini (base, thinkingmachines) | no disponible | no disponible | no disponible | Hugging Face | Base sin adaptador; referencia de benchmarks |
| Inkling-2-Mini-pi-adapted (bf16, harness-hub) | no disponible | no disponible | Apache 2.0 | Hugging Face (adaptador LoRA) | Mismo adaptador sin cuantizar a MLX |
| Builds LayerFit MLX (4/3/2.5/2-bit) | 26,4B (MoE) | no disponible | Apache 2.0 | MLX, Apple Silicon | Menor tamaño y memoria, fidelidad 97–99,2% |

## Limitaciones y advertencias

- El adaptador se entrenó y evaluó con la API `openai-completions`, no con la Responses API; usarlo con esta última puede degradar el comportamiento.
- El adaptador no se entrenó para esfuerzo de razonamiento `none`; mantener `high` por defecto.
- Solo funciona en Apple Silicon con MLX; no es desplegable en GPU NVIDIA/AMD tal cual.
- Los intervalos de confianza de los benchmarks son amplios (por ejemplo, ±14,5 en SWE-bench Pro con 51 tareas), por lo que las mejoras de precisión deben tomarse con cautela.
- La longitud de contexto y la lista completa de idiomas no están documentadas en la información disponible.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `thinkingmachines/Inkling-2-Mini` y del adaptador original.
- El pico de memoria medido (27,6 GB) corresponde a un prompt de 8K tokens; prompts más largos pueden incrementar el consumo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-MLX-4-8bit
- Modelo base del adaptador: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build LayerFit 4-bit: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-4bit
- Build LayerFit 3-bit: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-3bit
- Build LayerFit 2.5-bit: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-2.5bit
- Build LayerFit 2-bit: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-2bit
- Repositorio del agente pi: https://github.com/earendil-works/pi
- Servidor MLX con tool calls: https://github.com/internet-projects/inkling2-mlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
