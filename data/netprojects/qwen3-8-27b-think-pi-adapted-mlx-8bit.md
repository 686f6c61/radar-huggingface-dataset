# netprojects/Qwen3.8-27B-think-pi-adapted-MLX-8bit

## Resumen

Qwen3.8-27B-think-pi-adapted-MLX-8bit es una conversión a formato MLX de 8 bits del adaptador LoRA `Qwen3.8-27B-think-pi-adapted` de harness-hub, fusionado sobre el modelo base Qwen3.8-27B de Qwen y empaquetado por el usuario netprojects para Apple Silicon. El adaptador original fue entrenado con aprendizaje por refuerzo (AsyncGRPO en TRL) dentro del agente de programación pi, con el modo de razonamiento activado (etiquetas think), esfuerzo de razonamiento xhigh y un tope de salida de 32.768 tokens.

El modelo está orientado a tareas de agente de programación (coding agent) y razonamiento multi-paso, con soporte multimodal de entrada imagen-texto (pipeline `image-text-to-text`) gracias a que la conversión incluye el codificador de visión y la capa MTP de Qwen. La relevancia de esta variante concreta es que mantiene prácticamente la fidelidad del modelo en bf16 (99,1 % de coincidencia en el siguiente token, KL de 0,0004) mientras reduce el tamaño a 30,0 GB, lo que permite ejecutarlo localmente en Macs de 64 GB o más.

El modelo base tiene 27B parámetros según su denominación, licencia Apache 2.0 y una ventana de contexto que no se detalla en la información disponible; el tope de salida usado en entrenamiento es de 32.768 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.8-27B) con codificador de visión y capa MTP; pesos en MLX |
| Parametros totales | 27B (según denominación del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (tope de salida en entrenamiento: 32.768 tokens) |
| Tipos de cuantizacion | 8-bit afín, grupo 64 (build principal); variantes 6-bit, 4-bit y adaptador LoRA en MLX; GGUF Q4_K_M y Q6_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (30,0 GB); también GGUF en builds hermanos |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer multimodal de 27B parámetros con codificador de visión y una capa MTP (multi-token prediction) que se conserva en la conversión. Sobre él se fusionó el adaptador LoRA `harness-hub/Qwen3.8-27B-think-pi-adapted` (revisión `c85fad6`), entrenado con AsyncGRPO en TRL dentro del agente pi con razonamiento activado, esfuerzo xhigh y tope de salida de 32.768 tokens. Se publicó el checkpoint del paso 90, elegido entre los pasos 70, 90, 120 y 150.

La conversión a MLX se realizó con mlx-vlm e incluye el codificador de visión y la capa MTP. Las capas lineales se cuantizaron a 8 bits con cuantización afín de grupo 64, obteniendo un repositorio de 30,0 GB. El tokenizador y la plantilla de chat son los archivos originales de harness-hub, sin cambios.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento activado (etiquetas think), pensado para esfuerzo de razonamiento alto.
- Programación y tareas de agente de código: el adaptador se entrenó y evaluó dentro del agente pi en tareas tipo SWE-bench y Terminal-Bench.
- Entrada multimodal imagen-texto: incluye codificador de visión y puede procesar capturas de pantalla o imágenes junto con texto (por ejemplo, interpretar errores de terminal en una captura).
- Integración con agentes mediante API compatible con OpenAI (Chat Completions), con soporte de `maxTokens` configurable hasta 32.768.
- Razonamiento más conciso: según harness-hub, obtiene puntuaciones equivalentes a la variante pi-adapted con pensamiento usando aproximadamente un 42 % menos de tokens de salida en SWE-bench Pro (media) y un 35 % menos en Terminal-Bench 2.1 (mediana).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agente de programación local en Mac: servir el modelo con `mlx_lm.server` y conectarlo al agente pi mediante `api: openai-completions` con `maxTokens: 32768`, de modo que el agente pueda resolver tareas de depuración y modificación de código (por ejemplo, "Find out why the tests in tests/test_parser.py fail and fix the bug") sin salir del equipo.
- Análisis de errores en capturas de pantalla: usar mlx-vlm con `--enable-thinking` para pasar una imagen de terminal o IDE y preguntar qué error muestra, aprovechando el codificador de visión incluido en la conversión.
- Automatización de tareas de terminal e infraestructura: el adaptador se evaluó en Terminal-Bench 2.1, por lo que es adecuado para flujos de agente que ejecutan comandos y verifican resultados en entornos de shell.
- Asistente de razonamiento con salida acotada: con el tope de 32.768 tokens y el modo de pensamiento activado, sirve para problemas que requieren cadenas de razonamiento largas pero con menor consumo de tokens que la variante pi-adapted estándar.
- Evaluación comparativa de cuantizaciones en Apple Silicon: el repositorio documenta fidelidad frente a bf16 (99,1 % de coincidencia en el siguiente token, KL 0,0004) y memoria pico (29,7 GB con prompt de 8K tokens), útil para decidir entre builds de 4, 6 y 8 bits en función de la memoria del Mac.
- Integración en LM Studio con backend MLX: el modelo está etiquetado para LM Studio MLX, por lo que puede cargarse como modelo local conversacional con capacidades de visión y razonamiento.
- Desarrollo de adaptadores LoRA: el build hermano `MLX-adapter` (638 MB) permite aplicar el adaptador sobre cualquier build MLX de Qwen3.8-27B con mlx-lm para experimentar con ajustes finos.

## Benchmarks y rendimiento

Resultados publicados por harness-hub bajo el agente pi, con pensamiento activado y un intento por tarea:

| Benchmark | Qwen3.8-27B, thinking | pi-adapted, thinking | think-pi |
|---|---|---|---|
| SWE-bench Pro (hard 51) | 74,5 % | 74,5 % | 76,5 % |
| Terminal-Bench 2.1 (87 tareas) | 60,9 % | 59,8 % | 57,5 % |

harness-hub considera las tres variantes equivalentes (las diferencias no son significativas) y destaca que think-pi logra esos resultados con aproximadamente un 42 % menos de tokens de salida en SWE-bench Pro (media) y un 35 % menos en Terminal-Bench 2.1 (mediana) que pi-adapted con pensamiento.

Fidelidad de las cuantizaciones MLX frente a bf16:

| Build | Tamaño | Mismo siguiente token que bf16 | KL vs bf16 | GSM8K (50 preguntas) | Memoria pico, prompt de 8K tokens | Memoria de Mac sugerida |
|---|---|---|---|---|---|---|
| MLX-6bit (recomendado) | 23,1 GB | 98,8 % | 0,0014 | 46/50 | 23,4 GB | 36 GB+ |
| MLX-8bit (este build) | 30,0 GB | 99,1 % | 0,0004 | 44/50 | 29,7 GB | 48 GB+ |
| MLX-4bit | 16,3 GB | 96,0 % | 0,0187 | 46/50 | 17,1 GB | 32 GB+ |
| MLX-adapter | 638 MB | LoRA solo, para mlx-lm | — | — | — | sobre cualquier build MLX de Qwen3.8-27B |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 30,0 GB de pesos; memoria pico medida de 29,7 GB con un prompt de 8K tokens.
- Memoria de Mac sugerida: 48 GB o más para este build de 8 bits; 64 GB o más es la recomendación del selector de builds para 8 bits (el 6-bit, recomendado, pide 36 GB+ y el 4-bit 32 GB+).
- GPU: diseñado para Apple Silicon (MLX); no se documentan requisitos para GPU NVIDIA en esta información.
- Cabe en GPU de consumo: sí, en Macs con memoria unificada de 48-64 GB o superior; no se indica compatibilidad con GPUs de consumo NVIDIA en la información disponible.
- Opciones de despliegue: `mlx_lm.server` (servidor compatible con OpenAI, requiere mlx-lm >= 0.32.2), mlx-vlm (>= 0.7.11) para imágenes, LM Studio con backend MLX, y builds GGUF hermanos (Q4_K_M y Q6_K) para llama.cpp, Ollama y LM Studio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-think-pi-adapted-MLX-8bit (este) | 27B | no disponible (salida 32.768 tokens) | SWE-bench Pro 76,5 %; Terminal-Bench 2.1 57,5 %; 99,1 % de coincidencia con bf16 | Apache 2.0 | Hugging Face, formato MLX y GGUF |
| Qwen3.8-27B (base, thinking) | 27B | no disponible | SWE-bench Pro 74,5 %; Terminal-Bench 2.1 60,9 % | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-pi-adapted (thinking) | 27B | no disponible | SWE-bench Pro 74,5 %; Terminal-Bench 2.1 59,8 % | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-think-pi-adapted-MLX-6bit | 27B | no disponible | 98,8 % de coincidencia con bf16; GSM8K 46/50 | Apache 2.0 | Hugging Face, 23,1 GB |

## Limitaciones y advertencias

- El adaptador se entrenó y evaluó con el modo de pensamiento activado; desactivarlo puede degradar el rendimiento esperado.
- Debe usarse la API Chat Completions (`openai-completions`) y no la API Responses, ya que así se entrenó y evaluó el adaptador.
- El tope de salida de entrenamiento es de 32.768 tokens; configurar un `maxTokens` menor puede truncar cadenas de razonamiento largas.
- El modelo está pensado para Apple Silicon (MLX); en otras plataformas hay que recurrir a los builds GGUF hermanos o al modelo base.
- No se dispone de información sobre sesgos, idiomas soportados ni ventana de contexto completa; conviene validar estos aspectos antes de usarlo en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el adaptador deben cumplir sus propias condiciones; no se detallan restricciones adicionales.
- El recuento de parámetros es la denominación del modelo base y no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El modelo tiene pocas descargas (100) y ningún like en el momento de la consulta; es un build reciente y poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador original: https://huggingface.co/harness-hub/Qwen3.8-27B-think-pi-adapted
- Variante pi-adapted sin pensamiento: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Build MLX 6-bit (recomendado): https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-6bit
- Build MLX 4-bit: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-4bit
- Adaptador MLX LoRA: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-adapter
- Builds GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-GGUF
- Agente pi: https://github.com/earendil-works/pi
- Perfil del autor: https://huggingface.co/netprojects
