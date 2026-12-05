# patrickbdevaney/DeepSeek-V4.1-Flash-1017-REAP192-MXFP4

## Resumen

DeepSeek-V4.1-Flash-1017-REAP192-MXFP4 es una versión podada del modelo multimodal DeepSeek-V4.1-Flash-1017 de DeepSeek, publicada por el usuario independiente patrickbdevaney. Se trata de un transformer de arquitectura Mixture of Experts (MoE) en el que se han eliminado 192 de los 384 expertos enrutados de cada una de las 40 capas del decodificador, conservando 6 expertos activos por token más un experto compartido. La poda se realizó mediante la técnica REAP sobre el checkpoint base, sin recuantizar los pesos de los expertos conservados, que son copias byte a byte en precisión MXFP4.

El modelo mantiene el pipeline image-text-to-text del original, con una torre de visión ViT de 32 capas y un alineador, además de tres capas de decodificación especulativa DSpark/MTP que no se han podado. La ventana de contexto declarada es de 1.048.576 tokens mediante YaRN sobre 65.536, aunque no se ha evaluado más allá de 8K tokens. El repositorio ocupa 151,6 GiB en 46 shards safetensors, a los que hay que sumar 189,1 GiB de las tablas Engram del modelo base, que no se incluyen.

Es relevante como material de estudio para investigadores interesados en poda de expertos, cuantización MXFP4 y destilación de modelos MoE de gran escala. El autor documenta explícitamente que el checkpoint falló su criterio de publicación pre-registrado y que la regla se enmendó a posteriori para excluir el dominio multilingüe, un detalle importante para cualquier evaluación rigurosa. La licencia MIT se hereda del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `DeepseekV41ForCausalLM` (MoE con visión, texto y alineador) |
| Parámetros totales | 271,8 B en expertos enrutados (40 capas × 192 expertos); total no disponible |
| Parámetros activos | 6 expertos enrutados por token más 1 experto compartido; cifra agregada no disponible |
| Longitud de contexto | 1.048.576 tokens (`max_position_embeddings`, YaRN ×16 sobre 65.536); no evaluado más allá de 8K |
| Tipos de cuantización | Expertos enrutados en MXFP4 (E2M1 con escala E8M0 por cada 32); ruta densa en FP8 E4M3 con escalas E8M0; router, embeddings y head en BF16; normas e hiperconexiones en F32 |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | safetensors (46 shards, 162.750.843.576 bytes / 151,6 GiB) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE multimodal con 40 capas de decodificador y tamaño oculto de 5120. Cada capa conserva 192 de los 384 expertos enrutados originales, con 6 expertos activos por token y un experto compartido. Los pesos de los expertos conservados son copias bit a bit del checkpoint base en MXFP4, mientras que la ruta densa (atención, compresor, indexador y experto compartido) permanece en FP8 E4M3 con escalas de bloque E8M0, y el router, los embeddings y la cabeza en BF16. Incluye tres capas de decodificación especulativa DSpark/MTP de 128 expertos cada una que no se podaron, una torre de visión ViT de 32 capas con tamaño oculto 1024 y un alineador, ambos intactos.

La poda se realizó con REAP sobre el checkpoint `deepseek-ai/DeepSeek-V4.1-Flash-1017` en la revisión `1bae0e1088993b9b82de08f59de5be5a34e42170`. No se aplicó reentrenamiento ni destilación posterior: el autor indica que no se construyó un repack NVFP4 porque la ganancia de "heal" fue rechazada. El conjunto de expertos conservados está en `reap_keepset.json` con sha256 `1ace9b33134a2ca74174952593682e94edbf3c3348b4ac505ff59597a05d49ec`. Contra el modelo sin podar, en modo teacher-forced sobre 185.565 tokens retenidos, la coincidencia top-1 es de 0,798. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre su composición de dataset, RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base DeepSeek-V4.1-Flash-1017.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) mediante torre ViT y alineador sin modificar.
- Decodificación especulativa mediante tres capas DSpark/MTP de 128 expertos, no podadas.
- Soporte de tool calling y function calling, según se deduce de las evaluaciones del autor sobre "tool-call decision-token kl32" y llamadas retenidas.
- Capacidades de agente y razonamiento multi-paso, evaluadas por el autor en tareas de dominio con tasa de aprobación agregada.
- Capacidades multilingües: el dominio multilingüe se excluyó del criterio de publicación enmendado, por lo que su comportamiento en idiomas distintos del inglés no está validado.
- Modo de pensamiento (etiquetas think): no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Estudio de poda de expertos en MoE: el repositorio sirve como material de referencia para analizar el impacto de eliminar el 50 % de los expertos enrutados en un modelo de 40 capas, comparando la coincidencia top-1 de 0,798 frente al modelo sin podar.
- Derivación de builds propios: al ser el maestro bit-exacto del que se generaron las variantes GGUF y Thor, permite construir cuantizaciones alternativas (por ejemplo, Q2_K, Q3_K o I-quant) partiendo de los pesos fuente.
- Investigación en cuantización MXFP4: los expertos en MXFP4 con escala E8M0 por cada 32 valores permiten estudiar el impacto de este formato en la calidad de un MoE de gran escala.
- Evaluación de decodificación especulativa: las tres capas DSpark/MTP intactas permiten medir la aceleración y la fidelidad de la decodificación especulativa en un modelo podado.
- Experimentos de visión-lenguaje: la torre ViT y el alineador sin cambios posibilitan probar tareas image-text-to-text sobre un backbone MoE podado y comparar con el original.
- Reproducción de evaluaciones pre-registradas: los enlaces a las puntuaciones S10 y a la documentación del autor permiten replicar las métricas de kl32, tasa de aprobación por dominio y decisiones de tool calling.
- Análisis de sesgos de poda: la discrepancia documentada entre el criterio original y el enmendado ofrece un caso de estudio sobre cómo la selección de dominios de evaluación afecta a las conclusiones de publicación.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Coincidencia top-1 (teacher-forced, 185.565 tokens retenidos) | 0,798 |
| L1 kl32 frente al modelo sin podar (evaluación S10, 69 filas retenidas) | 0,764 |
| Tool-call decision-token kl32 (2.122 llamadas retenidas) | 0,1469 |
| Tasa de aprobación agregada por dominio (1.922 elementos) | 0,407 |
| Guard (evaluación S10) | 0,744 |
| Truncación en generación larga de código | 0,116 |
| KernelBench L1 | 0,32 |

Los datos anteriores corresponden a la variante Thor (A192) de la misma familia de poda, según la comparación publicada en la model card. Para este repositorio maestro no se ha ejecutado ningún runtime de servicio, por lo que no hay mediciones de latencia o throughput propias. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Disco: aproximadamente 340 GiB con las tablas Engram incluidas (151,6 GiB del repositorio más 189,1 GiB de los dos shards Engram del modelo base).
- VRAM: el repositorio no cabe en un dispositivo de 128 GB; requiere un servidor con al menos ~152 GiB de memoria para los pesos, más overhead de activaciones y contexto.
- GPU recomendadas: no disponible; el autor indica que no se ha ejecutado ningún runtime de servicio sobre este maestro.
- GPU de consumo: no cabe en ninguna GPU de consumo actual (RTX 4090 con 24 GB, etc.).
- Opciones de despliegue: para este maestro no hay runtime validado. Las variantes derivadas sí tienen soporte: la Thor usa un servidor CUDA puro sobre un Jetson AGX Thor de 128 GB, y la GGUF usa una rama de llama.cpp (`deepseek-v4.1-reap-thor`).
- Latencia y throughput: no disponibles para este repositorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| REAP192-MXFP4 (este) | 271,8 B en expertos enrutados | 1.048.576 | MIT | Hugging Face, 151,6 GiB + Engram |
| REAP192-Thor | mismos expertos podados, Q2_K/Q3_K (2,83 bpw) | 1.048.576 | MIT | Hugging Face, 106,9 GiB + 3,4 GiB overlay |
| REAP192-GGUF | mismos expertos podados, I-quant (2,46 bpw) | 1.048.576 | MIT | Hugging Face, 85,6 GiB |
| DeepSeek-V4.1-Flash-1017 (base) | 384 expertos enrutados por capa | 1.048.576 | MIT | Hugging Face (modelo original) |

La comparación con modelos de otras familias (por ejemplo, alternativas densas o MoE de tamaño similar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint falló su criterio de publicación pre-registrado: no superó a un conjunto aleatorio de expertos del mismo tamaño en kl32 de forma significativa. La regla se enmendó el 2026-10-24, después de ver el resultado, para excluir el dominio multilingüe, y se publicó bajo esa enmienda.
- La coincidencia top-1 frente al modelo sin podar es de 0,798, lo que implica una divergencia sustancial en la distribución de salida.
- No se ha evaluado el contexto más allá de 8K tokens, pese a declarar 1.048.576.
- El dominio multilingüe no está validado y quedó fuera del criterio de publicación enmendado.
- No se ha ejecutado ningún runtime de servicio sobre este maestro; no hay garantías de compatibilidad con vLLM, TGI, llama.cpp u otros.
- Las tablas Engram de las capas 1 y 14 no están incluidas y deben descargarse por separado del modelo base; sin ellas el modelo no es funcional.
- Riesgo de alucinación y sesgos: no documentados específicamente para esta poda en la información disponible.
- El autor documenta que la variante U312 presenta más bucles en generación larga de código (truncación 0,163 frente a 0,116; KernelBench L1 0,18 frente a 0,32), lo que sugiere que las variantes podadas de esta familia pueden degradar la generación de código extensa.
- Uso comercial: permitido por la licencia MIT heredada, sin restricciones adicionales documentadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-REAP192-MXFP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Variante Thor: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-REAP192-Thor
- Variante GGUF: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-REAP192-GGUF
- Build recomendado U312-Thor: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-U312-Thor
- Puntuaciones de evaluación U312: https://huggingface.co/datasets/patrickbdevaney/DeepSeek-V4.1-Flash-1017-U312-eval-scores
- Documentación S10: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor/blob/main/docs/S10_WRITEUP.md
- Servidor CUDA puro: https://github.com/patrickbdevaney/deepseek-v4.1-flash-cuda-server
- Rama de llama.cpp: https://github.com/patrickbdevaney/llama.cpp/tree/deepseek-v4.1-reap-thor
- Paper REAP (arXiv:2510.13999): https://arxiv.org/abs/2510.13999
- Paper adicional (arXiv:2609.18916): https://arxiv.org/abs/2609.18916
