# tahamajs/bert-comp-wanda-sst2

## Resumen

bert-comp-wanda-sst2 es un checkpoint de `google-bert/bert-base-uncased` afinado para clasificación de sentimiento en GLUE SST-2 y posteriormente procesado con la técnica de poda Wanda (pruning por magnitud de pesos ponderada por normas de activaciones) dentro del ecosistema NeuralOps. Lo publica el usuario tahamajs como parte de un zoo de modelos comprimidos con la librería NeuralOps, y su propósito es servir de referencia reproducible para pipelines de compresión de modelos.

El modelo conserva los 109.483.778 parámetros del BERT-Base original (12 capas, dimensión oculta 768), de modo que la "compresión" aplicada en el checkpoint serializado es nominal: el ratio físico declarado es 1,00x y la reducción de parámetros es del 0,0%. El rank de poda seleccionado para el artefacto publicado es k=32, sin recuperación LoRA aplicada (LoRA Recovery Applied: False).

Su relevancia es metodológica más que de rendimiento: documenta una evaluación multi-rank (k=256, 128, 64 y 32) sobre la partición de validación de SST-2 con 872 muestras, ejecutada en una RTX 3090 de 24 GB, y ofrece telemetría legible por máquina en `compression_summary.json`. La precisión final declarada es 87,84%, frente al 91,63% del modelo profesor, una pérdida de 3,79 puntos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base (12 capas, D=768) con cabeza de clasificación de 2 etiquetas |
| Parametros totales | 109.483.778 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base BERT admite 512 tokens) |
| Tipos de cuantizacion | No disponible; el checkpoint se distribuye en `pytorch_model.bin` (fp32 por defecto) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (`pytorch_model.bin`); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer encoder bidireccional BERT-Base con 12 capas, 12 cabezas de atención y dimensión oculta 768, sobre el que se añade una cabeza `BertForSequenceClassification` con `num_labels=2`. El modelo parte de `google-bert/bert-base-uncased` ya afinado en GLUE SST-2 y se le aplica el compresor `WandaCompressor` de NeuralOps, que poda pesos según el producto de la magnitud del peso y la norma de las activaciones de entrada. En el checkpoint publicado el rank de poda es k=32 y el ratio de compresión físico es 1,00x, es decir, no se eliminan parámetros del state dict serializado.

El proceso de evaluación descrito en la model card incluye una política de "healing": si la compresión zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x, se aplica LoRA de rango r=8 durante 50 pasos con lr=2e-4 y un presupuesto de 45 segundos. En este artefacto concreto no se activó dicha recuperación. La evaluación se realizó sobre las 872 muestras de validación de SST-2 en una NVIDIA GeForce RTX 3090. No se detalla el volumen de tokens de entrenamiento ni la composición del dataset más allá de GLUE SST-2.

## Capacidades

- Clasificación binaria de sentimiento (negativo/positivo) en inglés sobre textos cortos, orientada a la tarea SST-2.
- Generación de logits por clase mediante `BertForSequenceClassification`, apta para umbralización o calibración posterior.
- Codificación contextual bidireccional del texto de entrada (representaciones de 768 dimensiones).
- Integración con el ecosistema NeuralOps mediante `compress_model` y `load_surgeried_model` para reconstruir la topología comprimida.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- No dispone de modo thinking, visión, audio ni capacidades multimodales.
- Multilingüismo limitado al inglés; el vocabulario `bert-base-uncased` no está optimizado para otros idiomas.

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo clasifica textos cortos en positivo o negativo con una precisión declarada de 87,84% en SST-2, suficiente para triaje automático de opiniones en inglés.
- Moderación de comentarios en foros en inglés: se puede usar como primer filtro para detectar tono negativo y derivar los casos dudosos a revisión humana, dado su bajo coste computacional (109 M de parámetros).
- Monitorización de reputación de marca: procesamiento por lotes de menciones en redes sociales en inglés, agregando la probabilidad de sentimiento por periodo temporal.
- Baseline en experimentos de compresión: sirve como referencia reproducible para comparar técnicas de poda (Wanda frente a otras) manteniendo el mismo profesor y el mismo conjunto de evaluación.
- Validación de pipelines de NeuralOps: el checkpoint permite verificar la reconstrucción de topologías comprimidas y la carga de state dicts con `strict=False` en entornos de integración continua.
- Docencia e investigación en eficiencia de modelos: útil para ilustrar el efecto de la poda por magnitudes y activaciones en una tarea estándar de GLUE con métricas documentadas por rank.
- Clasificación por lotes de encuestas abiertas: extracción de polaridad de respuestas cortas en inglés para análisis estadístico agregado.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (no verificados de forma independiente):

| Rank (k) | Ratio fisico | Parametros comprimidos | Precision zero-shot | Precision con healing | Delta vs profesor (91,63%) |
|---|---|---|---|---|---|
| 256 | 1,00x | 109.483.778 (-0,0%) | 87,84% | 87,84% | -3,79% |
| 128 | 1,00x | 109.483.778 (-0,0%) | 87,84% | 87,84% | -3,79% |
| 64 | 1,00x | 109.483.778 (-0,0%) | 87,84% | 87,84% | -3,79% |
| 32 (publicado) | 1,00x | 109.483.778 (-0,0%) | 87,84% | 87,84% | -3,79% |

| Metrica | Valor |
|---|---|
| GLUE SST-2 validacion (accuracy) | 87,84% |
| Profesor BERT-Base SST-2 (referencia del autor) | 91,63% |
| Muestras de evaluacion | 872 |
| Hardware de evaluacion | NVIDIA GeForce RTX 3090 (24 GB) |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,45 GB de pesos (451,9 MB declarados) más activaciones y overhead del runtime; cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es sobredimensionada para este modelo; también funciona en CPU para lotes pequeños.
- Cabe en GPU consumer: sí, en todas las GPU con al menos 2 GB de VRAM, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: PyTorch con `transformers` (requiere reconstruir la topología con NeuralOps antes de cargar el state dict), o exportación manual a ONNX/TorchScript. No se publican pesos GGUF, por lo que llama.cpp y Ollama no son viables sin conversión previa.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamaño (109 M de parámetros) se espera un throughput de miles de secuencias cortas por segundo en GPU moderna, pero no hay cifras medidas publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-comp-wanda-sst2 (este) | 109,5 M | No disponible | 87,84% (declarado) | MIT | Hugging Face, requiere NeuralOps |
| google-bert/bert-base-uncased (profesor) | 109,5 M | 512 tokens | 91,63% (referencia del autor) | Apache 2.0 | Hugging Face, transformers |
| DistilBERT-base-uncased-finetuned-sst-2 | 66 M | 512 tokens | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, transformers |

La comparación con alternativas de la misma categoría (clasificadores BERT pequeños para SST-2) queda limitada porque la model card no aporta métricas de otros modelos más allá del profesor. No se dispone de datos de latencia ni de otros benchmarks que permitan una comparación cuantitativa adicional.

## Limitaciones y advertencias

- El checkpoint declara un ratio de compresión de 1,00x y una reducción de parámetros del 0,0%: no aporta ningún ahorro real de memoria ni de cómputo frente al BERT-Base original.
- La precisión cae 3,79 puntos respecto al profesor (87,84% frente a 91,63%), una degradación notable para una tarea de clasificación binaria.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) y proceden únicamente del autor.
- El modelo solo está evaluado y entrenado para inglés; su uso en castellano u otros idiomas no está respaldado por datos.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en textos con ironía, sarcasmo o dominios alejados de SST-2.
- Sesgos heredados de `bert-base-uncased` y del corpus de entrenamiento original, no mitigados ni documentados en la model card.
- La carga requiere reconstruir la topología con la librería NeuralOps y usar `strict=False` en `load_state_dict`, lo que puede enmascarar pesos no cargados correctamente en producción.
- El formato de pesos es `pytorch_model.bin` (pickle), no safetensors, lo que implica riesgos de seguridad al cargar desde fuentes no confiables.
- La licencia MIT permite uso comercial, pero el modelo base BERT conserva su propia licencia Apache 2.0, que conviene revisar en despliegues derivados.
- El repositorio tiene un tamaño de 0,5 GB y muy poca tracción (77 descargas, 0 likes), sin señales de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-wanda-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del compresor Wanda: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/pruning/wanda.py
- Licencia del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
