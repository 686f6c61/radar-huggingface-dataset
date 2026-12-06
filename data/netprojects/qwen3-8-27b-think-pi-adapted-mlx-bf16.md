# netprojects/Qwen3.8-27B-think-pi-adapted-MLX-bf16

## Resumen

Qwen3.8-27B-think-pi-adapted-MLX-bf16 es una conversión al framework MLX de Apple Silicon del adaptador LoRA `harness-hub/Qwen3.8-27B-think-pi-adapted`, fusionado sobre el modelo base `Qwen/Qwen3.8-27B`. Lo publica el usuario `netprojects` y su propósito es ofrecer los pesos completos en precisión bf16 para ejecución nativa en chips Apple (serie M), manteniendo intacto el codificador visual y la capa MTP (multi-token prediction) del modelo original.

El modelo base es un transformer multimodal de 27.781 millones de parámetros (unos 27,8 B) con capacidad image-text-to-text, es decir, acepta imágenes y texto como entrada. El adaptador añadido fue entrenado con aprendizaje por refuerzo (AsyncGRPO en TRL) dentro del agente de programación `pi`, con el modo de razonamiento activado y un límite de salida de 32.768 tokens. El objetivo declarado es reducir la longitud del razonamiento sin degradar la precisión en tareas de ingeniería de software y terminal.

La relevancia de esta build concreta radica en que es la referencia de fidelidad de la familia: sirve como punto de comparación para las versiones cuantizadas a 4, 6 y 8 bits del mismo autor, y está pensada para Macs con 128 GB de memoria unificada o más. La licencia es Apache 2.0 y el repositorio ocupa 55,6 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con capa MTP; familia Qwen3.5 |
| Parámetros totales | 27.781.427.952 (≈27,8 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el límite de salida en entrenamiento es de 32.768 tokens) |
| Tipos de cuantización | Esta build es bf16 sin cuantizar; la familia incluye variantes 4-bit, 6-bit, 8-bit, LayerFit-MLX-4bit, GGUF (Q4_K_M, Q6_K) y adaptador LoRA |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`); existen builds GGUF en la familia |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de la familia Qwen3.5 con codificador visual y una capa MTP (multi-token prediction) que se conserva en esta conversión. La build bf16 mantiene los pesos en precisión completa, sin pérdida por cuantización, y se genera con `mlx-vlm` a partir de la fusión del adaptador sobre `Qwen/Qwen3.8-27B` (revisiones `c85fad6` y `3756181` respectivamente).

El adaptador `think-pi` se entrenó con aprendizaje por refuerzo mediante AsyncGRPO en la librería TRL, dentro del agente de programación `pi`, con el modo de razonamiento activado, esfuerzo de razonamiento `xhigh` y un tope de salida de 32.768 tokens. Se publicó el checkpoint del paso 90, elegido entre los pasos 70, 90, 120 y 150. Según el autor, el adaptador logra resultados equivalentes a los del modelo base con razonamiento activado pero consumiendo aproximadamente un 42 % menos de tokens de salida en SWE-bench Pro (media) y un 35 % menos (mediana) en Terminal-Bench 2.1.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento activado (etiquetas think), entrenado específicamente con `thinking on`.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text), con codificador visual incluido.
- Programación y tareas de agente de código: resolución de bugs, edición de ficheros, ejecución de comandos en terminal.
- Razonamiento multi-paso orientado a agentes, con integración en el arnés `pi` mediante API compatible con OpenAI Chat Completions.
- Capacidad de predicción multi-token (capa MTP) heredada del modelo base.
- Soporte de plantilla de chat con `enable_thinking` para alternar el razonamiento.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no se documenta explícitamente en la información disponible.

## Casos de uso

- Agente de programación local en Mac: servir el modelo con `mlx_lm.server` y conectarlo a `pi` mediante `api: openai-completions` permite resolver tareas de reparación de tests y bugs sin salir del equipo, aprovechando el modo de razonamiento entrenado.
- Automatización de tareas de terminal: el modelo fue evaluado en Terminal-Bench 2.1, por lo que encaja en flujos donde el agente debe inspeccionar el sistema de ficheros, ejecutar comandos y corregir errores de forma iterativa.
- Revisión de código con capturas: al aceptar entrada de imagen y texto, puede analizar diagramas, errores en pantalla o capturas de interfaces junto con el código fuente asociado.
- Asistente de desarrollo offline y privado: al ejecutarse íntegramente en Apple Silicon con MLX, no requiere enviar código a servicios externos, lo que resulta adecuado para entornos con requisitos de confidencialidad.
- Referencia de evaluación de cuantizaciones: esta build bf16 sirve como patrón para medir la fidelidad de las variantes 4/6/8 bits (KL frente a bf16, coincidencia del siguiente token) en un pipeline de validación propio.
- Investigación sobre eficiencia de razonamiento: al reducir tokens de salida manteniendo precisión, es útil para estudiar el coste del razonamiento en agentes y comparar checkpoints de RL.
- Generación de código asistida en Python: la model card incluye ejemplos de generación de funciones (por ejemplo, parsear `1.5M` a bytes) con `mlx-lm` y `max_tokens` configurable.

## Benchmarks y rendimiento

Resultados publicados por el autor del adaptador, con razonamiento activado y un intento por tarea:

| Benchmark | Qwen3.8-27B, thinking | pi-adapted, thinking | think-pi |
|---|---|---|---|
| SWE-bench Pro (hard 51) | 74,5 % | 74,5 % | 76,5 % |
| Terminal-Bench 2.1 (87 tareas) | 60,9 % | 59,8 % | 57,5 % |

El autor indica que las diferencias no son significativas y que las tres configuraciones están al mismo nivel, con la ventaja de un 42 % menos de tokens de salida en SWE-bench Pro (media) y un 35 % menos (mediana) en Terminal-Bench 2.1.

Fidelidad de las builds MLX de la familia:

| Build | Tamaño | Mismo siguiente token que bf16 | KL vs bf16 | GSM8K (50 preguntas) | Memoria pico, prompt de 8K | Memoria de Mac sugerida |
|---|---|---|---|---|---|---|
| MLX-6bit | 23,1 GB | 98,8 % | 0,0014 | 46/50 | 23,4 GB | 36 GB+ |
| MLX-8bit | 30,0 GB | 99,1 % | 0,0004 | 44/50 | 29,7 GB | 48 GB+ |
| MLX-4bit | 16,3 GB | 96,0 % | 0,0187 | 46/50 | 17,1 GB | 32 GB+ |
| MLX-bf16 (esta build) | 55,6 GB | referencia | referencia | 45/50 | 53,4 GB | 96 GB+ |

## Requisitos de hardware

- Memoria unificada: la build bf16 requiere 96 GB o más según el autor; la memoria pico medida con un prompt de 8K tokens es de 53,4 GB.
- GPU: no aplica CUDA; está diseñada para Apple Silicon (serie M). No se documentan requisitos para A100, H100 o RTX 4090.
- Cabe en Mac de 128 GB como build de referencia; para 64 GB se recomienda la variante 8-bit, para 48 GB la 6-bit y para 32 GB la 4-bit o la GGUF Q4_K_M.
- Despliegue: `mlx-lm>=0.32.2` (servidor compatible con OpenAI vía `mlx_lm.server`), `mlx-vlm>=0.7.11` para entrada de imagen, LM Studio (MLX) y, para la familia, llama.cpp/Ollama con los GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-think-pi-adapted-MLX-bf16 (esta build) | 27,8 B | no disponible | SWE-bench Pro 76,5 %; Terminal-Bench 2.1 57,5 % | Apache 2.0 | MLX bf16, 55,6 GB |
| Qwen3.8-27B (thinking) | 27,8 B | no disponible | SWE-bench Pro 74,5 %; Terminal-Bench 2.1 60,9 % | no disponible | pesos originales |
| Qwen3.8-27B-pi-adapted (thinking) | 27,8 B | no disponible | SWE-bench Pro 74,5 %; Terminal-Bench 2.1 59,8 % | no disponible | adaptador |
| MLX-6bit de la misma familia | 27,8 B | no disponible | 98,8 % de coincidencia con bf16; GSM8K 46/50 | Apache 2.0 | MLX 6-bit, 23,1 GB |

## Limitaciones y advertencias

- El adaptador se entrenó y evaluó con el razonamiento activado; desactivarlo puede degradar el comportamiento esperado.
- El límite de salida usado en entrenamiento es de 32.768 tokens; configurar `maxTokens` por debajo puede truncar el razonamiento.
- El autor califica las diferencias en Terminal-Bench 2.1 como no significativas, pero el resultado de think-pi (57,5 %) es inferior al del modelo base (60,9 %); conviene validar en el dominio propio.
- La build bf16 exige 96 GB o más de memoria unificada; en equipos menores debe usarse una variante cuantizada, con la pérdida de fidelidad correspondiente (KL de 0,0187 en 4-bit).
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; es inherente a los modelos generativos y debe mitigarse con verificación.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento uniforme fuera de los idiomas del modelo base.
- Licencia Apache 2.0, que permite uso comercial, pero deben respetarse las condiciones del modelo base y del adaptador original.
- La integración con `pi` requiere usar la API Chat Completions (`openai-completions`), no la API Responses.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-bf16
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen3.8-27B-think-pi-adapted
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Build MLX 6-bit: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-6bit
- Build MLX 8-bit: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-8bit
- Build MLX 4-bit: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-4bit
- Build LayerFit MLX 4-bit: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-4bit
- Build GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-GGUF
- Adaptador LoRA MLX: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-adapter
- Repositorio del agente pi: https://github.com/earendil-works/pi
- Perfil del autor: https://huggingface.co/netprojects
