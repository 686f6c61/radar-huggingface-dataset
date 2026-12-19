# r44vTriple/Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit es una conversión no oficial a 4 bits en formato MLX del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, realizada por el usuario r44vTriple con la herramienta `mlx_lm.convert` incluida en oMLX. El modelo original es un transformer de tipo mixture-of-experts (MoE) con 30.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, entrenado por NVIDIA a partir de NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 y orientado a razonamiento, programación agéntica y uso de herramientas.

La conversión está pensada para Macs con Apple Silicon y emplea cuantización afín de 4 bits con tamaño de grupo 64, lo que da aproximadamente 4,5 bits por peso de media y reduce el repositorio a unos 17,8 GB. Según las pruebas puntuales del autor en un Mac de 64 GB de memoria, la generación alcanza unos 109 tokens por segundo con `mlx_lm.generate` y unos 94 tokens por segundo a través del servidor oMLX con API compatible con OpenAI, con un pico de memoria de 17,9 GB.

Es relevante porque permite ejecutar en hardware de consumo Apple un modelo MoE de 30B orientado a agentes y tool calling sin depender de GPUs NVIDIA, aunque el propio autor advierte de que no ha publicado benchmarks y de que la cuantización a 4 bits puede degradar la calidad frente a los pesos BF16 originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), tipo `nemotron_h` según los tags del repositorio |
| Parametros totales | 30B (según el nombre del modelo; el recuento del repositorio no está verificado) |
| Parametros activos | 3B (según el nombre del modelo; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit afín con group size 64 (aproximadamente 4,5 bits por peso de media); el modelo base está en BF16 |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW License Agreement 1.1 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors en formato MLX (librería `mlx`) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura mixture-of-experts de NVIDIA, identificado en los tags como `nemotron_h`, con 30B parámetros totales y 3B activos. NVIDIA lo entrenó a partir de `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La conversión a MLX 4-bit se realizó con `mlx_lm.convert` (oMLX 0.8.6rc2, mlx-lm 0.32.3.dev8, mlx 0.32.5) mediante el comando `mlx_lm.convert --hf-path nvidia/Nemotron-Labs-Cascade-3-30B-A3B -q --q-bits 4 --q-group-size 64`. El proceso modificó `config.json` para añadir los ajustes de cuantización y un segundo token de parada (id 2, `</s>`) junto a `<|im_end|>`, y `tokenizer_config.json` para añadir `tool_parser_type: qwen3_coder` y eliminar ajustes que MLX no utiliza. El tokenizador, la plantilla de chat, `generation_config.json` y el código del modelo se copiaron sin cambios del repositorio original. El modelo piensa antes de responder por defecto mediante etiquetas think; este comportamiento se desactiva pasando `enable_thinking=False` a la plantilla de chat.

## Capacidades

- Generación de texto conversacional con modo de razonamiento activado por defecto (etiquetas think).
- Razonamiento multi-paso y razonamiento explícito antes de la respuesta.
- Programación agéntica (`agentic-coding` según los tags).
- Uso de herramientas y function calling, con parser `qwen3_coder` configurado en el tokenizador.
- Soporte de agentes y flujos multi-turno.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente de programación local en Mac: el modelo puede generar y revisar código con razonamiento previo gracias al modo think y al soporte de tool calling, integrándose en editores o CLIs que consuman la API compatible con OpenAI de oMLX.
- Agentes de automatización de tareas en desarrollo: con `tool_parser_type: qwen3_coder` y function calling, puede orquestar llamadas a herramientas en pipelines de CI/CD o scripts de automatización ejecutados en local.
- Chat conversacional privado en Apple Silicon: al ejecutarse íntegramente en el Mac con unos 17,9 GB de pico de memoria, es adecuado para asistentes que no pueden enviar datos a la nube.
- Prototipado de agentes multi-paso: el modo de razonamiento y la arquitectura MoE con 3B parámetros activos permiten iterar sobre flujos agénticos con latencias de alrededor de 94-109 tokens por segundo.
- Evaluación de modelos MoE en hardware de consumo: útil para investigadores que quieran comparar el comportamiento de un MoE de 30B cuantizado a 4 bits frente a los pesos BF16 en tareas de razonamiento.
- Servidor local compatible con OpenAI: mediante oMLX se puede exponer el modelo como endpoint para aplicaciones existentes que ya usen la API de OpenAI, sin cambios de código en el cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no ha realizado benchmarks y remite a la model card de NVIDIA para los resultados del modelo original.

Las únicas mediciones disponibles son pruebas puntuales del autor en un Mac Apple Silicon con 64 GB de memoria:

| Prueba | Resultado |
|---|---|
| `mlx_lm.generate` (generación) | ~109 tokens/s |
| oMLX server (API compatible con OpenAI) | ~94 tokens/s |
| Pico de memoria | 17,9 GB |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el autor reporta un pico de 17,9 GB durante la inferencia con `mlx_lm.generate`; el repositorio ocupa 17,8 GB en disco.
- Hardware objetivo: Macs con Apple Silicon; el autor probó en un Mac con 64 GB de memoria unificada.
- GPU NVIDIA: no aplica, el formato MLX está diseñado para Apple Silicon.
- Cabe en GPU de consumo: sí, en Macs Apple Silicon con al menos ~20 GB de memoria unificada disponibles; no está pensado para GPUs NVIDIA consumer.
- Opciones de despliegue: `mlx-lm` (CLI `mlx_lm.generate`) y oMLX (servidor con API compatible con OpenAI). vLLM, llama.cpp, Ollama y TGI no están soportados para este formato.
- Latencia y throughput: ~109 tokens/s con `mlx_lm.generate` y ~94 tokens/s con oMLX en un Mac de 64 GB (mediciones puntuales del autor, no benchmarks).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit (esta ficha) | 30B totales / 3B activos (según nombre, no verificado) | No disponible | ~109 tokens/s en Mac 64 GB (prueba puntual) | OpenMDW 1.1 | Hugging Face, formato MLX |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (original BF16) | 30B totales / 3B activos (según nombre) | No disponible | No disponible en la información proporcionada | OpenMDW 1.1 | Hugging Face, formato original |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 | 30B totales / 3B activos (según nombre) | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de información suficiente para comparar con alternativas de otros fabricantes en la misma categoría.

## Limitaciones y advertencias

- Conversión no oficial: NVIDIA no la ha revisado ni respaldado; el autor no ha publicado benchmarks y advierte de que la cuantización a 4 bits puede degradar la calidad frente a los pesos BF16.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad ni de tasas de alucinación para esta conversión.
- Idiomas soportados: no disponibles; no se puede garantizar el rendimiento en castellano u otros idiomas.
- Longitud de contexto: no disponible; no se debe asumir una ventana concreta sin consultar la model card original.
- Licencia: OpenMDW 1.1; es necesario revisar los términos de uso comercial en el enlace de la licencia antes de desplegar en producción.
- Restricción de plataforma: el formato MLX solo funciona en Apple Silicon; no es portable a GPUs NVIDIA ni a CPUs x86 sin reconversión.
- El recuento de parámetros del repositorio no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El modelo original incluye avisos de sesgo, explicabilidad, privacidad y seguridad (bias.md, explainability.md, privacy.md, safety.md) que conviene revisar antes de un uso en producción.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/r44vTriple/Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit
- Modelo original de NVIDIA: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Modelo base de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- MLX: https://github.com/ml-explore/mlx
- oMLX: https://github.com/jundot/omlx
