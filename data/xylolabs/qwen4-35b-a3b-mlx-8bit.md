# Xylolabs/Qwen4-35B-A3B-MLX-8bit

## Resumen

Qwen4-35B-A3B-MLX-8bit es una cuantización en 8 bits, en formato MLX, del modelo Qwen/Qwen4-35B-A3B, publicada por Xylolabs el 4 de diciembre de 2026 y actualizada el 28 de diciembre del mismo año. El repositorio contiene únicamente pesos de texto y está pensado para su ejecución con `mlx-lm` y `oMLX` sobre hardware Apple Silicon (memoria unificada), lo que permite usar el modelo en Mac Studio y otros equipos de Apple sin salir del ecosistema MLX.

El modelo base es un Qwen4 MoE (mezcla de expertos) de 35B de parámetros totales y 3B activos, según la nomenclatura A3B del ID. La arquitectura Qwen4 combina atención lineal con atención dispersa y una ventana de contexto nativa de 1.000.000 de tokens según la model card del modelo base, además de n-gram embeddings para mejorar la calidad sin incrementar el coste computacional. El paquete pesa 60,3 GB e incluye un drafter MTP (multi-token prediction) de 913 MB, que actúa como decodificador especulativo.

Es relevante ahora porque la cuantización en 8 bits mantiene una fidelidad muy alta respecto a la referencia BF16 (KL de 0,026875 en WikiText-2 y coincidencia top-1 del 93,37 %), lo que permite desplegar un modelo de la familia Qwen4 en hardware de consumo o de estación de trabajo con memoria unificada de 128-256 GB. La actualización del 20 de diciembre de 2026 añadió soporte del drafter MTP para `oMLX >= 0.8.6rc1`, con ganancias de velocidad en decodificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (atención lineal + atención dispersa, con n-gram embeddings), cuantizada a 8 bits en MLX |
| Parametros totales | 35B (según ID del modelo base, no verificado en este repo) |
| Parametros activos | ~3B (según ID A3B, no verificado) |
| Longitud de contexto | 128K en Mac Studio M5 Max (128 GB); 256K en Mac Studio M5 Ultra (256 GB). Contexto nativo del modelo base: 1.000.000 de tokens según la model card |
| Tipos de cuantizacion | 8-bit; el autor ofrece también variantes 6-bit, 4-bit y 3-bit en el mismo family |
| Idiomas soportados | no disponible (la model card del modelo base menciona datos de evaluación en coreano, código y prosa, pero no una lista oficial de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), más `model-mtp.safetensors` de 913 MB |
| Tamaño del repositorio | 60,3 GB |
| Librería de ejecución | mlx (requiere `mlx >= 0.32.5` y `mlx-lm` con soporte Qwen4, PR #2140) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con una arquitectura Qwen4 que combina atención lineal y atención dispersa (sparse attention) para reducir el coste del cache de atención en secuencias largas. La model card del modelo base indica que esta combinación permite una ventana nativa de 1.000.000 de tokens con un footprint de cache drásticamente menor, y que el uso de n-gram embeddings mejora la calidad sin sobrecoste de cómputo ni de memoria de acelerador. Se desconoce en la información disponible la distribución exacta de capas lineales frente a dispersas, el número de expertos totales y por token, y la dimensión del estado oculto.

Sobre el entrenamiento, la model card del modelo base menciona que emplea "las mismas técnicas de arquitectura y entrenamiento" que Qwen4-Max y que la serie está orientada a tareas agénticas de largo horizonte; también alude a que Qwen4 se desarrolló analizando flujos de trabajo reales de trabajo de conocimiento (knowledge work) y con avances sustanciales en programación visual. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La cuantización a 8 bits la realizó Xylolabs mediante conversión de pesos de texto a MLX y cuantización posterior, preservando los tensores MTP del checkpoint `e45bb9529f`.

## Capacidades

- Generación de texto conversacional e instructiva orientada a productividad y trabajo de conocimiento.
- Razonamiento de largo horizonte en tareas agénticas multi-paso, según la orientación de la serie Qwen4 y la model card del modelo base.
- Programación en general y programación visual en particular (la model card del modelo base destaca avances en "coding for visual").
- Soporte de contexto largo: la model card del modelo base declara 1.000.000 de tokens nativos; la versión MLX-8bit recomienda 128K en M5 Max y 256K en M5 Ultra.
- Decodificación especulativa mediante drafter MTP de 913 MB (`model-mtp.safetensors`), compatible con `oMLX >= 0.8.6rc1` activando `mtp_enabled = true`.
- Capacidades multilingües: no disponible como lista oficial; los benchmarks mencionan coreano, código y prosa.
- Tool calling, function calling y agente: no se detalla en la información disponible para este repo; la model card del modelo base menciona herramientas integradas en la API oficial de Qwen Cloud para el modelo `qwen4-35b-a3b`.

## Casos de uso

- Asistencia de programación local en Mac Studio: el modelo puede utilizarse como backend de un agente de código sobre `mlx-lm` u `oMLX` aprovechando la ventana de 128K (M5 Max) o 256K (M5 Ultra), lo que permite cargar repositorios completos y sesiones largas sin fragmentar el contexto.
- Automatización de tareas de trabajo de conocimiento de largo horizonte: la orientación de la serie Qwen4 hacia tareas agénticas prolongadas lo hace adecuado para pipelines de análisis de documentos, generación de informes y orquestación multi-paso ejecutados íntegramente en local, sin enviar datos a una API externa.
- Servidor de inferencia de texto en instalaciones con Mac Studio en red: `omlx serve --model-dir ./models` expone el modelo como servicio; con M5 Max de 128 GB se recomienda ventana de 128K y con M5 Ultra de 256 GB, 256K.
- Evaluación de cuantizaciones en investigación: la existencia de variantes 3, 4, 6 y 8 bits en el mismo repositorio familiar permite estudiar la degradación por KL frente a BF16 (KL 0,0269 en 8-bit frente a 0,1160 en 3-bit en WikiText-2).
- Generación y edición de código en entorno offline: el modelo puede usarse en portátiles o estaciones Apple sin conexión, reduciendo transferencias de código sensible a la red.
- Experimentos con decodificación especulativa: el drafter MTP incluido permite medir el efecto de la decodificación especulativa en latencia de tokens por segundo sobre MLX.
- Prototipado de agentes con contexto largo: la ventana declarada de 1M tokens en el modelo base, aunque reducida a 128K/256K en las recomendaciones de hardware, permite prototipar tareas que requieren memoria de sesión extensa.

## Benchmarks y rendimiento

Los únicos datos que aparecen en la información disponible son las métricas de fidelidad de cuantización medidas en `mlx-lm` frente a la referencia BF16 (KL divergence y coincidencia top-1 sobre WikiText-2 con 80 chunks, Chat con 40 chunks y Held-out con coreano/código/prosa con 40 chunks). No hay resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información proporcionada.

| Modelo / cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 60,26 GB | 0,026875 | 93,37 % | 0,012320 | 0,027814 | 94,05 % |
| Xylolabs MLX 6-bit | 47,09 GB | 0,029675 | 93,21 % | 0,015203 | 0,033112 | 93,65 % |
| Xylolabs MLX 4-bit | 35,73 GB | 0,053613 | 90,36 % | 0,031849 | 0,063852 | 91,72 % |
| Xylolabs MLX 3-bit | 28,67 GB | 0,116015 | 86,54 % | 0,066542 | 0,156930 | 86,83 % |

## Requisitos de hardware

- Memoria unificada de 128 GB o más: Mac Studio M5 Max, recomendado para ventana de 128K con el archivo de 60,3 GB.
- Memoria unificada de 256 GB: Mac Studio M5 Ultra, recomendado para ventana de 256K.
- El repositorio no está pensado para GPU NVIDIA: los pesos están en formato MLX, no GGUF ni safetensors estándar, por lo que no se ejecuta en vLLM, llama.cpp, Ollama ni TGI. La model card del modelo base sí indica compatibilidad de los pesos originales con Hugging Face Transformers, vLLM, SGLang y TokenSpeed, pero esta variante cuantizada en MLX no.
- Requisitos de software: `mlx >= 0.32.5` y `mlx-lm` con soporte Qwen4 (PR #2140), o bien `oMLX >= 0.8.6rc1` para habilitar el drafter MTP.
- Uso del drafter MTP: añade 913 MB al repositorio; se activa con `mtp_enabled = true`.
- Latencia y throughput: no se publican cifras de tokens por segundo en la información disponible. El autor menciona en el changelog que el 20 de diciembre de 2026 añadió el drafter MTP de 8 bits para `oMLX`, sin detallar el incremento de velocidad.
- No se ha publicado una tabla de requisitos de hardware para GPU de consumo (RTX 4090, RTX 5090, etc.) porque MLX está orientado a Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen4-35B-A3B-MLX-8bit | 35B totales, ~3B activos | 128K (M5 Max), 256K (M5 Ultra); 1M nativo en el base | Fidelidad frente a BF16: KL 0,026875 en WikiText-2, top-1 93,37 % | Apache 2.0 | Hugging Face, ejecutado en MLX / oMLX |
| Xylolabs Qwen4-35B-A3B-MLX-4bit | 35B totales, ~3B activos | Igual que la variante 8-bit | KL 0,053613 en WikiText-2, top-1 90,36 % | Apache 2.0 | Hugging Face |
| Xylolabs Qwen4-35B-A3B-MLX-3bit | 35B totales, ~3B activos | Igual que la variante 8-bit | KL 0,116015 en WikiText-2, top-1 86,54 % | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base, BF16) | 35B totales, ~3B activos | 1.000.000 de tokens (declarado) | Referencia BF16 usada para las métricas KL | Apache 2.0 (según la model card del base) | Hugging Face; compatible con Transformers, vLLM, SGLang, TokenSpeed |

No se han localizado en la información proporcionada comparativas con modelos de la competencia (como Llama o DeepSeek) de tamaño equivalente.

## Limitaciones y advertencias

- La cuantización en 8 bits introduce una pequeña degradación frente a BF16 (KL 0,026875 en WikiText-2, coincidencia top-1 del 93,37 %); no es equivalente a precisión completa.
- El modelo es solo de texto (text-only) en esta variante; no se anuncian capacidades de visión, audio o multilingüismo verificadas.
- La tabla de hardware del autor solo contempla Mac Studio M5 Max y M5 Ultra; no hay soporte anunciado para GPU NVIDIA, AMD ni GPUs de consumo. Es un repositorio específico de MLX.
- El tamaño de 60,3 GB y la necesidad de memoria unificada de 128-256 GB impiden su despliegue en portátiles Apple con 16, 24 o 32 GB de memoria unificada; para esos equipos el autor ofrece variantes 4-bit (35,7 GB) y 3-bit (28,7 GB).
- Requiere versiones recientes de `mlx` (`>= 0.32.5`) y de `mlx-lm` con soporte para Qwen4 (PR #2140), aún no fusionado en la información proporcionada; esto complica la reproducibilidad en entornos estables.
- El recuento de parámetros del repo no está verificado (el propio ID indica 35B totales y 3B activos, pero la ficha del repositorio no lo certifica).
- No se detallan sesgos conocidos, tasas de alucinación ni evaluación de seguridad en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero la model card del modelo base menciona una API de pago (`Qwen Cloud`) con herramientas integradas que no están disponibles en esta variante local.
- El soporte de tool calling y function calling en esta variante MLX no está documentado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-3bit
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen4-35b-a3b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- PR de soporte Qwen4 en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (API oficial): https://www.qwencloud.com
- Ficha de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Repositorio Xylolabs Inc. (assets y herramientas): https://github.com/XylolabsInc/tensix-bfp-gptq
