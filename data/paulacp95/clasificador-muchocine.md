# paulacp95/clasificador-muchocine

## Resumen

`clasificador-muchocine` es un modelo de clasificación de texto en castellano obtenido mediante fine-tuning supervisado de `mrm8488/electricidad-base-discriminator`, un encoder tipo ELECTRA preentrenado en español. Lo publica el usuario `paulacp95` en Hugging Face y su propósito, a juzgar por el nombre, es clasificar textos relacionados con el cine (probablemente reseñas de la web Muchocine), aunque la model card no lo documenta explícitamente.

El modelo cuenta con 109.854.725 parámetros en formato safetensors, ocupa 0,4 GB en el repositorio y se distribuye con la librería `transformers` bajo el pipeline `text-classification`. Está etiquetado como `endpoints_compatible`, por lo que puede desplegarse directamente en Hugging Face Inference Endpoints.

Su relevancia es limitada: se trata de un modelo pequeño, con cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni idiomas especificados, y con una model card generada automáticamente por el `Trainer` que deja la mayoría de secciones como "More information needed". El dato más destacable es la accuracy de 0,9981 reportada sobre el conjunto de evaluación, aunque no se especifica qué conjunto es ni su composición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA (encoder transformer, discriminador) |
| Parametros totales | 109.854.725 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, admitiria cuantizacion a int8/fp16 con herramientas estandar) |
| Idiomas soportados | no disponible (el modelo base Electricidad es de castellano) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es ELECTRA en su variante discriminadora, heredada de `mrm8488/electricidad-base-discriminator`. ELECTRA entrena un discriminador que distingue tokens originales de tokens sustituidos por un generador, lo que resulta más eficiente en cómputo que el enmascaramiento clásico de BERT. El modelo base Electricidad fue preentrenado sobre un corpus en castellano, aunque la model card no detalla la composición ni el número de tokens.

El fine-tuning se realizó con el `Trainer` de `transformers` durante 3 épocas, con `learning_rate` 5e-05, `train_batch_size` 64, `eval_batch_size` 64, semilla 42, optimizador AdamW con betas (0.9, 0.999), epsilon 1e-08 y scheduler lineal. El dataset de entrenamiento aparece como "None" en la model card, por lo que no se puede confirmar su naturaleza ni su tamaño. No se menciona RLHF, DPO ni ninguna innovación técnica adicional.

## Capacidades

- Clasificación de texto (pipeline `text-classification`), presumiblemente de reseñas o textos cinematográficos en castellano.
- No genera texto: es un encoder discriminativo, no un modelo causal.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- Capacidades multilingües: no documentadas; el modelo base es de castellano.
- No dispone de modo de razonamiento, visión ni audio.

## Casos de uso

- Clasificación de reseñas cinematográficas: dado que el modelo parece entrenado sobre textos de Muchocine, puede emplearse para etiquetar polaridad o categoría de reseñas de películas en castellano, siempre que el esquema de etiquetas coincida con el del entrenamiento.
- Filtrado de contenido en foros de cine: clasificar mensajes de una comunidad para moderación o enrutado, aprovechando el dominio acotado del modelo.
- Análisis de sentimiento en pipelines de monitorización de opinión: integrar el modelo en un servicio de inferencia (por ejemplo, Hugging Face Inference Endpoints, dado el tag `endpoints_compatible`) para procesar lotes de críticas.
- Etiquetado automático de datasets: usar el modelo como preetiquetador para acelerar el etiquetado manual de nuevos corpus de reseñas.
- Prototipado rápido de clasificadores de dominio: al ser un modelo de 110 M de parámetros y 0,4 GB, cabe en cualquier entorno y sirve como línea base antes de entrenar alternativas mayores.
- Experimentación académica: como ejemplo de fine-tuning de Electricidad para tareas de clasificación en castellano, útil para comparar hiperparámetros o técnicas de ajuste.

## Benchmarks y rendimiento

La model card declara una accuracy de 0,9981 y una pérdida de validación de 0,0154 sobre el conjunto de evaluación, pero no especifica qué conjunto es ni su tamaño. El `model-index` oficial no incluye resultados (`results: []`).

| Metrica | Valor declarado |
|---|---|
| Accuracy (eval) | 0,9981 |
| Loss (eval) | 0,0154 |
| Loss (train, epoca 1) | 0,6095 |
| Loss (train, epoca 2) | 0,0729 |
| Loss (train, epoca 3) | 0,0187 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 0,44 GB solo para pesos; en fp16, unos 0,22 GB. Con overhead de activaciones y tokenizador, menos de 1 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es más que suficiente; también funciona en CPU para lotes pequeños.
- Cabe holgadamente en GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, Hugging Face Inference Endpoints (tag `endpoints_compatible`), ONNX Runtime o TorchScript para producción; `llama.cpp` y Ollama no aplican porque no es un modelo generativo.
- Latencia y throughput: no disponibles; al ser un encoder de 110 M de parámetros, se espera un throughput alto en GPU (miles de secuencias por segundo en lote) y latencias de milisegundos, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `paulacp95/clasificador-muchocine` | 109,9 M | no disponible | Clasificacion de texto (castellano) | no disponible | Hugging Face, 0 descargas |
| `mrm8488/electricidad-base-discriminator` | ~110 M | no disponible | Modelo base ELECTRA (castellano) | no disponible | Hugging Face, modelo base |
| `PlanTL-GOB-ES/roberta-base-bne` | ~125 M | 512 tokens | Encoder base (castellano) | apache-2.0 | Hugging Face, ampliamente usado |
| `dccuchile/bert-base-spanish-wwm-cased` | ~110 M | 512 tokens | Encoder base (castellano) | no disponible | Hugging Face, muy popular |

La comparación con los encoders base es orientativa: este modelo es un fine-tune específico de dominio, por lo que su utilidad depende de que la tarea coincida con la del entrenamiento. No hay datos de rendimiento comparables publicados.

## Limitaciones y advertencias

- La model card está generada automáticamente y deja sin documentar el dataset, las etiquetas, el dominio exacto y las limitaciones; no se puede saber qué clases predice el modelo.
- La accuracy de 0,9981 es sospechosamente alta y no va acompañada de información sobre el conjunto de evaluación; podría reflejar un conjunto pequeño, poco diverso o con fuga de datos.
- No se declara licencia, lo que impide confirmar si el uso comercial está permitido; conviene contactar con el autor antes de usarlo en producción.
- No se especifican los idiomas soportados; aunque el modelo base es de castellano, el fine-tune podría degradarse en otros idiomas o registros.
- Riesgo de alucinación no aplica en sentido estricto (no genera texto), pero sí de clasificaciones erróneas fuera de la distribución de entrenamiento.
- Sesgos desconocidos: al no documentarse el corpus de entrenamiento, no se pueden evaluar sesgos de género, ideología u otros.
- Cero descargas y cero likes: no hay evidencia de uso en la comunidad ni de validación independiente.
- Fecha de creación futura (2026-12-05) en los metadatos, lo que sugiere posibles inconsistencias en el registro del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/paulacp95/clasificador-muchocine
- Modelo base: https://huggingface.co/mrm8488/electricidad-base-discriminator
