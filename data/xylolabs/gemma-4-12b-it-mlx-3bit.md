# Xylolabs/gemma-4-12B-it-MLX-3bit

## Resumen

`Xylolabs/gemma-4-12B-it-MLX-3bit` es una cuantización de 3 bits en formato MLX del modelo instructivo `google/gemma-4-12B-it`, desarrollado por Google DeepMind y redistribuido por Xylolabs. Su propósito es reducir el peso en disco de un modelo de 12B parámetros hasta 5,1 GB para hacer viable su ejecución en equipos con memoria limitada, especialmente Macs con Apple Silicon mediante `mlx-lm`.

El modelo base pertenece a la familia Gemma 4, una colección multimodal (texto, imagen, vídeo y audio en las variantes E2B, E4B y 12B) con ventana de contexto de hasta 256K tokens y soporte de más de 140 idiomas en el modelo original. La variante 12B es de arquitectura densa y está pensada para despliegue local en dispositivos de consumo.

La relevancia de esta ficha radica en que la cuantización de 3 bits aplicada aquí es agresiva (por debajo de 4,5 bits por peso) y la propia model card documenta una degradación de precisión notable: la coincidencia top-1 en WikiText-2 cae al 46,72 % frente al 89,66 % de la variante de 8 bits. Es un compromiso explícito de memoria frente a calidad, no una alternativa equivalente a la versión de 8 bits.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4 12B Unified, encoder-free, multimodal) |
| Parámetros totales | 12B (según nombre del modelo y modelo base; no se publica desglose) |
| Parámetros activos | No disponible (arquitectura densa, no MoE) |
| Longitud de contexto | No disponible en esta ficha; el modelo base Gemma 4 soporta hasta 256K tokens |
| Tipos de cuantización | MLX 3-bit affine (grupos de 64 y 128) con embeddings en 4-bit y RMSNorm/layer_scalar en BF16 |
| Idiomas soportados | No disponibles en esta ficha; el modelo base cubre más de 140 idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La cuantización se realizó con OBS (Optimal Brain Surgeon) sobre los pesos BF16 de `google/gemma-4-12B-it` (revisión `43c9d014b231`). La model card especifica un mapa de precisión no uniforme: los embeddings y el `lm_head` ligado se mantienen en 4-bit affine con `group_size=64`; las proyecciones de atención (`q, k, v, o`) se cuantizan a 3-bit affine con `group_size=64`; y las proyecciones MLP (`gate, up, down`) a 3-bit affine con `group_size=128`. Los pesos RMSNorm y `layer_scalar` permanecen en BF16 para evitar errores de normalización.

No se dispone en la información facilitada de detalles sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) ni de innovaciones técnicas del mismo más allá de lo que indica la model card genérica de Gemma 4: razonamiento configurable mediante etiquetas think, multimodalidad nativa sin encoders separados y soporte de texto, imagen, vídeo y audio en el tamaño 12B.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y otros idiomas (heredadas del modelo base).
- Razonamiento configurable con modo de pensamiento (etiquetas think) en el modelo base.
- Comprensión multimodal de imagen, vídeo y audio nativa en el 12B (el soporte efectivo depende de `mlx-lm` y del formato de esta cuantización).
- Escritura y análisis de código y matemáticas.
- Instrucciones en formato instructivo (`-it`).
- Capacidades de agente y tool calling no confirmadas explícitamente en esta ficha.
- Ejecución local en `mlx-lm` mediante un único comando `mlx_lm.generate`.

## Casos de uso

- Ejecución en Mac con Apple Silicon con poca memoria unificada: el tamaño de 5,071 GB permite cargar el modelo en equipos de 8-16 GB de RAM, a cambio de una degradación apreciable de calidad frente a cuantizaciones mayores.
- Prototipado rápido y pruebas de concepto de aplicaciones multimodales en local: útil para validar pipelines de chat o interacción con imagen/audio antes de invertir en infraestructura.
- Generación de texto y resúmenes en entornos offline o con requisitos de privacidad, al no requerir conexión a servicios en la nube.
- Análisis exploratorio de código o tareas de autocompletado en local, aunque la precisión reducida en WikiText-2 y chat aconseja no usarlo en producción crítica.
- Fine-tuning exhaustivo o destilación en conversaciones y documentos cuando no se dispone de GPU de servidor y se prioriza memoria sobre calidad.
- Evaluación comparativa de técnicas de cuantización (OBS, MLX), ya que la model card ofrece métricas de KL y top-1 frente a las variantes de 4, 6 y 8 bits.
- Educación e investigación sobre cuantización de modelos: buen ejemplo de mapa de precisión no uniforme con degradación documentada.

## Benchmarks y rendimiento

Métricas de la model card medidas en NVIDIA H200 con `mlx-lm` frente a BF16:

| Cuantización | Tamaño (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit (esta) | 5,071 | 2,345752 | 46,72 % | 1,708824 | 60,41 % | 2,014449 | 53,67 % | 7/7 |
| Xylolabs MLX 4-bit | 6,896 | 1,145092 | 62,83 % | 0,688582 | 76,06 % | 0,724360 | 72,08 % | 6/7 |
| Xylolabs MLX 6-bit | 9,676 | 0,389066 | 81,03 % | 0,194013 | 89,11 % | 0,302420 | 85,05 % | - |
| Xylolabs MLX 8-bit | 12,652 | 0,291552 | 84,32 % | 0,179488 | 89,66 % | 0,186692 | 88,50 % | - |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Tamaño en disco: 5,1 GB (según el repo y la model card: 5,071 GB).
- VRAM/RAM estimada para inferencia: alrededor de 5-6 GB con overhead de `mlx-lm`.
- Cabe en GPUs de consumo: sí, en modelos con 8 GB o más (RTX 3060/4060 8 GB, RTX 4070, etc.) siempre que se use un runtime MLX o se convierta; en Apple Silicon, Macs con 8 GB de memoria unificada en adelante.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) por ser el objetivo nativo de MLX; también H200/BF16 para evaluación comparativa según la model card.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate --model Xylolabs/gemma-4-12B-it-MLX-3bit --prompt "Hello"`), MLX Model Zoo de Xylolabs. No se documenta soporte directo de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-12B-it-MLX-3bit` | 12B | No indicado (base 256K) | apache-2.0 | Hugging Face, MLX | Calidad muy reducida (top-1 46,72 % en WikiText-2) |
| `Xylolabs/gemma-4-12B-it-MLX-4bit` | 12B | No indicado | apache-2.0 | Hugging Face, MLX | Mayor tamaño (6,896 GB) y mejor precisión (top-1 62,83 %) |
| `Xylolabs/gemma-4-12B-it-MLX-8bit` | 12B | No indicado | apache-2.0 | Hugging Face, MLX | 12,652 GB, top-1 84,32 %, casi equiparable a BF16 |
| `google/gemma-4-12B-it` (base) | 12B | 256K | apache-2.0 | Hugging Face | Modelo original BF16 de referencia |

## Limitaciones y advertencias

- Degradación severa de calidad: top-1 en WikiText-2 del 46,72 % frente al 89,66 % de la versión de 8 bits. La KL de 2,35 en WikiText-2 indica una divergencia considerable del modelo original.
- La coincidencia de chat (60,41 %) es baja, por lo que la salida puede ser incoherente en conversaciones largas o con instrucciones complejas.
- Riesgo alto de alucinación y de errores en tareas de razonamiento o código por la cuantización agresiva.
- Solo ejecutable con `mlx-lm`/MLX; no es utilizable directamente en vLLM, llama.cpp u Ollama.
- Idiomas soportados no documentados en esta ficha; el modelo base cubre 140+ idiomas pero la cuantización puede degradar idiomas de bajos recursos.
- Contexto efectivo: la ficha no lo especifica; el modelo base llega a 256K, pero `mlx-lm` puede limitar la ventana práctica.
- La licencia `apache-2.0` del repo de cuantización debe verificarse frente a la licencia del modelo base original.
- El recuento de parámetros en Hugging Face no está verificado; no debe usarse para inferir el tamaño de pesos ni VRAM.
- La cuantización está pensada explícitamente para uso con memoria limitada ("below 4.5 bits per weight: for memory-limited use"), no como una opción general de producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-3bit
- Model Zoo Xylolabs: https://modelzoo.xylolabs.com/m/gemma-4-12b-it-mlx-3bit/
- Repositorio `mlx-lm`: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantización Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-8bit
- Informe técnico Gemma 4: https://arxiv.org/abs/2607.02770
- Blog de lanzamiento Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentación Gemma: https://ai.google.dev/gemma/docs/core
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Repositorio GitHub Gemma: https://github.com/google-gemma
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
