# zooai/zen6-nano-mlx

## Resumen

Zen 6 Nano 0.8B es un modelo de lenguaje denso multimodal de 0,8B parámetros desarrollado por Hanzo AI, Inc. y distribuido a través de Zoo Labs Foundation; esta ficha concreta (`zooai/zen6-nano-mlx`) es una edición fina de la versión canónica `zenlm/zen6-nano-mlx` para redes de investigación federadas. El modelo está cuantizado en formato MLX affine de 8 bits (`group_size=64`) desde el checkpoint original en BF16, con un peso en disco de 1,28 GB en un único archivo `.safetensors`. Su propuesta principal es la inferencia local en Apple Silicon con un contexto máximo de 262.144 tokens, algo poco habitual en modelos de menos de 1.000 millones de parámetros.

La arquitectura es un transformer híbrido con Gated DeltaNet, de 24 capas y dimensión oculta 1.024, que cubre texto y visión pese a su tamaño reducido. El modelo se distribuye con licencia Apache 2.0 y soporta inglés, chino y contenido multilingüe. Es relevante para desarrolladores que buscan un modelo compacto, de contexto muy largo y ejecutable en un portátil con chip Apple, orientado a prototipado de flujos agénticos y análisis de documentos largos sin depender de la nube.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zen 6 Nano 0.8B Multimodal Hybrid Gated DeltaNet Transformer, 24 capas, dimensión oculta 1024 |
| Parametros totales | 0,8B (denso) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | MLX affine 8 bits, `group_size=64` |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, un archivo de 1,28 GB) |
| Tamano del repositorio | 1,3 GB |
| Modelo base | zenlm/zen6-nano-mlx (relación: finetune) |

## Arquitectura y entrenamiento

El modelo es un transformer denso híbrido con capas de Gated DeltaNet, una variante de atención lineal que combina estado recurrente y mecanismos de compuerta para escapar del coste cuadrático de la atención clásica. Esta elección permite sostener una ventana de 262.144 tokens en un modelo de 24 capas sin que el coste de memoria y cómputo se dispare para cada token generado. La dimensión oculta es 1.024, con 0,8B parámetros densos, y la cabecera es multimodal, cubriendo texto y visión.

No se ha publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o similares. El checkpoint original se distribuye en BF16 y esta versión de `zooai` es un finetune cuantizado en MLX a 8 bits con tamaño de grupo 64, orientado a inferencia en Apple Silicon. La model card no detalla innovaciones adicionales como decodificación especulativa o modos de razonamiento extendido.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y chino, con soporte multilingüe adicional.
- Razonamiento sobre contextos muy largos, hasta 262.144 tokens gracias a la arquitectura híbrida con Gated DeltaNet.
- Procesamiento multimodal: texto y visión (cabecera multimodal declarada en la model card).
- Inferencia local en dispositivos Apple Silicon mediante la librería MLX.
- Ejecución con `mlx-lm` y con `hanzo-engine` como servidor.
- Capacidades de tool calling, function calling y agentes multi-paso: no disponibles en la información proporcionada.
- Modo «thinking» explícito: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos largos en local: con 262.144 tokens de contexto, el modelo puede ingerir contratos, informes o expedientes completos en un portátil Apple Silicon, sin subir datos a la nube y sin partir el texto en trozos.
- Prototipado de asistentes conversacionales en inglés y chino: el soporte bilingüe principal (en, zh) y el tamaño de 1,28 GB permiten iterar sobre prompts y flujos de conversación en un Mac sin infraestructura externa.
- Investigación y experimentación en redes federadas: al ser una edición Zoo Labs Foundation pensada para evolución federada en `zoo.network`, encaja en entornos de investigación abierta donde se requieren pesos reproducibles y verificables (con `SHA256SUMS`).
- Enriquecimiento de pipelines locales con visión: la cabecera multimodal permite describir imágenes, extraer texto de capturas o resumir diagramas en flujos de escritorio sin recurrir a APIs remotas.
- Resumen y extracción de información sobre historiales extensos: chat logs, transcripciones o bases de conocimiento estructuradas que superan ampliamente las ventanas típicas de modelos de <1B parámetros.
- Evaluación rápida de la familia Zen 6: como checkpoint oficial de 0,8B, sirve de punto de entrada para medir calidad, latencia y consumo antes de escalar a variantes mayores de Zen 6.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/peso en disco: 1,28 GB en cuantización MLX 8-bit (`group_size=64`); en el modelo base BF16 (no es este repo) el peso sería del orden de 1,6 GB, cifra no publicada pero coherente con 0,8B parámetros en 16 bits.
- GPU recomendadas: Apple Silicon (serie M1/M2/M3/M4 y variantes Pro/Max) es el objetivo principal, dado que el formato es MLX. Para aceleración NVIDIA o AMD habría que reconvertir a otro formato (no disponible en este repo).
- Compatibilidad con GPU de consumo: cabe con holgura en un Mac con 8 GB de memoria unificada y, en términos de peso, en una RTX 3060 o superior. Sin embargo, el checkpoint es MLX y no se puede usar directamente en GPUs NVIDIA sin conversión.
- Despliegue: `mlx-lm` (`mlx_lm.generate`) y `hanzo-engine` (`hanzo-engine serve`). Para vLLM, llama.cpp, Ollama o TGI sería necesaria una conversión de pesos no incluida en este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada; el contexto máximo de 262.144 tokens no implica que se alcance a velocidad práctica en todos los chips, algo a medir por el usuario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Formato |
|---|---|---|---|---|---|
| Zen 6 Nano 0.8B (este repo) | 0,8B denso | 262.144 | Transformer híbrido Gated DeltaNet, multimodal | Apache 2.0 | MLX 8-bit safetensors |
| zenlm/zen6-nano-mlx (base) | 0,8B denso | 262.144 | Zen 6 Nano 0.8B, multimodal | Apache 2.0 | BF16 MLX |
| Qwen3-0.6B (referencia pública de tamaño similar) | ~0,6B denso | 32.768 | Transformer clásico | Apache 2.0 | safetensors / GGUF |
| Gemma 3 1B (referencia pública de tamaño similar) | ~1B denso | 32.768 | Transformer clásico | licencia propia con términos de uso | safetensors / GGUF |

La información proporcionada solo detalla el modelo base y el propio repo; el resto de comparativas son referencias de categoría por tamaño, sin que se hayan verificado en esta ficha mediciones comparativas o disponibilidad actual de los modelos citados.

## Limitaciones y advertencias

- El tamaño de 0,8B parámetros implica una capacidad de razonamiento limitada y una tendencia mayor a la alucinación que modelos de decenas de miles de millones de parámetros, especialemtne en tareas matemáticas o de razonamiento encadenado.
- Sesgos conocidos: no se ha documentado una evaluación de sesgos en la model card; se recomienda testear específicamente en inglés y chino, idiomas principales.
- Idiomas: la card declara en, zh y multilingual, pero no detalla el nivel de calidad por idioma. El español no figura como idioma específicamente soportado.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución, pero obliga a conservar el aviso de copyright y el fichero NOTICE con atribuciones.
- Formato MLX: este checkpoint no es directamente ejecutable en GPU NVIDIA ni en vLLM/llama.cpp/Ollama sin conversión a otro formato, lo que limita su portabilidad fuera del ecosistema Apple.
- El contexto de 262.144 tokens es el máximo declarado; el rendimiento efectivo en contexto largo puede degradarse y no hay benchmarks publicados que lo validen.
- El recuento de parámetros en la página de Hugging Face se indica como no verificado. No conviene inferir VRAM ni tamaño efectivo a partir de ese campo.
- Es un finetune sobre `zenlm/zen6-nano-mlx`; conviene contrastar calidad frente al checkpoint base antes de sustituirlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zooai/zen6-nano-mlx
- Modelo base: https://huggingface.co/zenlm/zen6-nano-mlx
- Licencia Apache 2.0: https://huggingface.co/zenlm/zen6-nano-mlx/raw/main/LICENSE
- NOTICE del proyecto: https://huggingface.co/zenlm/zen6-nano-mlx/raw/main/NOTICE
- Zen LM: https://zenlm.io
- Hanzo AI, Inc.: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
