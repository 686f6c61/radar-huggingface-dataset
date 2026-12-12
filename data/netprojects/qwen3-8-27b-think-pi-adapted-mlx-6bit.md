# netprojects/Qwen3.8-27B-think-pi-adapted-MLX-6bit

## Resumen

Qwen3.8-27B-think-pi-adapted-MLX-6bit es una cuantización de 6 bits en formato MLX del adaptador LoRA `harness-hub/Qwen3.8-27B-think-pi-adapted`, fusionado sobre el modelo base `Qwen/Qwen3.8-27B`. Lo publica el usuario `netprojects` con el objetivo de ofrecer una build lista para Apple Silicon que mantenga el codificador de visión y la capa MTP (multi-token prediction) de Qwen. El modelo está pensado para su uso como agente de programación dentro del harness `pi`, con el modo de razonamiento activado.

La relevancia de esta build es práctica: empaqueta un adaptador entrenado con aprendizaje por refuerzo (AsyncGRPO en TRL) sobre el agente de código `pi`, lo convierte a MLX y lo cuantiza a 6 bits afines con grupo de 64, logrando un tamaño de 23,1 GB que cabe en Macs de 48 GB o más. Según la model card, el adaptador mantiene las puntuaciones de SWE-bench Pro y Terminal-Bench 2.1 respecto al modelo base, pero con un 42% menos de tokens de salida en SWE-bench Pro (media) y un 35% menos en Terminal-Bench 2.1 (mediana), lo que reduce coste y latencia en tareas de agente.

El modelo tiene 27.781.427.952 parámetros (unos 27,8 mil millones) y pipeline `image-text-to-text`, por lo que admite entradas de imagen y texto. La licencia es Apache 2.0. No se dispone de información sobre la longitud de contexto nativa ni sobre los idiomas soportados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, según tag `qwen3_5`), con codificador de visión y capa MTP |
| Parametros totales | 27.781.427.952 (≈27,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits afín (affine), grupo 64; existen builds MLX de 4 y 8 bits y GGUF Q4_K_M y Q6_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); también hay GGUF y adaptador LoRA en MLX |

## Arquitectura y entrenamiento

El modelo base es `Qwen/Qwen3.8-27B` (revisión `3756181`), un transformer de la familia Qwen3.5 con codificador de visión y una capa MTP (multi-token prediction) que se conserva en esta conversión a MLX mediante `mlx-vlm`. Sobre ese base se fusiona el adaptador LoRA `harness-hub/Qwen3.8-27B-think-pi-adapted` (revisión `c85fad6`), entrenado con aprendizaje por refuerzo usando AsyncGRPO en TRL dentro del agente de código `pi`, con el modo de razonamiento activado, esfuerzo de razonamiento `xhigh` y un límite de salida de 32.768 tokens. Se liberó el checkpoint del paso 90, elegido entre los pasos 70, 90, 120 y 150.

La cuantización la realiza `netprojects` con `mlx-vlm`, cuantizando las capas lineales a 6 bits afines con grupo de 64. La model card reporta que esta build conserva el mismo siguiente token que bf16 en el 98,8% de los casos, con una divergencia KL de 0,0014 frente a bf16 y 46/50 aciertos en GSM8K (50 preguntas). El tokenizador y la plantilla de chat son los archivos originales de `harness-hub`, sin cambios, por lo que mantiene el mismo vocabulario y formato de tool calling que el adaptador original.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento activado (etiquetas think), entrenado y evaluado con thinking on.
- Programación y tareas de agente de código: resolución de bugs, ejecución de tests, edición de repositorios.
- Uso de herramientas (tool calling / function calling) con el mismo formato que el adaptador original.
- Razonamiento multi-paso orientado a agentes, con hasta 32.768 tokens de salida.
- Entrada de imagen y texto (pipeline `image-text-to-text`), útil para interpretar capturas de pantalla o terminal.
- Capacidades multilingües: no disponible en la información proporcionada.
- Compatibilidad con `mlx-lm` (texto) y `mlx-vlm` (imagen y texto), además de LM Studio en modo MLX.

## Casos de uso

- Agente de programación local en Mac: servir el modelo con `mlx_lm.server` y conectarlo a `pi` mediante la API compatible con OpenAI (Chat Completions), usando `maxTokens: 32768` para no truncar el razonamiento largo. Es adecuado porque el adaptador se entrenó exactamente en ese harness.
- Resolución de bugs en repositorios: el modelo puede recibir el contexto de tests fallidos y proponer parches, como en el ejemplo de la model card con `tests/test_parser.py`, gracias a su entrenamiento en SWE-bench Pro.
- Automatización de tareas de terminal: con Terminal-Bench 2.1 como referencia, puede encadenar comandos y corregir errores en sesiones de shell, con un consumo de tokens reducido frente al adaptador sin thinking.
- Análisis de capturas de pantalla: usando `mlx-vlm.generate` con `--image`, puede interpretar errores mostrados en una terminal o en una interfaz y proponer la solución.
- Asistente de código en LM Studio: la build MLX es cargable en LM Studio para uso interactivo en un Mac de 48 GB o más, sin necesidad de GPU dedicada.
- Pipelines de CI/CD locales: al exponer un servidor compatible con OpenAI, se puede integrar en scripts de revisión automática de parches o generación de tests en máquinas Apple Silicon.
- Evaluación de adaptadores LoRA: la variante `MLX-adapter` (638 MB) permite probar el LoRA sobre cualquier build MLX de Qwen3.8-27B, útil para comparar configuraciones de cuantización.

## Benchmarks y rendimiento

Resultados publicados por `harness-hub` bajo `pi`, con thinking on y un intento por tarea:

| Benchmark | Qwen3.8-27B, thinking | pi-adapted, thinking | think-pi |
|---|---|---|---|
| SWE-bench Pro (hard 51) | 74,5% | 74,5% | 76,5% |
| Terminal-Bench 2.1 (87 tareas) | 60,9% | 59,8% | 57,5% |

Métricas de fidelidad de la cuantización de esta build:

| Build | Tamano | Mismo siguiente token que bf16 | KL vs bf16 | GSM8K (50 preguntas) | Memoria pico, prompt de 8K | Memoria de Mac sugerida |
|---|---|---|---|---|---|---|
| MLX 6-bit (esta) | 23,1 GB | 98,8% | 0,0014 | 46/50 | 23,4 GB | 36 GB+ |
| MLX 8-bit | 30,0 GB | 99,1% | 0,0004 | 44/50 | 29,7 GB | 48 GB+ |
| MLX 4-bit | 16,3 GB | 96,0% | 0,0187 | 46/50 | 17,1 GB | 32 GB+ |

La model card indica que las diferencias de puntuación entre las tres variantes no son significativas, y que think-pi logra resultados equivalentes con aproximadamente un 42% menos de tokens de salida en SWE-bench Pro (media) y un 35% menos en Terminal-Bench 2.1 (mediana) que pi-adapted con thinking on.

## Requisitos de hardware

- Memoria: 23,1 GB de pesos; memoria pico de 23,4 GB con un prompt de 8K tokens; se recomienda un Mac con 36 GB o más (la tabla del autor sugiere 48 GB para esta build).
- GPU: orientado a Apple Silicon (MLX); no se documenta soporte para GPU NVIDIA en esta build.
- Cabe en Mac de 32 GB solo con la build de 4 bits (16,5 GB) o GGUF Q4_K_M (16,8 GB); la de 6 bits requiere 48 GB; la de 8 bits, 64 GB o más.
- Despliegue: `mlx-lm>=0.32.2` con `mlx_lm.server` (API compatible con OpenAI), `mlx-vlm>=0.7.11` para imagen y texto, LM Studio en modo MLX, y variantes GGUF para llama.cpp, Ollama o LM Studio.
- Latencia y throughput: no disponibles en la información proporcionada.
- Para usar con `pi` se requiere Node.js 22.19 o superior y configurar el proveedor local con `"api": "openai-completions"` y `"maxTokens": 32768`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-think-pi-adapted-MLX-6bit | 27,8 B | no disponible | SWE-bench Pro 76,5%; Terminal-Bench 2.1 57,5% | Apache 2.0 | MLX 6-bit, 23,1 GB |
| Qwen3.8-27B-think-pi-adapted-MLX-8bit | 27,8 B | no disponible | mismos benchmarks (adaptador idéntico) | Apache 2.0 | MLX 8-bit, 30,0 GB |
| Qwen3.8-27B-think-pi-adapted-MLX-4bit | 27,8 B | no disponible | mismos benchmarks (adaptador idéntico) | Apache 2.0 | MLX 4-bit, 16,3 GB |
| Qwen3.8-27B (base, thinking) | 27,8 B | no disponible | SWE-bench Pro 74,5%; Terminal-Bench 2.1 60,9% | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado con thinking on: desactivar el modo de razonamiento puede degradar el rendimiento respecto a las cifras publicadas.
- El adaptador se entrenó con un límite de salida de 32.768 tokens; configurar un `maxTokens` menor puede truncar el razonamiento.
- Entrenado y evaluado a través de la API Chat Completions, no de la API Responses; usar la primera para reproducir resultados.
- La cuantización a 6 bits introduce una divergencia KL de 0,0014 frente a bf16 y un 1,2% de casos con siguiente token distinto; para máxima fidelidad existe la build de 8 bits.
- Riesgo de alucinación y sesgos: no se documentan en la información proporcionada, pero son inherentes a los modelos de lenguaje.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe equilibrado.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.8-27B y del adaptador original.
- Orientado a Apple Silicon; no hay build oficial para CUDA en esta publicación.
- Las puntuaciones de Terminal-Bench 2.1 de think-pi (57,5%) son inferiores a las de Qwen3.8-27B base (60,9%), aunque el autor las considera dentro del margen de no significación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-6bit
- Adaptador original: https://huggingface.co/harness-hub/Qwen3.8-27B-think-pi-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Build MLX 8-bit: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-8bit
- Build MLX 4-bit: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-4bit
- Adaptador LoRA MLX: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-adapter
- Build GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-GGUF
- Build LayerFit MLX 4-bit: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-4bit
- Repositorio del agente pi: https://github.com/earendil-works/pi
- Perfil del autor: https://huggingface.co/netprojects
