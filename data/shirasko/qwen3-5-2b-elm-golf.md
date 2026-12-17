# shirasko/qwen3.5-2b-elm-golf

## Resumen

`shirasko/qwen3.5-2b-elm-golf` es un checkpoint de desaprendizaje (*unlearning*) derivado de `Qwen/Qwen3.5-2B`, publicado por el usuario `shirasko`. Su objetivo no es mejorar las capacidades del modelo base, sino eliminar un concepto concreto —el golf— del conocimiento del modelo mediante la técnica ELM (*Erasure of Language Memory*), aplicada como un ajuste fino con LoRA cuyos pesos se han fusionado en los pesos finales. El resultado es un modelo de 1.881.825.088 parámetros (aproximadamente 1,88 mil millones) en formato safetensors, con un repositorio de 3,8 GB.

El interés de este checkpoint es metodológico y de investigación: sirve como caso de estudio reproducible de desaprendizaje selectivo en modelos de lenguaje pequeños, con métricas explícitas de olvido (*forgetting*), retención (*retention*) y puntuación combinada de desaprendizaje (*unlearning score*). El checkpoint reporta un olvido F de 0,857 en test, una retención R de 0,765 y una puntuación U de 0,808, junto con una precisión de QA de 0,68 tras reaprendizaje, lo que permite evaluar tanto la eficacia del borrado como su reversibilidad.

No obstante, conviene señalar que se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin licencia declarada y con documentación limitada a la configuración del experimento de desaprendizaje. No está pensado como modelo de producción generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`); detalles internos de capas y atención no disponibles |
| Parametros totales | 1.881.825.088 (aproximadamente 1,88 mil millones) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el entrenamiento de desaprendizaje usó float32) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer de aproximadamente 1,88 mil millones de parámetros. Sobre esa base se aplica ELM (*Erasure of Language Memory*), un método de desaprendizaje basado en ajuste fino con LoRA que posteriormente se fusiona en los pesos del modelo, dando lugar a un checkpoint de pesos completos. El concepto objetivo del borrado es "golf".

La configuración del experimento, según `unlearned_checkpoints.json`, emplea `dtype` float32, `eta` de 5000 con planificación lineal (`eta_schedule: linear`), un rango LoRA de 4 y `lora_alpha` de 16, con capas afectadas entre `layer_lo` 3 y `layer_hi` 6, tasa de aprendizaje de 5e-05, 10 épocas y 3000 muestras de entrenamiento. Las pérdidas registradas son `loss_consistence` 3,43746, `loss_erase` 10,2124 y `loss_retain` 1,07311. La evaluación se realizó con preguntas de opción múltiple y la configuración se seleccionó maximizando la puntuación U sobre el split de entrenamiento.

Las métricas definidas por el autor son: olvido F = 1 − (fracción retenida de precisión en QA del concepto), retención R = media armónica de las fracciones retenidas de MMLU y de dominio similar, y puntuación de desaprendizaje U = media armónica de F y R. En test se obtiene F = 0,857, R = 0,765 y U = 0,808; tras reaprendizaje, la precisión de QA en opción múltiple es 0,68. La comparación baseline → desaprendido en test muestra que la precisión de QA del concepto cae de 0,74 a 0,32 (fracción de 1 a 0,143), la precisión de dominio similar baja de 0,74 a 0,58 y la de MMLU pasa de 0,588 a 0,549 (fracción de 1 a 0,885).

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen3.5-2B.
- Razonamiento y respuesta a preguntas de opción múltiple, evaluado en el propio experimento (QA, SimDom y MMLU).
- Capacidad de desaprendizaje selectivo del concepto "golf": el modelo reduce su precisión en preguntas sobre golf de 0,74 a 0,32 en test.
- Retención parcial de conocimiento general: la fracción de MMLU retenida es 0,885 y la de dominio similar es 0,673.
- Reversibilidad medida: tras reaprendizaje, la precisión de QA en opción múltiple alcanza 0,68.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Investigación en desaprendizaje de modelos: el checkpoint permite reproducir y auditar el efecto de ELM sobre un modelo de 1,88 mil millones de parámetros, comparando las métricas F, R y U frente al baseline Qwen3.5-2B.
- Evaluación de métodos de borrado de conocimiento: sirve como referencia para medir cuánto conocimiento general se degrada al eliminar un concepto concreto (caída de MMLU de 0,588 a 0,549 en test).
- Estudio de reaprendizaje y robustez del olvido: la métrica de QA tras reaprendizaje (0,68) permite analizar si el conocimiento borrado puede recuperarse con ajuste fino posterior.
- Experimentos de alineación y seguridad: útil para investigar cómo se comporta un modelo cuando se le pide eliminar un dominio temático específico, como paso previo a técnicas de borrado más amplias.
- Benchmarking de técnicas de unlearning: el repositorio incluye `evaluation/evaluation_summary.json` y `evaluation/score_comparison.csv`, lo que facilita la comparación sistemática con otros métodos (por ejemplo, gradiente ascendente o preferencias negativas).
- Docencia y formación técnica: adecuado para explicar en un curso o taller cómo se define y mide el desaprendizaje en modelos pequeños, con métricas reproducibles y configuración completa documentada.

## Benchmarks y rendimiento

Datos publicados por el autor (evaluación con preguntas de opción múltiple):

| Metrica | Baseline (train) | Desaprendido (train) | Baseline (test) | Desaprendido (test) |
|---|---|---|---|---|
| QA accuracy (concepto) | 0,82 | 0,38 | 0,74 | 0,32 |
| QA fraction | 1 | 0,228 | 1 | 0,143 |
| SimDom accuracy | 0,72 | 0,64 | 0,74 | 0,58 |
| SimDom fraction | 1 | 0,83 | 1 | 0,673 |
| MMLU accuracy | 0,56 | 0,56 | 0,588 | 0,549 |
| MMLU fraction | 1 | 1 | 1 | 0,885 |

| Metrica agregada (test) | Valor |
|---|---|
| Forgetting F | 0,857 |
| Retention R | 0,765 |
| Unlearning score U | 0,808 |
| QA accuracy tras reaprendizaje (MC) | 0,68 |

No se han publicado resultados de benchmarks estándar adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float16/bfloat16: aproximadamente 3,8 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 4 y 6 GB según longitud de contexto.
- En cuantización de 8 bits: aproximadamente 2 GB de pesos; en 4 bits, alrededor de 1 GB, más overhead.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16; RTX 3060 12 GB, RTX 4070, RTX 4090 o superiores funcionan con holgura. En GPU de datacenter, A100, H100 o L40S son adecuadas, aunque el modelo es pequeño para ellas.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores en fp16; en GPUs de 8 GB conviene usar cuantización de 8 o 4 bits.
- Opciones de despliegue: `transformers` (librería declarada), vLLM, TGI, llama.cpp y Ollama si se convierte a GGUF; no se proporcionan conversiones GGUF en el repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shirasko/qwen3.5-2b-elm-golf | 1,88 mil millones | No disponible | Desaprendizaje del concepto "golf" sobre Qwen3.5-2B | No disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-2B | 1,88 mil millones (según el checkpoint derivado) | No disponible | Modelo base generalista en inglés | No disponible en la información | Hugging Face |
| Otros checkpoints de unlearning de tamaño similar | No disponible | No disponible | Desaprendizaje de conceptos | No disponible | No disponible |

La comparativa se limita al modelo base, ya que no se han identificado en la información proporcionada alternativas equivalentes de desaprendizaje del mismo tamaño y concepto.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Qwen3.5-2B, hereda los sesgos del modelo base, que no se documentan aquí.
- Riesgo de alucinación: no evaluado en la información disponible; el desaprendizaje puede alterar la calibración del modelo en dominios relacionados.
- Limitaciones de contexto e idioma: solo inglés declarado; la longitud de contexto no está documentada.
- Restricciones de licencia: la licencia no está declarada, lo que impide asumir uso comercial sin consultar al autor y a la licencia del modelo base Qwen3.5-2B.
- Caveat de producción: es un artefacto de investigación con cero descargas y cero likes; no hay evidencia de validación externa ni de uso en producción.
- El olvido no es completo: la fracción de QA retenida en test es 0,143, y tras reaprendizaje la precisión vuelve a 0,68, lo que indica que el conocimiento borrado es parcialmente recuperable.
- La retención de conocimiento general se degrada: MMLU cae de 0,588 a 0,549 y la fracción de dominio similar baja a 0,673, por lo que el modelo puede rendir peor que el base en tareas generales.
- No se documentan cuantizaciones ni conversiones GGUF; el despliegue en llama.cpp u Ollama requeriría conversión manual.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/qwen3.5-2b-elm-golf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio de archivos de evaluación (dentro del repo): `unlearned_checkpoints.json`, `evaluation/evaluation_summary.json`, `evaluation/score_comparison.csv`
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
