# Xylolabs/Qwen3.5-27B-MLX-6bit

## Resumen
Xylolabs/Qwen3.5-27B-MLX-6bit es una cuantización en 6 bits del modelo Qwen3.5-27B en formato MLX, preparada por Xylolabs para su ejecución con mlx-lm y oMLX sobre Apple Silicon. Deriva del checkpoint base Qwen/Qwen3.5-27B (revisión 81a287ca484a) y aplica un esquema de cuantización mixta con claves de precisión diferenciadas: embeddings y proyecciones concretas en 8 bits y el resto del cuerpo lineal en 6 bits, con pesos de normalización y parámetros internos de Gated DeltaNet mantenidos en BF16 o FP32.

El modelo base es un transformer híbrido causal de 27.000 millones de parámetros que combina Gated DeltaNet (atención lineal recurrente) con atención clásica en un diseño de bloques 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)), y una ventana de contexto nativa de 262.144 tokens extensible hasta 1.010.000 tokens. Según la documentación del modelo original, integra además texto y visión mediante fusión temprana, soporta 201 idiomas y se entrenó con RL a gran escala.

Su relevancia práctica reside en el equilibrio entre pérdida de precisión y huella de memoria: con 22,998 GB de pesos cuantizados mantiene un 97,97 % de acuerdo top-1 frente a BF16 en WikiText-2, lo que permite ejecutar un modelo de 27B con contexto largo en equipos Apple Silicon con memoria unificada alta, sin necesidad de GPUs dedicadas. Además, incluye un drafter MTP en 8 bits (500 MB) para decodificación especulativa en oMLX.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido causal con Gated DeltaNet (atención lineal) y Gated Attention; encoder de visión en el modelo base |
| Parametros totales | 27B (modelo base); tamaño del repo: 23,0 GB |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens (según el modelo base) |
| Tipos de cuantizacion | 6 bits afín (group_size=64) en la mayor parte de capas lineales; 8 bits afín (group_size=64) en embeddings, LM head y proyecciones `linear_attn.{in_proj_a,in_proj_b}`; BF16/FP32 en pesos de normalización y parámetros de Gated DeltaNet; drafter MTP en 8 bits |
| Idiomas soportados | 201 idiomas y dialectos (según la model card del modelo base); no se detalla el reparto por idioma |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (mlx-lm); incluye `model-mtp.safetensors` para decodificación especulativa |

Otras especificaciones del modelo base recogidas en la documentación: dimensión oculta de 5120, embedding de tokens de 248.320 (con padding), 64 capas, FFN con dimensión intermedia de 17408, Gated DeltaNet con 48 cabezas lineales para V y 16 para QK (dimensión de cabeza 128), Gated Attention con 24 cabezas Q y 4 KV (dimensión de cabeza 256, RoPE de dimensión 64), y MTP entrenado en varios pasos.

## Arquitectura y entrenamiento
El bloque constructivo es un transformer híbrido que repite 16 veces la secuencia "3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)". Las capas de Gated DeltaNet actúan como atención lineal con estado recurrente, lo que reduce el coste de inferencia en contextos muy largos; las capas de atención clásica con 24 cabezas Q y 4 KV y RoPE de 64 dimensiones mantienen la capacidad de recuperación fina de información. El FFN tiene dimensión intermedia de 17408 y el vocabulario es de 248.320 entradas, coherente con el soporte de 201 idiomas. El modelo base incorpora además un encoder de visión entrenado con fusión temprana de tokens multimodales.

En cuanto al entrenamiento, la documentación del modelo base indica dos fases (preentrenamiento y postentrenamiento), RL escalado sobre entornos con millones de agentes y distribución de tareas progresivamente más compleja, además de MTP entrenado en varios pasos. No se publican el número de tokens de preentrenamiento, la composición exacta del dataset ni los detalles de RLHF/DPO en la información disponible. La cuantización de esta ficha se realizó sobre el checkpoint 81a287ca484a con un método de cuantización con compensación de error (OBS, según la model card) y una política de precisión mixta que preserva en 8 bits las capas más sensibles y en BF16/FP32 los parámetros no lineales o de escala.

## Capacidades
- Generación de texto y conversación multi-turno en 201 idiomas y dialectos, según la documentación del modelo base.
- Razonamiento y matemáticas, con modo de pensamiento activable mediante etiquetas think (no verificable en esta cuantización concreta).
- Generación de código y comprensión de repositorios, con capacidad de agentes y razonamiento en varios pasos.
- Soporte de tool calling y function calling en el modelo base (habitual en la familia Qwen3.5; no se detalla en la model card de esta cuantización).
- Visión: el modelo base integra un encoder de visión con fusión temprana; la cuantización MLX-6bit no documenta si preserva las capas del encoder de visión ni con qué precisión.
- Decodificación especulativa con drafter MTP en 8 bits, activable en oMLX ≥ 0.8.6rc1 mediante `mtp_enabled = true`.
- Contexto largo extremo (262.144 tokens nativos, hasta 1.010.000 tokens), útil para documentos extensos y agentes con historial prolongado.

## Casos de uso
- Ejecución local en Apple Silicon: con 22,998 GB de pesos, el modelo cabe en un Mac Studio o MacBook Pro con 48 GB o 64 GB de memoria unificada y permite trabajar con un 27B de calidad casi BF16 (top-1 del 97,97 % en WikiText-2) sin aceleradores dedicados.
- Asistente de código integrado en el IDE: el soporte de tool calling y el razonamiento multi-paso del modelo base permiten mantener un bucle de lectura de archivos, edición y ejecución de tests dentro de un flujo local con latencia de decodificación especulativa MTP.
- Documentación técnica y análisis de repositorios completos: la ventana de 262.144 tokens deja caber miles de líneas de código o manuales extensos en una sola pasada, evitando la pérdida de contexto que sufren modelos de 32K o 128K.
- Atención al cliente multilingüe: la cobertura de 201 idiomas permite atender consultas en distintos idiomas con un único despliegue, con la advertencia de que el modelo base puede alucinar datos operativos y debe anclarse a bases de conocimiento mediante RAG.
- Investigación y prototipado sin GPU: la cuantización 6 bits sobre mlx-lm permite experimentar con un 27B en entornos macOS, comparando variantes 4/6/8 bits con los datos KL publicados por el autor.
- Generación de contenido y resúmenes largos: redacción de informes y resúmenes de transcripciones o libros completos aprovechando el contexto extensible hasta 1.010.000 tokens, aunque en la práctica la memoria unificada disponible condiciona el máximo efectivo.
- Agentes autónomos con memoria persistente: el modo de razonamiento con etiquetas think y la decodificación especulativa favorecen bucles de herramienta largos, aunque conviene validar la calidad del tool calling tras la cuantización.

## Benchmarks y rendimiento
El autor publica métricas de fidelidad frente a BF16 medidas con mlx-lm en una NVIDIA H200, sobre WikiText-2, chat y texto reservado, además de una comprobación de respuestas de 7 preguntas:

| Modelo | Tamaño (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 22,998 | 0,003230 | 97,97 % | 0,001296 | 98,42 % | 0,001827 | 98,24 % | 7/7 |
| Xylolabs MLX 8-bit | 29,080 | 0,002319 | 98,41 % | 0,000775 | 98,69 % | 0,000902 | 98,64 % | 7/7 |
| Xylolabs MLX 4-bit | 15,995 | 0,017967 | 93,84 % | 0,013345 | 95,18 % | 0,019931 | 94,05 % | 7/7 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta cuantización ni cifras numéricas de rendimiento del modelo base en la ficha consultada; la model card del modelo original remite a una imagen comparativa y a su blog.

## Requisitos de hardware
- VRAM/memoria para inferencia: los pesos en 6 bits ocupan 22,998 GB; hay que añadir la caché KV y los buffers de activación. En contextos de 32K el sobrecoste es moderado, pero en contextos de cientos de miles de tokens puede ser dominante.
- Encaje en Apple Silicon: viable en Mac Studio con 48 GB o 64 GB de memoria unificada; en 32 GB el margen con contexto largo es insuficiente, salvo contextos cortos.
- GPUs dedicadas: la cuantización MLX está pensada para Apple Silicon y Metal; el autor reporta mediciones de precisión en una NVIDIA H200 con mlx-lm, pero el despliegue productivo habitual es en Mac. Para GPUs NVIDIA conviene usar el checkpoint original Qwen3.5-27B con vLLM o SGLang.
- Opciones de despliegue: `mlx_lm.generate --model Xylolabs/Qwen3.5-27B-MLX-6bit`, oMLX ≥ 0.8.6rc1 con `mtp_enabled = true` para decodificación especulativa, y descarga previa con `hf download`. No es un formato GGUF, por lo que no es directamente compatible con llama.cpp ni Ollama.
- Latencia y throughput: no disponible; el autor no publica cifras de tokens por segundo. La decodificación especulativa MTP debería mejorar la latencia frente a la decodificación estándar, pero no hay números verificables.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Formato / runtime | Licencia | Tamaño en disco |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-27B-MLX-6bit | 27B | 262.144 nativos (hasta 1.010.000) | MLX safetensors, mlx-lm/oMLX | Apache 2.0 | 22,998 GB |
| Xylolabs/Qwen3.5-27B-MLX-8bit | 27B | 262.144 nativos (hasta 1.010.000) | MLX safetensors | Apache 2.0 | 29,080 GB |
| Xylolabs/Qwen3.5-27B-MLX-4bit | 27B | 262.144 nativos (hasta 1.010.000) | MLX safetensors | Apache 2.0 | 15,995 GB |
| Qwen/Qwen3.5-27B (BF16) | 27B | 262.144 nativos (hasta 1.010.000) | Transformers, vLLM, SGLang, KTransformers | Apache 2.0 | no disponible en la ficha |

La elección entre 4, 6 y 8 bits es un compromiso cuantificable: la versión 6 bits conserva un 97,97 % de top-1 frente a BF16 en WikiText-2 con un 21 % menos de tamaño que la 8 bits, mientras que la 4 bits cae hasta el 93,84 % de top-1 y multiplica por más de cinco la divergencia KL en WikiText-2. No se dispone de comparaciones con modelos de otras familias (Llama, Mistral, DeepSeek) en la información proporcionada.

## Limitaciones y advertencias
- La cuantización degrada la precisión respecto a BF16: pérdida de 0,003230 de KL en WikiText-2 y un acuerdo del 97,97 % de top-1, lo que deja un 2,03 % de tokens cuya predicción top-1 difiere del modelo original. En tareas de código y matemáticas esto puede traducirse en errores sutiles.
- La model card no indica si las capas del encoder de visión se conservan y a qué precisión; no debe asumirse que las capacidades de visión del modelo base funcionan en esta cuantización.
- El auge de contextos muy largos (hasta 1.010.000 tokens) es teórico en la práctica: la memoria unificada necesaria para la caché KV y las activaciones puede exceder la de un equipo de 48 GB, y no hay métricas de degradación de atención más allá de la ventana nativa.
- Riesgo de alucinación inherente a un LLM de 27B; el modo de razonamiento con etiquetas think no elimina este riesgo y no está verificado en esta cuantización concreta.
- Sesgos conocidos por idioma y dominio: aunque el modelo base declara 201 idiomas, no se publica la calidad por idioma; el rendimiento en castellano y en lenguas de recursos limitados puede variar.
- Licencia Apache 2.0, sin restricciones específicas de uso comercial, pero el usuario debe cumplir los términos del modelo base y verificar las obligaciones de atribución razonables.
- Uso productivo: el formato MLX está orientado a Apple Silicon; no hay paridad verificada con el rendimiento en GPUs NVIDIA, y las pruebas de precisión se realizaron en una H200 con mlx-lm, un entorno atípico que el usuario debe replicar si su objetivo es producción.
- El repositorio no documenta cifras de latencia ni throughput; no se debe asumir rendimiento en tiempo real sin medirlo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Cuantización 8 bits: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-8bit
- Cuantización 4 bits: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-4bit
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Chat de Qwen: https://chat.qwen.ai
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-6bit/blob/main/BENCHMARKS.md (referenciado en la model card)
