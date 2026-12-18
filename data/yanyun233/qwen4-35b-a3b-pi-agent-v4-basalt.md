# Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Basalt

## Resumen

Qwen4-35B-A3B Pi-Agent v4 (Basalt NVFP4) es un empaquetado optimizado en un único archivo `.basalt` del modelo base Qwen4-35B-A3B de Qwen, al que se le ha aplicado el LoRA Pi-Agent v3.0 de jamesarslan para reforzar capacidades de agente. Lo publica el usuario Yanyun233 y está pensado específicamente para GPUs NVIDIA Blackwell, donde el motor Basalt (jesdga95/basalt) ejecuta la inferencia con cuantización NVFP4 en los expertos enrutados del MoE.

El paquete integra además dos borradores especulativos (DFlash 2 y MTP), la torre de visión del modelo base intacta y una cuantización mixta: expertos en NVFP4, proyecciones densas y cabeza de salida en INT8, hyper-connections en FP8 y tabla PLE en IQ4_NL. Existen dos variantes: v4-Standard y v4.2-Uncensored, esta última con ediciones ortogonales para reducir rechazos.

Su relevancia radica en que permite ejecutar un modelo MoE de 35B parámetros totales en GPUs consumer Blackwell de 16 GB (como la RTX 5070 Ti) delegando parte de los pesos a RAM del sistema, con velocidades de decodificación cercanas a 290 tok/s en conversación y superiores a 660 tok/s en salidas estructuradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con hyper-connections, MTP y torre de visión |
| Parametros totales | 35B (según nomenclatura del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (A3B en la nomenclatura) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), INT8 (densas y lm_head), FP8 E4M3 (hyper-connections), IQ4_NL + Q8_0 (tabla PLE) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (single-file pack); también disponible en GGUF y MLX 4-bit en repos hermanos |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parámetros totales y 3B activos por token, lo que permite un coste de inferencia mucho menor que un modelo denso equivalente. Sobre él se ha aplicado el LoRA Pi-Agent v3.0 (revisión `08c9142`) de jamesarslan, que añade 310 objetivos LoRA orientados a comportamiento de agente. La variante v4.2-Uncensored añade ediciones ortogonales en FP32 de `yanauto v2 ×0.45` y `OS-Software Heretic-v3 ×1.00` para reducir rechazos.

El empaquetado Basalt aplica una cuantización mixta: los expertos enrutados se cuantizan a NVFP4 (E2M1 con escalas UE4M3 por cada 16 valores más cola FP32, selección de escala por mínimos cuadrados), las proyecciones densas y la cabeza de salida a INT8, las hyper-connections a FP8 E4M3 y la tabla PLE a IQ4_NL. Se incluyen dos borradores especulativos (DFlash 2 de RadixArk y MTP) dentro del mismo archivo, así como la torre de visión original del modelo base. No se han publicado en la información disponible el número exacto de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y matemáticas (capacidades heredadas del modelo base Qwen4-35B-A3B).
- Generación de código y soporte de tool calling / function calling (reforzado por el LoRA Pi-Agent).
- Comportamiento de agente y razonamiento multi-paso (Pi-Agent).
- Capacidades de visión mediante la torre `vision/mmproj` preservada del modelo base.
- Decodificación especulativa con DFlash 2 y MTP integrados, con tasas de aceptación de hasta el 95,6% en salidas estructuradas.
- Variante v4.2-Uncensored con reducción de rechazos (abliterated).
- No se ha confirmado soporte de audio en la información disponible.

## Casos de uso

- Atención al cliente automatizada en inglés y chino: el modelo gestiona conversaciones multi-turno con tool calling, y su modo de decodificación especulativa mantiene latencias bajas en producción.
- Generación de código en pipelines de CI/CD: el soporte de function calling y el LoRA Pi-Agent permiten integrarlo como agente que invoca herramientas de compilación o tests.
- Automatización de agentes en escritorio: el empaquetado Basalt está orientado a GPUs Blackwell consumer (RTX 50-series), lo que facilita desplegar agentes locales sin infraestructura de datacenter.
- Procesamiento de documentos con visión: la torre de visión intacta permite extraer información de capturas o PDFs renderizados.
- Generación de salidas JSON estructuradas a alta velocidad: los benchmarks muestran 672,5 tok/s con 95,6% de aceptación en el borrador DFlash 2 para tareas estructuradas.
- Investigación sobre alineación y refusal: la variante v4.2-Uncensored permite estudiar comportamientos sin filtros de rechazo en entornos controlados.
- Despliegue en Apple Silicon: existen variantes MLX 4-bit en repos hermanos para equipos Mac.

## Benchmarks y rendimiento

Benchmark comunitario en RTX 5070 Ti 16 GB + 128 GB DDR4 RAM, con `--kv int8 --ple-io ram`, 30,3–30,6 GiB cargados en RAM/VRAM, 19 s de carga:

| Workload | MTP Drafter | MTP Accept / Len | DFlash 2 Drafter | DFlash 2 Accept / Len |
|---|---:|---:|---:|---:|
| Prompt Prefill (`pp16384`, 16.676 tok) | 15.384 tok/s (wall 14.857) | — | 18.245 tok/s (wall 15.179) | — |
| Conversation (`tg conv`, 1.200 tok) | 288,7 tok/s | 67,8% (len 3,12) | 292,3 tok/s | 75,3% (len 3,41) |
| Structured / JSON (`tg struct`, 7.230 tok) | 661,9 tok/s | 94,6% (len 6,83) | 672,5 tok/s | 95,6% (len 6,82) |
| Long Prose (`tg prose`, ~1.200 tok) | 250,9 tok/s | 59,9% (len 1,72) | 224,9 tok/s | 61,1% (len 1,69) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El repositorio GitHub del autor menciona suites GGUF con KL divergence, BFCL v3, HumanEval+, GPQA-Diamond y ablaciones de rechazo, pero sin cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: el pack ocupa 32,02 GiB; en la RTX 5070 Ti de 16 GB se cargaron 30,3–30,6 GiB repartidos entre VRAM y RAM del sistema con `--ple-io ram`.
- GPU recomendadas: NVIDIA Blackwell (RTX 50-series). El benchmark comunitario se realizó en RTX 5070 Ti 16 GB.
- No cabe en GPUs consumer no-Blackwell con el motor Basalt (requiere NVFP4). Para otras plataformas existen packs GGUF (llama.cpp, Ollama, LM Studio) y MLX 4-bit para Apple Silicon.
- Opciones de despliegue: Basalt (`basalt serve`), llama.cpp / Ollama / LM Studio (vía GGUF), mlx-lm / OXIL (vía MLX 4-bit).
- Latencia y throughput: ver tabla de benchmarks; 19 s de carga, prefill de 18.245 tok/s con DFlash 2, decodificación de 292 tok/s en conversación y 672 tok/s en JSON.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B Pi-Agent v4 (Basalt) | 35B totales / 3B activos | no disponible | Apache 2.0 | HF (Basalt, GGUF, MLX) |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B | no disponible | Apache 2.0 | HF |
| Qwen4-35B-A3B Pi-Agent v4 Mixed GGUF | 35B / 3B | no disponible | Apache 2.0 | HF (GGUF IQ3_S, Q4_K_M, Q4_K_L, Q6_K) |
| Qwen4-35B-A3B Pi-Agent v4-Standard MLX 4-bit | 35B / 3B | no disponible | Apache 2.0 | HF (Apple Silicon) |

No se dispone de datos de benchmarks comparativos frente a modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés y chino; no hay confirmación de otros idiomas.
- Riesgo de alucinación inherente al modelo base; no se han publicado métricas de calibración.
- La variante v4.2-Uncensored reduce rechazos, lo que implica mayor riesgo de generar contenido no deseado en producción.
- Requiere GPU NVIDIA Blackwell para el formato `.basalt`; en otras plataformas hay que usar GGUF o MLX.
- La cuantización NVFP4/INT8 puede degradar ligeramente la calidad frente al BF16 original; no se han publicado métricas de KL divergence en la información disponible.
- Aunque la licencia es Apache 2.0, el LoRA Pi-Agent y los borradores DFlash 2 tienen sus propias condiciones que conviene revisar antes de uso comercial.
- El modelo se publicó en diciembre de 2026 y tiene 807 descargas y 0 likes; es un artefacto reciente con poca validación comunitaria.
- No se ha confirmado la longitud de contexto máxima del modelo base en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Basalt
- Colección HF: https://huggingface.co/collections/Yanyun233/qwen4-35b-a3b-pi-agent-v4-v42-6b20a95d15b6d7a0e23e18b7
- GGUF: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Mixed-GGUF
- MLX 4-bit Standard: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Standard-MLX-4bit
- MLX 4-bit Uncensored: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4.2-Uncensored-MLX-4bit
- GitHub (informe técnico y scripts): https://github.com/YanYunCY/qwen4-ultra-pi-agent
- Motor Basalt: https://github.com/jesdga95/basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA Pi-Agent: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA
- DFlash 2 Drafter: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Fuente Heretic: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
