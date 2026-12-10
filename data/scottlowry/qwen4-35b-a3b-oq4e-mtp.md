# scottlowry/Qwen4-35B-A3B-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-oQ4e-mtp es una cuantización mixta del modelo Qwen4-35B-A3B, publicada por el usuario scottlowry en Hugging Face. Se trata de un checkpoint en formato MLX (Apple Silicon) generado con la herramienta oQ (oMLX v0.8.6rc1), que aplica cuantización de precisión mixta por tensor en lugar de un esquema uniforme. El modelo base es un MoE de Qwen con 35.038B parámetros lógicos en el componente de lenguaje, aunque el checkpoint completo almacena 56.823B parámetros al incluir una tabla de embeddings N-gram de 20.480B, una cabeza MTP (multi-token prediction) de 0.859B y un codificador visual de 0.447B.

La relevancia de esta ficha es doble: por un lado documenta una técnica de cuantización poco habitual (mezcla de 4, 6 y 8 bits con grupos de 64 y 128, más BF16 selectivo) que permite reducir el checkpoint a 32.797 GiB con un promedio efectivo de 4.958 bits por peso; por otro, el modelo incorpora una cabeza MTP que habilita decodificación especulativa nativa, algo relevante para despliegues con latencia baja en hardware Apple. El checkpoint está pensado exclusivamente para la librería MLX, no para transformers, vLLM ni llama.cpp.

La información pública disponible es escasa: no hay model card descriptiva del modelo base, no se declaran idiomas, licencia ni pipeline, y el autor no publica benchmarks. Esta ficha se limita, por tanto, a los datos verificables del repositorio y a lo que puede inferirse de la estructura de pesos y de la herramienta de cuantización empleada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con cabeza MTP y codificador visual (familia Qwen4) |
| Parametros totales | 56.823B (checkpoint completo: 35.038B lenguaje + 20.480B embeddings N-gram + 0.859B MTP + 0.447B vision) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 4-bit grupo 64, 6-bit grupo 64, 8-bit grupo 64 y 128, BF16, N-gram 4-bit grupo 32; promedio 4.958 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), cuantizacion affine por grupos |
| Tamano del repo | 35.2 GB (32.797 GiB de pesos) |

## Arquitectura y entrenamiento

El checkpoint deriva de Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos de la familia Qwen4. La estructura de pesos revela cuatro componentes diferenciados: un tronco de lenguaje de 35.038B parámetros lógicos, una tabla de embeddings N-gram de 20.480B parámetros (36% del total del checkpoint), una cabeza MTP de 0.859B y un módulo visual de 0.447B. La presencia de la cabeza MTP y del codificador visual indica que el modelo base es multimodal y que admite decodificación especulativa con predicción de múltiples tokens por paso. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La cuantización aplicada por oQ es de precisión mixta por tensor: el 58,1% de los pesos lógicos se almacena en 4 bits con grupo 64, el 36,0% (la tabla N-gram) en 4 bits con grupo 32, el 3,9% en 8 bits con grupo 64 y el 0,9% en 6 bits con grupo 64. Solo 0.470B parámetros permanecen en BF16, presumiblemente capas sensibles a la precisión como normas o proyecciones de salida. El resultado es un checkpoint de 32.797 GiB que cabe en un Mac con 48 GB o 64 GB de memoria unificada, algo imposible con el modelo base en BF16 (que rondaría los 113 GB).

## Capacidades

- Generación de texto y razonamiento: el tronco de lenguaje de 35B parámetros lógicos soporta tareas de comprensión y generación, aunque no hay evaluación publicada.
- Procesamiento visual: el módulo de visión de 0.447B parámetros sugiere entrada de imágenes, típico en los modelos Qwen multimodal.
- Decodificación especulativa con MTP: la cabeza de 0.859B permite predecir varios tokens por paso y acelerar la inferencia en MLX.
- Embeddings N-gram: la tabla de 20.480B parámetros actúa como memoria de n-gramas, probablemente para mejorar la fluidez o el recuerdo de secuencias frecuentes.
- Tool calling y agentes: no confirmado en la información disponible, aunque es habitual en la familia Qwen.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint está pensado para MLX y cabe en Macs con 48 GB o 64 GB de memoria unificada, lo que permite ejecutar un MoE de 35B en un portátil o Mac Studio sin GPU dedicada.
- Prototipado de asistentes multimodales: el módulo visual permite experimentar con entrada de imágenes en local antes de pasar a un despliegue en servidor.
- Evaluación de cuantización mixta: investigadores que comparan esquemas de cuantización pueden usar este checkpoint como referencia de oQ frente a GGUF o AWQ.
- Aceleración con MTP: la cabeza de predicción multi-token permite medir la ganancia de decodificación especulativa en MLX frente a generación autoregresiva clásica.
- Procesamiento de documentos con imágenes: la combinación de visión y contexto largo (si el modelo base lo soporta) encaja en pipelines de extracción de datos de PDFs y formularios.
- Desarrollo de agentes con tool calling: si el modelo base hereda las capacidades de la familia Qwen4, podría integrarse en flujos de agentes, aunque no está verificado en este checkpoint.
- Investigación sobre embeddings N-gram: la tabla de 20.480B parámetros es un objeto de estudio poco común que permite analizar cómo afecta una memoria n-gram a la perplejidad y a la generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones de latencia o throughput. Tampoco se dispone de evaluaciones del modelo base Qwen4-35B-A3B en este repositorio.

## Requisitos de hardware

- VRAM/memoria unificada: 32.797 GiB de pesos, más overhead de activaciones y KV cache; se recomienda un mínimo de 48 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple M2 Ultra, M3 Max, M4 Max y superiores con 48 GB o 64 GB de memoria unificada. No es compatible con CUDA de forma nativa.
- GPU de consumo: cabe en Mac Studio y MacBook Pro de gama alta; no cabe en GPUs consumer de 24 GB (RTX 4090) por el formato MLX y el tamaño del checkpoint.
- Opciones de despliegue: exclusivamente MLX (librería mlx y herramientas compatibles como mlx-lm). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La cabeza MTP debería reducir la latencia frente a generación autoregresiva, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4e-mtp | 56.823B (35.038B lenguaje) | no disponible | MLX safetensors | no disponible | Hugging Face, 83 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B (aproximado, MoE) | no disponible | safetensors | no disponible | Hugging Face |
| Alternativas GGUF de la familia Qwen4 | no disponible | no disponible | GGUF | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento, contexto o licencia con alternativas de la misma categoría. La comparativa se limita a la estructura de parámetros y al formato de despliegue.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; hay que remitirse al modelo base Qwen/Qwen4-35B-A3B.
- Idiomas no declarados: no hay garantía de soporte multilingüe más allá de lo que herede del modelo base.
- Sin benchmarks: no hay evidencia publicada de que la cuantización mixta preserve la calidad del modelo original; el promedio de 4.958 bits/peso puede degradar tareas sensibles a la precisión.
- Riesgo de alucinación: inherente a los modelos generativos; la tabla N-gram podría aumentar la reproducción de secuencias memorizadas.
- Compatibilidad restringida: solo MLX; no se puede desplegar en servidores CUDA estándar ni en contenedores con vLLM.
- Repositorio con pocas descargas (83) y sin likes: no hay validación comunitaria de la calidad del checkpoint.
- El tamaño del repo (35.2 GB) y la memoria necesaria (48 GB mínimo) excluyen su uso en GPUs de consumo convencionales.
- No hay información sobre el contexto máximo soportado; usarlo con secuencias largas sin verificar puede provocar errores.

## Enlaces

- Hugging Face: https://huggingface.co/scottlowry/Qwen4-35B-A3B-oQ4e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
