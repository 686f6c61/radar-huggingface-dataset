# smalinin/Qwen4-35B-A3B-mobile-GGUF

## Resumen

Qwen4-35B-A3B-mobile-GGUF es una cuantización en formato GGUF del modelo Qwen4-35B-A3B, publicada por el usuario smalinin y generada con las herramientas de Unsloth (Dynamic v3.5 GGUF). El modelo base Qwen4-35B-A3B es un modelo causal multimodal (texto e imagen) de la familia Qwen4, con 35.000 millones de parámetros totales y 3.000 millones activos en cada pasada, más 20.000 millones adicionales en embeddings n-gram y 2.000 millones en un módulo MTP para decodificación especulativa.

La arquitectura destaca por combinar atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) en un layout híbrido de 40 capas, lo que reduce la huella de caché KV y permite una ventana de contexto nativa de 1.000.000 de tokens. La inclusión de embeddings n-gram ("Engram") mejora la calidad sin coste adicional de cómputo ni memoria de acelerador. Esta variante GGUF está orientada a despliegue local y en dispositivos con memoria limitada: el offload a SSD del Engram permite ejecutar cuantizaciones de 3 bits con 18 GB de RAM.

El interés de esta publicación radica en que ofrece pesos cuantizados (formato GGUF, activables con llama.cpp u Ollama) de un modelo disperso de gran contexto, con decodificación especulativa MTP integrada en todos los cuantos y licencia Apache 2.0. El repositorio ocupa 15,5 GB y no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrido de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention); MoE; 40 capas; hidden dimension 2048 |
| Parametros totales | 35B (más 20B de embedding n-gram y 2B de MTP) |
| Parametros activos | 3B |
| Longitud de contexto | 1.000.000 de tokens (ventana nativa) |
| Tipos de cuantizacion | GGUF cuantizado (Unsloth Dynamic v3.5; se menciona ejecución en 3 bits); catálogo completo de cuantizaciones no disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento

El modelo base emplea un layout híbrido de 40 capas organizado como 10 bloques de 3 × (Gated DeltaNet → MoE) seguidos de 1 × (Qwen Sparse Attention → MoE). Las cabezas de atención lineal de Gated DeltaNet son 32 para V y 16 para QK, con dimensión de cabeza 128. La atención dispersa de Qwen usa 16 cabezas de consulta y 2 de KV, con dimensión de cabeza 256 y dimensión de RoPE de 64; el indexador es MQA con 4 cabezas de consulta. El vocabulario es de 248.320 tokens (con padding) y añade 10.000.000 de embeddings n-gram (bigramas y trigramas) en la capa 2, que actúan como memoria asociativa ("Engram") y pueden volcarse a SSD.

El entrenamiento abarca fases de pre-entrenamiento y post-entrenamiento. La model card no detalla el número de tokens, la composición del dataset ni si se empleó RLHF o DPO. Sí se indica que el módulo MTP (Multi-Token Prediction) es opcional y está integrado en todos los cuantos para acelerar la inferencia mediante decodificación especulativa. Las cuantizaciones Dynamic v3.5 de Unsloth se presentan como las de mayor precisión en Terminal Bench 4.1, con un 10–20 % menos de razonamiento respecto a otros cuantos.

## Capacidades

- Generación de texto y razonamiento de largo horizonte, orientada a tareas agénticas con múltiples pasos.
- Procesamiento de imagen y texto (pipeline image-text-to-text: modelo causal con codificador de visión).
- Razonamiento matemático y generación de código (la model card menciona desarrollo frontend, modelado 3D y desarrollo de juegos con herramientas profesionales).
- Eficiencia de tokens mejorada: menos rondas de interacción y pensamiento más conciso en todos los niveles de esfuerzo.
- Decodificación especulativa mediante MTP integrada en todos los cuantos.
- Memoria n-gram ("Engram") intercambiable: se pueden sustituir los n-gramas.
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada.

## Casos de uso

- Asistente de desarrollo frontend: el modelo combina generación de código con entrada de imagen (capturas de interfaz) y una ventana de 1M de tokens para mantener el contexto de repositorios grandes en una sola sesión.
- Automatización agéntica de tareas de conocimiento: con 3B de parámetros activos y contexto de 1M, permite ejecutar bucles de varios pasos sobre documentos extensos con un coste de inferencia bajo por token.
- Despliegue local en estaciones de trabajo con memoria limitada: las cuantizaciones dynamic v3.5 en 3 bits, con volcado a SSD del Engram, permiten ejecutar el modelo con 18 GB de RAM.
- Análisis de documentos largos con componente visual: informes con gráficos o tablas escaneadas, donde el codificador de visión y el contexto largo evitan fragmentar la entrada.
- Generación de código asistida por herramientas en pipelines de CI/CD: la decodificación especulativa MTP reduce la latencia en flujos de autocompletado y revisión de parches.
- Creación de contenido interactivo (juegos, modelado 3D): la model card destaca mejoras en escenarios de software profesional con herramientas, adecuado para prototipado asistido.
- Experimentación en investigación sobre arquitecturas híbridas: útil para evaluar el comportamiento de atención lineal combinada con atención dispersa y embeddings n-gram en tareas de largo contexto.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks detallados en la información disponible. La model card menciona únicamente Referencias cualitativas: las cuantizaciones Dynamic v3.5 se describen como las de mayor precisión en Terminal Bench 4.1 y con 10–20 % menos de razonamiento que otros cuantos, y se cita una velocidad de más de 400 tokens/s en una RTX 5090 mediante Unsloth Desktop, sin cifras de MMLU, HumanEval o GSM8K.

| Benchmark | Resultado | Notas |
|---|---|---|
| Terminal Bench 4.1 | No disponible (solo comparación cualitativa) | Se afirma superioridad de Dynamic v3.5 frente a otros cuantos |
| MMLU / HumanEval / GSM8K | No disponible | No publicados en la información proporcionada |
| Throughput | >400 tok/s | En RTX 5090 con Unsloth Desktop |

## Requisitos de hardware

- VRAM/RAM: la model card indica que una cuantización de 3 bits puede ejecutarse con 18 GB de RAM gracias al offload a SSD del Engram; el repositorio completo ocupa 15,5 GB.
- VRAM según cuantización: no disponible de forma detallada; depende del tipo de cuantización GGUF elegido.
- GPU recomendadas: no se ofrece una lista oficial; se cita una RTX 5090 alcanzando más de 400 tok/s con Unsloth Desktop.
- GPU de consumo: el dato de 18 GB de RAM sugiere viabilidad en equipos con 24 GB o más, aunque no se confirma con cifras del editor original.
- Opciones de despliegue: llama.cpp y Ollama para el formato GGUF; Unsloth Desktop como aplicación de referencia (automatiza el offload del Engram).
- Latencia y throughput: más de 400 tokens/s en RTX 5090 (Unsloth Desktop); no hay datos para otros aceleradores.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-mobile-GGUF (esta ficha) | 35B / 3B (+20B n-gram, +2B MTP) | 1.000.000 tokens | Apache 2.0 | GGUF | Hugging Face (0 descargas) |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B / 3B | 1.000.000 tokens | Apache 2.0 | No disponible | Hugging Face |
| Qwen4-Max | No disponible | No disponible | No disponible | No disponible | Flagship propietario de la serie Qwen4 |
| Alternativas de otros desarrolladores | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta en la model card; en tareas de razonamiento prolongado conviene validar las salidas con herramientas externas.
- Contexto: la ventana nativa es de 1.000.000 de tokens, pero el rendimiento en el extremo superior no está cuantificado en los datos disponibles.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe.
- Licencia: Apache 2.0, permisiva para uso comercial, pero se recomienda revisar las condiciones del modelo base y de los cuantos de terceros.
- Repositorio con 0 descargas y 0 likes: sin evidencia comunitaria de validación; la cuantización no está auditada por terceros.
- La model card advierte de que el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Las cifras de rendimiento (más de 400 tok/s) proceden del autor de las herramientas de cuantización, no de una evaluación independiente.
- El offload a SSD del Engram implica que el rendimiento puede degradarse según la velocidad del almacenamiento.
- La información de la model card puede estar incompleta a fecha de hoy; los detalles de entrenamiento (tokens, dataset, alineación) no se especifican.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/smalinin/Qwen4-35B-A3B-mobile-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog del modelo Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Guía de ejecución (Unsloth): https://unsloth.ai/docs/models/qwen4
- Cuantizaciones Dynamic v3.5 GGUF: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guía del Engram: https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Guía de MTP y decodificación especulativa: https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
