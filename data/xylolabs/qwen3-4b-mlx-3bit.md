# Xylolabs/Qwen3-4B-MLX-3bit

## Resumen

Qwen3-4B-MLX-3bit es una cuantización en formato MLX affine de 3 bits del modelo Qwen/Qwen3-4B, publicada por Xylolabs para entornos con Apple Silicon y memoria limitada. El modelo base es un transformer causal denso de 4.000 millones de parámetros (3.600 millones sin contar los embeddings), desarrollado por el equipo Qwen de Alibaba, con 36 capas, atención GQA (32 cabezas de consulta y 8 de clave/valor) y una ventana de contexto nativa de 32.768 tokens ampliable a 131.072 mediante YaRN.

La cuantización emplea OBS/GPTQ con un mapa de precisión mixto: proyecciones MLP en 3 bits affine con grupo de 64, capas de atención y capas tempranas/tardías sensibles en 4/3 bits mixtos, embeddings y LM head en 6 bits, y RMSNorms en BF16. El resultado pesa 2,039 GB (4,05 bits por peso), frente a los 4,274 GB de la variante de 8 bits del mismo autor.

Es relevante porque permite ejecutar un modelo de la familia Qwen3 con razonamiento, tool calling y soporte multilingüe en Macs con poca memoria unificada, a costa de una degradación medible frente al BF16 original: KL de 0,157 en WikiText-2 y 84,89 % de acuerdo top-1, frente a 0,060 y 89,18 % de la variante de 4 bits.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), atención GQA con 32 cabezas Q y 8 KV, 36 capas, RMSNorm |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | MLX affine 3 bits con mapa mixto: MLP 3-bit grupo 64, atención y capas sensibles 4/3-bit grupo 64, embeddings y LM head 6-bit grupo 64, RMSNorm en BF16; cuantización OBS/GPTQ |
| Idiomas soportados | Más de 100 idiomas y dialectos según la model card del modelo base; no se detalla la lista ni si la cuantización los afecta de forma diferencial (dato no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX affine), 2,039 GB, 4,05 bits por peso |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B es un transformer causal denso con 36 capas, normalización RMSNorm y atención con query/key-value grouping (32 cabezas de consulta, 8 de clave-valor), pensado para equilibrar calidad y eficiencia en inferencia. La versión de Xylolabs no reentrena pesos: aplica una cuantización post-entrenamiento con OBS/GPTQ y cuantización affine por grupos de 64, manteniendo los embeddings y el LM head en 6 bits y las RMSNorm en BF16 para limitar la pérdida de precisión en las capas más sensibles. Los pesos proceden de un commit fijado del repositorio original (`1cfa9a720891`).

El entrenamiento del modelo base, según su model card, incluye fases de preentrenamiento y post-entrenamiento, con soporte de cambio entre modo thinking y modo no-thinking dentro del mismo modelo. La model card del modelo base no detalla el número de tokens de entrenamiento, la composición del dataset ni los métodos concretos de alineación (RLHF/DPO) en la información disponible; esos datos figuran como no disponibles. La cuantización específica de Xylolabs se evaluó con divergencia KL y acuerdo top-1 frente al BF16 con `step=1024`.

## Capacidades

- Generación de texto y diálogo conversacional multi-turno.
- Razonamiento complejo en modo thinking y respuestas directas en modo no-thinking, conmutables en un mismo modelo.
- Generación de código y resolución de problemas matemáticos, con mejoras declaradas frente a QwQ y Qwen2.5 instruct.
- Tool calling y function calling en ambos modos, con soporte para flujos de agentes y razonamiento multi-paso.
- Soporte multilingüe de más de 100 idiomas y dialectos, con instrucciones y traducción.
- Escritura creativa, role-playing y seguimiento de instrucciones.
- No incluye visión, audio ni otras modalidades: el pipeline es solo text-generation.
- Nota de la model card del modelo base: en caso de repeticiones infinitas, usar `presence_penalty` de 1,5.

## Casos de uso

- Asistente local en Mac con memoria unificada limitada: con 2,039 GB de pesos, el modelo cabe en equipos Apple Silicon de 8 GB o 16 GB junto con el sistema y el contexto, y permite conversaciones multi-turno con hasta 32.768 tokens de contexto sin GPU dedicada.
- Atención al cliente automatizada: el contexto de 32.768 tokens permite mantener historiales largos de conversación y documentación de soporte, y el formato MLX reduce el coste de memoria por instancia en despliegues de escritorio.
- Generación de código en local: soporta tool calling y puede integrarse en editores o scripts de automatización en un portátil Apple para autocompletado, refactorización y generación de tests sin enviar código a la nube.
- Agentes y automatización de tareas: el modelo base está diseñado para razonamiento multi-paso e integración con herramientas externas; la versión 3 bits es adecuada para prototipos de agentes en entornos de desarrollo con recursos restringidos.
- Procesamiento de documentos y resumen en local: la ventana de contexto ampliable a 131.072 tokens con YaRN permite resumir contratos, informes o transcripciones largas en un portátil, asumiendo la penalización de precisión de la cuantización.
- Traducción y asistencia multilingüe en dispositivo: el soporte de más de 100 idiomas del modelo base permite construir herramientas de traducción y redacción que funcionan sin conexión en Apple Silicon.
- Evaluación comparativa de cuantizaciones: con métricas de KL y acuerdo top-1 publicadas junto a las variantes de 4, 6 y 8 bits, sirve para medir el compromiso memoria/calidad antes de elegir formato en producción.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización frente a `Qwen/Qwen3-4B` BF16 (step=1024), no benchmarks de tarea (MMLU, HumanEval, GSM8K no están disponibles en la información proporcionada).

| Cuantización | Tamaño (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,274 | 0,001937 | 97,88 | 0,001736 | 97,89 | no disponible |
| Xylolabs MLX 6-bit | 3,366 | 0,004043 | 97,16 | 0,003486 | 97,42 | 6/7 |
| Xylolabs MLX 4-bit | 2,318 | 0,060429 | 89,18 | 0,067858 | 88,93 | no disponible |
| Xylolabs MLX 3-bit | 2,039 | 0,157093 | 84,89 | 0,138248 | 85,34 | 6/7 |

El salto de calidad entre 4 y 3 bits es notable: el KL pasa de 0,060 a 0,157 y el acuerdo top-1 cae de 89,18 % a 84,89 %, a cambio de ahorrar solo unos 0,28 GB.

## Requisitos de hardware

- VRAM/memoria unificada para inferencia: el repositorio ocupa 2,1 GB y los pesos 2,039 GB; el pico real depende del contexto y de los búferes de MLX. Una estimación razonable es partir de 3-4 GB de memoria unificada para contextos moderados, aunque el autor no publica cifras de pico (no disponible).
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante la librería MLX; no está pensado para GPUs NVIDIA.
- Cabe en consumer GPU equivalente: en Apple Silicon de 8 GB de memoria unificada como mínimo recomendado por el tamaño de pesos, con margen escaso; 16 GB resulta cómodo para contextos largos.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate` y API de Python); no se indican recetas para vLLM, llama.cpp, Ollama ni TGI porque el formato es específico de MLX.
- Latencia y throughput: no disponibles en la información proporcionada.
- La model card remite a una guía de ejecución en modelzoo.xylolabs.com para el despliegue.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato/cuantización | Licencia | Situación frente a esta ficha |
|---|---|---|---|---|---|
| Qwen/Qwen3-4B (BF16) | 4,0B (3,6B sin embeddings) | 32.768 (131.072 con YaRN) | Safetensors BF16 | Apache 2.0 | Referencia de calidad; requiere mucha más memoria y no está optimizado para MLX |
| Xylolabs/Qwen3-4B-MLX-4bit | 4,0B | 32.768 (131.072 con YaRN) | MLX 4 bits, 2,318 GB | Apache 2.0 | Mejor calidad (top-1 89,18 % frente a 84,89 %) por 0,28 GB más; preferible salvo restricción estricta de memoria |
| Xylolabs/Qwen3-4B-MLX-6bit | 4,0B | 32.768 (131.072 con YaRN) | MLX 6 bits, 3,366 GB | Apache 2.0 | Calidad casi equivalente a BF16 (top-1 97,16 %) si hay memoria suficiente |
| Xylolabs/Qwen3-4B-MLX-8bit | 4,0B | 32.768 (131.072 con YaRN) | MLX 8 bits, 4,274 GB | Apache 2.0 | Máxima fidelidad de la familia (top-1 97,88 %), mayor huella de memoria |

No se dispone de datos de benchmarks de tarea para comparar el rendimiento funcional frente a modelos de otros autores (p. ej., Llama 3.2 3B o Gemma 3 4B); esos datos figura indicados como no disponibles.

## Limitaciones y advertencias

- Pérdida de precisión apreciable: el acuerdo top-1 con BF16 es del 84,89 % en WikiText-2 y 85,34 % en held-out, con KL de 0,157; es la variante menos fiel de la familia publicada por Xylolabs y el propio autor la etiqueta para uso con memoria limitada.
- Riesgo de alucinación incrementado respecto al modelo base por la cuantización agresiva de las proyecciones MLP en 3 bits.
- La cuantización puede degradar de forma desigual el modo thinking, el tool calling y los idiomas menos representados; no hay evaluación específica publicada (no disponible).
- El modelo base puede entrar en bucles de repetición; la model card recomienda `presence_penalty` de 1,5.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar el cumplimiento de las condiciones de atribución y del modelo base.
- Formato exclusivo de MLX: no es portable directamente a vLLM, llama.cpp ni Ollama sin reconversión; requiere macOS con Apple Silicon.
- No hay información publicada sobre sesgos ni sobre evaluación de seguridad de esta cuantización concreta.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos o VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-8bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-6bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-4bit
- Guía de ejecución en el Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3-4b-mlx-3bit/
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- BENCHMARKS.md: incluido en el repositorio del modelo (no se enlaza URL directa en la información disponible)
- Artículos referenciados en las etiquetas: arXiv 2309.00071 (https://arxiv.org/abs/2309.00071) y arXiv 2505.09388 (https://arxiv.org/abs/2505.09388)
