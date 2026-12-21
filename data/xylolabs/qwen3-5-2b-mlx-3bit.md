# Xylolabs/Qwen3.5-2B-MLX-3bit

## Resumen

Qwen3.5-2B-MLX-3bit es una cuantizacion de 3 bits en formato MLX affine del modelo Qwen3.5-2B de Alibaba Qwen, publicada por Xylolabs para ejecucion en Apple Silicon con memoria limitada. El repositorio ocupa 0,897 GB (3,49 bits por peso) y se ha generado mediante cuantizacion OBS/GPTQ, con un mapa de precision mixta que mantiene embeddings y LM head en 6 bits y las proyecciones MLP en 3 bits.

El modelo base Qwen3.5-2B es un modelo causal de 2.000 millones de parametros con arquitectura hibrida que combina Gated DeltaNet (atencion lineal) y atencion con compuerta, con 24 capas y dimension oculta de 2048. Segun la model card upstream, la familia Qwen3.5 incorpora fusion temprana de vision y lenguaje, soporte para 201 idiomas y dialectos, y entrenamiento con RL a gran escala.

Su relevancia practica radica en que permite ejecutar un modelo de 2B con capacidades de razonamiento, codigo y agentes en equipos Apple Silicon con poca memoria unificada, a cambio de una perdida de fidelidad notable frente al BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) + Gated Attention, con FFN en cada bloque |
| Parametros totales | 2B (modelo base); reparto exacto de la cuantizacion no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 3-bit (3,49 bpw), mapa de precision mixta: atencion y capas sensibles en 4/3 bits, MLP en 3 bits, embeddings y LM head en 6 bits, RMSNorm en BF16; group size 64 |
| Idiomas soportados | 201 idiomas y dialectos segun la model card de Qwen3.5 (sin desglose especifico para esta cuantizacion) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (`model.safetensors`) |

## Arquitectura y entrenamiento

El modelo base emplea un diseno hibrido: 6 bloques compuestos por 3 sub-bloques de Gated DeltaNet seguidos de FFN y 1 sub-bloque de Gated Attention seguido de FFN. La Gated DeltaNet usa 16 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128; la Gated Attention usa 8 cabezas para Q y 2 para KV con dimension de cabeza 256 y RoPE de dimension 64. El vocabulario esta acolchado a 248.320 tokens y la dimension oculta es 2048.

El entrenamiento del modelo base incluye preentrenamiento y postentrenamiento con fusion temprana de tokens multimodales, y RL escalado sobre entornos multiagente, segun la model card upstream. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. Esta version concreta no se ha reentrenado: es una cuantizacion post-entrenamiento con OBS/GPTQ sobre el commit `15852e8c1636` de Qwen/Qwen3.5-2B.

## Capacidades

- Generacion de texto conversacional y modelo causal de lenguaje.
- Razonamiento, codigo y matematicas, segun las capacidades declaradas de la familia Qwen3.5.
- Capacidades de vision y lenguaje unificado en el modelo base (fusion temprana multimodal); no se confirma que la cuantizacion MLX conserve el codificador de vision.
- Soporte de agentes y razonamiento multi-paso, heredado del modelo base.
- Cobertura multilingue amplia (201 idiomas y dialectos declarados en la model card upstream).
- Decodificacion especulativa MTP disponible en oMLX >= 0.8.6rc1 mediante `mtp_enabled = true`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado local en Mac con poca memoria unificada: el modelo ocupa 0,897 GB, por lo que cabe en equipos Apple Silicon de 8 GB o menos y permite iterar sobre prompts sin depender de la nube.
- Clasificacion y etiquetado de texto en pipelines de datos: util para tareas de moderacion, categorizacion o extraccion de entidades donde no se necesita maxima fidelidad y prima el coste cero de inferencia.
- Asistente conversacional offline: integrable con `mlx_lm` para demos y aplicaciones de escritorio en macOS sin conexion.
- Generacion de codigo asistida en entornos de desarrollo locales: el modelo base declara capacidades de codigo y agentes; la cuantizacion de 3 bits es adecuada para autocompletado y borradores, no para codigo critico.
- Base para fine-tuning ligero o experimentacion academica: al estar bajo Apache 2.0 y pesar menos de 1 GB, es facil de versionar, distribuir y adaptar.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye metricas KL y top-1 frente a BF16 en tres datasets, lo que lo convierte en un caso de estudio reproducible para investigacion en compresion de modelos.
- Servicio de inferencia en oMLX con decodificacion especulativa MTP: permite aumentar el throughput en Apple Silicon activando `mtp_enabled`.

## Benchmarks y rendimiento

Metricas de fidelidad frente a Qwen/Qwen3.5-2B BF16 (`step=1024`), publicadas por el autor:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Xylolabs MLX 8-bit | 2,073 | 0,000400 | 98,77 | 0,000457 | 98,88 | 0,000563 | 98,22 | 5/7 |
| Xylolabs MLX 6-bit | 1,602 | 0,003406 | 95,65 | 0,003778 | 96,65 | 0,004244 | 95,57 | 6/7 |
| Xylolabs MLX 4-bit | 1,151 | 0,044418 | 87,91 | 0,044917 | 88,22 | 0,056776 | 86,12 | 6/7 |
| Xylolabs MLX 3-bit | 0,897 | 0,202989 | 75,69 | 0,234034 | 75,14 | 0,286883 | 69,39 | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo pesa 0,897 GB en disco; en ejecucion hay que sumar el overhead de MLX y la cache KV, por lo que se recomienda al menos 2-3 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra); el formato MLX no esta pensado para GPUs NVIDIA.
- Cabe en consumer GPU: si, en cualquier Mac con 8 GB o mas de memoria unificada; en NVIDIA no aplica sin conversion previa a otro formato.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), oMLX >= 0.8.6rc1 con `omlx serve` y decodificacion especulativa MTP; vLLM, llama.cpp, Ollama y TGI no soportan directamente pesos MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
| --- | --- | --- | --- | --- | --- |
| Xylolabs/Qwen3.5-2B-MLX-3bit | 2B (base) | no disponible | MLX safetensors 3-bit | Apache 2.0 | 0,897 GB, top-1 75,69 % en WikiText-2 |
| Xylolabs/Qwen3.5-2B-MLX-4bit | 2B (base) | no disponible | MLX safetensors 4-bit | Apache 2.0 | 1,151 GB, top-1 87,91 % en WikiText-2 |
| Xylolabs/Qwen3.5-2B-MLX-6bit | 2B (base) | no disponible | MLX safetensors 6-bit | Apache 2.0 | 1,602 GB, top-1 95,65 % en WikiText-2 |
| Xylolabs/Qwen3.5-2B-MLX-8bit | 2B (base) | no disponible | MLX safetensors 8-bit | Apache 2.0 | 2,073 GB, top-1 98,77 % en WikiText-2 |
| Qwen/Qwen3.5-2B (BF16) | 2B | no disponible | safetensors BF16 | Apache 2.0 | Referencia de fidelidad; no ejecutable en MLX sin conversion |

## Limitaciones y advertencias

- Perdida de fidelidad significativa: con 3,49 bpw la concordancia top-1 cae al 75,69 % en WikiText-2 y al 69,39 % en el conjunto held-out, con KL de 0,203-0,287 frente al BF16.
- El propio autor la etiqueta como opcion "below 4.5 bits per weight: for memory-limited use", es decir, para escenarios con restriccion severa de memoria, no para maxima calidad.
- Riesgo de alucinacion incrementado respecto al modelo base por la cuantizacion agresiva de las proyecciones MLP.
- El modelo base esta declarado para prototipado, fine-tuning especifico y fines de investigacion o desarrollo, no como modelo de produccion de alta exigencia.
- Longitud de contexto no documentada en la informacion disponible; no asumir ventanas largas sin verificar la configuracion del modelo base.
- Compatibilidad limitada a Apple Silicon y al ecosistema MLX; no es directamente desplegable en vLLM, TGI, llama.cpp u Ollama.
- No se confirma que el codificador de vision del modelo base se conserve tras la cuantizacion MLX.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del modelo base Qwen/Qwen3.5-2B por si anaden condiciones adicionales.
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los del modelo base y los de su corpus de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-4bit
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Repositorio de utilidades Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Chat: https://chat.qwen.ai
