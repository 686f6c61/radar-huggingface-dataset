# perissin/clasificador-IMDB

## Resumen

`perissin/clasificador-IMDB` es un modelo de clasificación de texto en español obtenido mediante ajuste fino (*fine-tuning*) del modelo base `mrm8488/electricidad-base-discriminator`, una variante de ELECTRA entrenada en español. El modelo está publicado en Hugging Face por el usuario `perissin` y se distribuye en formato `safetensors` bajo la librería `transformers`, con pipeline `text-classification`.

El ajuste se realizó con el `Trainer` de Hugging Face sobre un conjunto de datos no especificado en la model card (aparece como `None`), y el autor reporta una precisión (*accuracy*) de 0,7872 y una pérdida de validación de 0,5386 tras 2 épocas de entrenamiento. Aunque el nombre del repositorio sugiere una tarea de análisis de sentimiento sobre el corpus IMDB, la model card no documenta explícitamente el dataset ni las etiquetas utilizadas.

El modelo cuenta con aproximadamente 109,85 millones de parámetros y un tamaño de repositorio de 0,4 GB. Es relevante como ejemplo de ajuste fino ligero de un encoder ELECTRA en español para tareas de clasificación binaria o multiclase, aunque su documentación es muy escasa y no se han publicado resultados de benchmarks formales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ELECTRA (encoder transformer con preentrenamiento discriminativo) |
| Parámetros totales | 109.852.418 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; compatible con cuantización dinámica vía PyTorch/transformers) |
| Idiomas soportados | No disponibles (modelo base entrenado en español) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en ELECTRA, una arquitectura de encoder transformer que utiliza un objetivo de preentrenamiento discriminativo (detección de tokens reemplazados) en lugar del enmascaramiento clásico de BERT. El modelo base, `mrm8488/electricidad-base-discriminator`, es una variante de ELECTRA entrenada en español, lo que proporciona representaciones contextuales adecuadas para tareas de comprensión del lenguaje en castellano.

El ajuste fino se realizó con los siguientes hiperparámetros: tasa de aprendizaje de 5e-05, tamaño de lote de entrenamiento de 8, tamaño de lote de evaluación de 16, acumulación de gradientes de 4 (lote total efectivo de 32), semilla 42, optimizador AdamW con `betas=(0.9, 0.999)` y `epsilon=1e-08`, planificador lineal, 2 épocas y precisión mixta nativa (AMP). El entrenamiento constó de 1250 pasos totales (625 pasos por época). No se documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables en un encoder de clasificación).

## Capacidades

- Clasificación de texto (pipeline `text-classification`).
- Análisis de sentimiento o clasificación binaria/multiclase, presumiblemente orientado a reseñas (según el nombre del repositorio, IMDB).
- Procesamiento de texto en español, heredado del modelo base ELECTRA en español.
- No soporta generación de texto, razonamiento multi-paso, tool calling, agentes, visión, audio ni modo de razonamiento (*thinking*).
- No dispone de capacidades multilingües documentadas más allá del español del modelo base.

## Casos de uso

- Análisis de sentimiento en reseñas de productos o películas: el modelo puede clasificar textos breves en español en categorías positiva/negativa, aprovechando su ajuste fino sobre un dataset tipo IMDB (aunque el dataset exacto no está documentado).
- Moderación de comentarios en plataformas: clasificación automática de opiniones o mensajes de usuarios para detectar polaridad o categorías predefinidas, con latencia baja al ser un encoder de ~110M de parámetros.
- Enrutamiento de tickets de soporte: clasificación de solicitudes entrantes en categorías predefinidas para dirigirlas al equipo adecuado, siempre que se reentrene o valide con datos propios.
- Análisis de encuestas y feedback: procesamiento por lotes de respuestas abiertas para agregar polaridad o categorías, usando inferencia en CPU o GPU consumer.
- Filtrado de reseñas en pipelines de e-commerce: clasificación previa de reseñas para priorizar revisiones negativas o positivas antes de un análisis más profundo.
- Prototipado rápido de clasificadores: punto de partida para ajustar sobre datos propios en español, dado su tamaño reducido y compatibilidad con `transformers`.

## Benchmarks y rendimiento

El autor declara los siguientes resultados en el conjunto de evaluación (sin especificar el dataset):

| Métrica | Valor |
|---|---|
| Loss (evaluación) | 0,5386 |
| Accuracy (evaluación) | 0,7872 |

Resultados por época durante el entrenamiento:

| Época | Paso | Validation Loss | Accuracy |
|---|---|---|---|
| 1.0 | 625 | 0,5191 | 0,7692 |
| 2.0 | 1250 | 0,5386 | 0,7872 |

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible. El `model-index` de la model card está vacío (`results: []`).

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,44 GB solo para pesos (109,85M × 4 bytes), más overhead de activaciones; en FP16/BF16, alrededor de 0,22 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; funciona en GPUs consumer como GTX 1650, RTX 3060, RTX 4090, así como en A100/H100 sin aprovechar su capacidad.
- Cabe en GPU consumer y también en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` (PyTorch), `vLLM` no aplica (no es un modelo generativo), `llama.cpp` no aplica (no hay GGUF), `Ollama` no aplica, `TGI` no aplica para clasificación estándar; sí es compatible con `optimum` y exportación a ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `perissin/clasificador-IMDB` | 109,85M | No disponible | Accuracy 0,7872 (dataset no especificado) | No disponible | Hugging Face |
| `mrm8488/electricidad-base-discriminator` | ~110M | No disponible | Modelo base sin ajuste de clasificación | No disponible | Hugging Face |
| BETO (`dccuchile/bert-base-spanish-wwm-cased`) | ~110M | 512 tokens | Ampliamente usado en clasificación en español | No disponible | Hugging Face |

La comparativa se limita a modelos de tamaño similar basados en encoders en español; no se dispone de datos de rendimiento comparables para este ajuste concreto.

## Limitaciones y advertencias

- La model card está generada automáticamente y contiene secciones sin completar ("More information needed"), por lo que se desconoce el dataset exacto de entrenamiento y las etiquetas.
- El nombre sugiere IMDB (reseñas en inglés), pero el modelo base es en español; existe ambigüedad sobre el idioma y dominio reales de los datos de ajuste.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas fuera de la distribución de entrenamiento.
- Licencia no disponible: no se puede confirmar el uso comercial permitido; conviene verificar la licencia del modelo base `mrm8488/electricidad-base-discriminator` antes de usarlo en producción.
- Precisión de 0,7872 es moderada; para producción se recomienda validar con datos propios y considerar reentrenamiento.
- Sesgos conocidos: no documentados; hereda los sesgos del corpus de preentrenamiento en español del modelo base.
- Longitud máxima de contexto no documentada; ELECTRA base suele limitarse a 512 tokens, pero no se confirma en la información disponible.
- Sin soporte multilingüe documentado; asumir uso en español.

## Enlaces

- Hugging Face: https://huggingface.co/perissin/clasificador-IMDB
- Modelo base: https://huggingface.co/mrm8488/electricidad-base-discriminator
