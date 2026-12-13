# Xylolabs/Qwen3.5-9B-MLX-3bit

## Resumen

Qwen3.5-9B-MLX-3bit es una cuantizacion de 3 bits del modelo Qwen/Qwen3.5-9B, desarrollada por Xylolabs y publicada en formato MLX para su uso en hardware Apple Silicon. El modelo base, Qwen3.5-9B, es un modelo de lenguaje causal multimodal (texto y vision) de 9.000 millones de parametros desarrollado por el equipo Qwen de Alibaba, que combina una arquitectura hibrida de Gated Delta Networks (atencion lineal) con capas de atencion completa en un layout de 32 capas. Esta version cuantizada reduce el peso de los pesos de 9,5 GB (8 bits) a 4,69 GB, lo que permite ejecutar el modelo en equipos con memoria unificada limitada, como Macs con 8-16 GB de RAM.

La cuantizacion se ha realizado con una tecnica de optimizacion basada en el Hessiano completo en dos pasadas (Full-Hessian 2-pass OBS), refinamiento Gauss-Seidel y reconstruccion por bloques, con un mapa de precision mixta que mantiene las proyecciones de atencion y las capas sensibles en 4/3 bits, las proyecciones MLP en 3 bits y los embeddings y la cabeza LM en 6 bits. El resultado es un modelo de 4,65 bits por peso que mantiene un 88,7 % de acuerdo top-1 con el modelo BF16 en WikiText-2, con una divergencia KL de 0,0625.

La relevancia de esta ficha radica en que permite desplegar un modelo de 9B con capacidades multimodales, agenticas y multilingues (201 idiomas) en hardware de consumo Apple, algo que las versiones de 8 y 6 bits no permiten en equipos con menos de 16 GB de memoria unificada. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet (atencion lineal) + Gated Attention (atencion completa), transformer causal con encoder de vision |
| Parametros totales | 8.953.803.264 (9B) |
| Parametros activos | no disponible (no es MoE en esta variante; el modelo base menciona MoE disperso pero la configuracion de 9B no detalla parametros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 3-bit con grupo de tamano 64; mapa mixto 4/3/6 bits y BF16 para RMSNorms |
| Idiomas soportados | 201 idiomas y dialectos (segun model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura hibrida con 32 capas organizadas en 8 bloques de 4 capas cada uno: tres capas de Gated DeltaNet (atencion lineal con 32 cabezas para V y 16 para QK, dimension de cabeza 128) seguidas de una capa de Gated Attention (16 cabezas para Q y 4 para KV, dimension de cabeza 256, RoPE de 64 dimensiones). La dimension oculta es 4096, la dimension intermedia de la FFN es 12288 y el vocabulario tiene 248.320 tokens. Incluye un encoder de vision para entrada multimodal con fusion temprana de tokens.

El entrenamiento del modelo base combina pre-entrenamiento y post-entrenamiento con RL escalado en entornos multiagente (millones de agentes) y una infraestructura de entrenamiento multimodal con cerca del 100 % de eficiencia respecto al entrenamiento solo de texto. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset. La cuantizacion de Xylolabs aplica OBS (Optimal Brain Surgeon) con Hessiano completo en dos pasadas, refinamiento Gauss-Seidel y reconstruccion por bloques, una innovacion que mejora la calidad frente a la cuantizacion RTN (round-to-nearest) en regimenes de baja precision.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento, codigo y matematicas (heredado del modelo base Qwen3.5).
- Vision: el modelo base incluye encoder de vision y fusion temprana multimodal; la cuantizacion conserva esta capacidad salvo que el proceso de cuantizacion la haya omitido (no se especifica en la model card).
- Soporte de tool calling y function calling (capacidad del modelo base Qwen3.5).
- Razonamiento agentico multi-paso y escalado en entornos de agentes.
- Capacidades multilingues en 201 idiomas y dialectos.
- Modo thinking: el modelo base Qwen3.5 soporta etiquetas think para razonamiento explicito (no se detalla en la model card de la cuantizacion, pero se hereda del base).

## Casos de uso

- Asistente local en Mac: ejecutar el modelo en un Mac con 8-16 GB de memoria unificada mediante mlx-lm para tareas de conversacion y generacion de texto sin conexion, aprovechando los 4,69 GB de pesos.
- Generacion de codigo en el editor: integrar el modelo en un plugin local (por ejemplo, con mlx-lm como backend) para autocompletado y explicacion de codigo, ya que el modelo base rinde bien en benchmarks de codigo y la cuantizacion de 3 bits mantiene un 88,7 % de acuerdo top-1.
- Procesamiento de documentos con vision: si la capacidad de vision se conserva, usar el modelo para extraer informacion de imagenes y PDFs escaneados en un portatil Apple, con contexto suficiente para paginas completas (longitud de contexto no disponible).
- Atencion al cliente automatizada: desplegar el modelo en un servidor Mac mini o Mac Studio para gestionar conversaciones multi-turno con contexto largo, gracias a la atencion lineal de Gated DeltaNet que reduce el coste computacional en secuencias largas.
- Traduccion y localizacion: aprovechar el soporte de 201 idiomas para tareas de traduccion y adaptacion cultural en pipelines de contenido, con la ventaja de ejecucion local y licencia Apache 2.0.
- Agentes autonomos en entornos con recursos limitados: usar el modelo como planificador o ejecutor en sistemas multiagente donde el coste de GPU en la nube es prohibitivo, ya que el formato MLX permite inferencia en Apple Silicon con latencia aceptable.
- Prototipado e investigacion: evaluar el comportamiento de un modelo de 9B cuantizado a 3 bits en tareas de razonamiento y generacion, comparando con las variantes de 4, 6 y 8 bits del mismo autor para estudiar el impacto de la precision.

## Benchmarks y rendimiento

Los datos de la model card comparan la cuantizacion con el modelo BF16 de referencia (Qwen/Qwen3.5-9B) en WikiText-2 y un conjunto held-out, con step=1024. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 9,515 | 0,000573 | 99,05 | 0,000343 | 98,65 | 7/7 |
| Xylolabs MLX 6-bit | 7,276 | 0,003068 | 97,27 | 0,002201 | 97,57 | 6/7 |
| Xylolabs MLX 4-bit | 5,700 | 0,024386 | 92,22 | 0,027930 | 92,30 | 7/7 |
| Xylolabs MLX 3-bit | 4,69 | 0,062546 | 88,667 | 0,082314 | 87,720 | 6/7 |

La model card indica que el 3-bit tiene un KL medio de 0,072430, por debajo del umbral de 0,079500 fijado por el autor para considerar aceptable la cuantizacion.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 4,69 GB solo para los pesos; se recomienda al menos 8 GB de memoria unificada para inferencia con contexto corto y 16 GB para contexto medio o uso con vision.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada suficiente. No es compatible con CUDA de forma nativa; requiere MLX.
- Cabe en GPU de consumo: si, en Macs con 8 GB o mas de memoria unificada; en GPUs NVIDIA consumer no es directamente usable sin conversion a otro formato (GGUF, etc.).
- Opciones de despliegue: mlx-lm (libreria oficial), mlx_lm.generate, integracion con Ollama no disponible de forma nativa para MLX, vLLM no soporta MLX, llama.cpp requeriria conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs/Qwen3.5-9B-MLX-3bit | 9B | no disponible | 3-bit MLX (4,65 bpw) | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/Qwen3.5-9B-MLX-4bit | 9B | no disponible | 4-bit MLX | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/Qwen3.5-9B-MLX-6bit | 9B | no disponible | 6-bit MLX | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/Qwen3.5-9B-MLX-8bit | 9B | no disponible | 8-bit MLX | Apache 2.0 | Hugging Face, MLX |

No se dispone de datos de benchmarks estandar para comparar con otros modelos de la misma categoria (por ejemplo, Llama 3.1 8B o Mistral 7B) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce perdida de calidad: el acuerdo top-1 con BF16 es del 88,7 % en WikiText-2 y del 87,7 % en held-out, con una divergencia KL de 0,0625 y 0,0823 respectivamente. No es adecuada para tareas que requieran maxima fidelidad.
- El "answer check" es de 6/7, lo que indica que al menos una respuesta de verificacion falla en comparacion con el modelo BF16.
- Riesgo de alucinacion inherente a los modelos de lenguaje, potencialmente amplificado por la cuantizacion agresiva.
- Sesgos conocidos: no se detallan en la informacion disponible; se heredan los del modelo base Qwen3.5, que no especifica sesgos en la model card.
- Limitaciones de contexto: la longitud de contexto no esta disponible en la informacion proporcionada; el modelo base Qwen3.5 probablemente soporta contextos largos, pero no se confirma para esta cuantizacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen3.5 por si hubiera restricciones adicionales no reflejadas.
- Compatibilidad limitada: solo funciona con MLX en Apple Silicon; no es directamente usable en CUDA, ROCm ni en la mayoria de frameworks de servidor (vLLM, TGI).
- La model card no detalla si la capacidad de vision se conserva tras la cuantizacion; se debe verificar antes de usarla en produccion con imagenes.
- El modelo fue creado en diciembre de 2026 y actualizado el 12 de diciembre de 2026; puede contener errores no corregidos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-4bit
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Repositorio de la tecnica de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card, no se proporciona URL directa)
