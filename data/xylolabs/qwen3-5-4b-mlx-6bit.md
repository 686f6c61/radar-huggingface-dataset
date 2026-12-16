# Xylolabs/Qwen3.5-4B-MLX-6bit

## Resumen

Xylolabs/Qwen3.5-4B-MLX-6bit es una cuantizacion en formato MLX affine de 6 bits del modelo Qwen/Qwen3.5-4B, publicada por Xylolabs con el commit fijado `851bf6e806ef`. El objetivo es ofrecer los pesos del modelo base en un formato optimizado para Apple Silicon (via `mlx-lm`), reduciendo el peso a 3,577 GB (6,80 bits por peso) con una perdida de calidad medida y acotada frente al original en BF16.

El modelo base pertenece a la generacion Qwen3.5, con arquitectura hibrida que combina Gated Delta Networks (atencion lineal) y atencion con compuertas, con 4.000 millones de parametros, 32 capas y una longitud de contexto nativa de 262.144 tokens, extensible hasta 1.010.000. La cuantizacion emplea OBS/GPTQ (no simple round-to-nearest) sobre las proyecciones de atencion, recurrencia y MLP, manteniendo embeddings y LM head en 8 bits y las RMSNorms en BF16.

Su relevancia practica reside en que permite ejecutar un modelo de 4B con contexto de cientos de miles de tokens en hardware Apple Silicon con memoria unificada, manteniendo un 97,22 % de acuerdo top-1 con el modelo BF16 en WikiText-2, lo que lo hace viable para prototipado local, agentes y tareas de contexto largo sin depender de GPUs dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated Delta Networks (atencion lineal) + Gated Attention, con FFN; modelo causal con encoder de vision en el base |
| Parametros totales | 4B (segun model card del base) |
| Parametros activos | no disponible (no se indica MoE en la informacion proporcionada) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 |
| Tipos de cuantizacion | MLX affine 6-bit (grupo 64, OBS/GPTQ); embeddings y LM head en 8-bit affine; RMSNorms en BF16. Variantes disponibles: 8-bit, 6-bit, 4-bit, 3-bit |
| Idiomas soportados | 201 idiomas y dialectos (segun model card del base) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (`model.safetensors`), 3,577 GB, 6,80 bpw |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B presenta una arquitectura hibrida con 32 capas y dimension oculta de 2560. El layout se organiza en 8 bloques de la forma `3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)`. Las capas Gated DeltaNet emplean 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128; las capas Gated Attention usan 16 cabezas para Q y 4 para KV, con dimension de cabeza 256 y dimension de RoPE de 64. El FFN tiene dimension intermedia 9216, y el vocabulario (embeddings y LM head, atados) es de 248.320 tokens. El modelo incluye MTP (multi-token prediction) entrenado con multiples pasos.

El entrenamiento del base combina pre-entrenamiento y post-entrenamiento, con fusion temprana multimodal (vision-lenguaje) y RL escalado en entornos de millones de agentes, segun la model card de Qwen. La cuantizacion de Xylolabs se aplica sobre las proyecciones de atencion, recurrencia y MLP con OBS/GPTQ a 6 bits y grupo 64, dejando embeddings y LM head a 8 bits y las RMSNorms en BF16. La evaluacion reportada mide divergencia KL y acuerdo top-1 frente al BF16 con `step=1024`: WikiText-2 KL 0,002671 y top-1 97,22 %; held-out KL 0,002062 y top-1 97,76 %; answer check 6/7.

## Capacidades

- Generacion de texto y conversacion multi-turno en el modelo base.
- Razonamiento, codigo, matematicas y agentes, segun los benchmarks del base Qwen3.5.
- Comprension visual en el modelo base (encoder de vision con fusion temprana); no se confirma que la cuantizacion MLX preserve el encoder de vision.
- Soporte multilingue amplio: 201 idiomas y dialectos declarados en el base.
- Contexto largo nativo de 262.144 tokens, extensible hasta 1.010.000.
- MTP (multi-token prediction) entrenado en el base, orientado a decodificacion especulativa.
- Tool calling / function calling: no disponible de forma explicita en la informacion proporcionada (el base se describe con capacidades de agentes).
- Etiquetas think: la model card no las menciona para esta cuantizacion.

## Casos de uso

- Prototipado local en Mac: ejecutar el modelo con `mlx-lm` en Apple Silicon para pruebas de generacion de texto y conversacion sin GPU dedicada, aprovechando el peso de 3,577 GB y el formato MLX nativo.
- Analisis de documentos largos: procesar contratos, informes o codebases completos gracias al contexto nativo de 262.144 tokens, con la opcion de extender hasta 1.010.000 si la memoria lo permite.
- Asistentes de codigo en local: integracion en editores o scripts via `mlx_lm.generate` para autocompletado y explicacion de codigo, manteniendo el 97,22 % de acuerdo top-1 con el BF16.
- Agentes multi-paso en entornos de desarrollo: usar el modelo como planificador o ejecutor de subtareas con contexto largo, apoyandose en las capacidades de agentes del base.
- Evaluacion comparativa de cuantizaciones: emplear las variantes 8/6/4/3 bits de Xylolabs para medir el compromiso entre tamano (4,47 / 3,58 / 2,42 / 2,25 GB) y calidad (KL y top-1) en un pipeline propio.
- Atencion al cliente multilingue: desplegar en local para conversaciones en varios de los 201 idiomas soportados por el base, con contexto suficiente para historiales extensos.
- Generacion aumentada por recuperacion (RAG) en local: indexar corpus y pasar fragmentos largos al modelo sin truncar, gracias al contexto de 262.144 tokens.

## Benchmarks y rendimiento

Resultados de la cuantizacion frente al modelo base en BF16 (step=1024), segun la model card del autor:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,470 | 0,001834 | 97,71 | 0,000964 | 98,19 | no disponible |
| Xylolabs MLX 6-bit | 3,577 | 0,002671 | 97,22 | 0,002062 | 97,76 | 6/7 |
| Xylolabs MLX 4-bit | 2,416 | 0,036317 | 89,99 | 0,041188 | 90,05 | no disponible |
| Xylolabs MLX 3-bit | 2,248 | 0,095749 | 85,72 | 0,097673 | 85,25 | 6/7 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta cuantizacion concreta; la model card del base menciona graficas de benchmarks sin cifras textuales.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: aproximadamente 3,6 GB solo para pesos en 6 bits; con overhead de contexto y KV cache, el consumo real sera mayor y dependera de la longitud de contexto.
- Entorno objetivo: Apple Silicon (tags `mlx`, `apple-silicon`); la libreria `mlx-lm` requiere macOS con chip de la serie M.
- GPUs recomendadas: no aplica directamente; el formato MLX esta pensado para memoria unificada de Apple Silicon. Para GPUs NVIDIA/AMD habria que usar el modelo base en Transformers/vLLM/SGLang.
- Cabe en consumer hardware Apple Silicon: si, en equipos con al menos 8 GB de memoria unificada para contexto corto; 16 GB o mas recomendable para contexto largo.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), y en el base Qwen3.5-4B: Hugging Face Transformers, vLLM, SGLang, KTransformers.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-MLX-6bit | 4B | 262.144 (ext. 1.010.000) | MLX safetensors 6-bit (3,577 GB) | Apache 2.0 | Cuantizacion OBS/GPTQ; top-1 97,22 % vs BF16 |
| Xylolabs/Qwen3.5-4B-MLX-8bit | 4B | 262.144 (ext. 1.010.000) | MLX safetensors 8-bit (4,470 GB) | Apache 2.0 | Mayor fidelidad (top-1 97,71 %), mas peso |
| Xylolabs/Qwen3.5-4B-MLX-4bit | 4B | 262.144 (ext. 1.010.000) | MLX safetensors 4-bit (2,416 GB) | Apache 2.0 | Menor peso, caida notable (top-1 89,99 %) |
| Qwen/Qwen3.5-4B (base) | 4B | 262.144 (ext. 1.010.000) | Transformers BF16 | Apache 2.0 | Referencia de calidad; no optimizado para MLX |

## Limitaciones y advertencias

- La cuantizacion a 6 bits introduce una perdida medible: KL 0,002671 en WikiText-2 y 97,22 % de acuerdo top-1, inferior al 8-bit (97,71 %) pero muy superior al 4-bit (89,99 %).
- El answer check reportado es 6/7; existe al menos un caso de evaluacion fallido frente al BF16.
- El formato MLX solo es directamente utilizable en Apple Silicon con `mlx-lm`; no es portable a vLLM, TGI o llama.cpp sin reconversion.
- No se confirma si el encoder de vision del base se conserva en esta cuantizacion; las capacidades multimodales deben verificarse antes de usarlas en produccion.
- Los idiomas soportados (201) provienen de la model card del base; no hay evaluacion especifica por idioma para esta cuantizacion.
- Riesgo de alucinacion inherente a modelos de 4B; el contexto muy largo (hasta 1.010.000 tokens) puede degradar la atencion efectiva y aumentar el consumo de memoria.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-4B y de las dependencias de `mlx-lm`.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el; usar los 3,577 GB reportados para los pesos.

## Enlaces

- Hugging Face (cuantizacion 6-bit): https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Repositorio del metodo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Chat: https://chat.qwen.ai
