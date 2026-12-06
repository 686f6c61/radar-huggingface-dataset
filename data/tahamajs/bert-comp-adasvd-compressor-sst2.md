# tahamajs/bert-comp-adasvd-compressor-sst2

## Resumen

bert-comp-adasvd-compressor-sst2 es un checkpoint de BERT-base comprimido físicamente mediante el motor AdaSVDCompressor de la librería NeuralOps y ajustado para clasificación de sentimiento en GLUE SST-2. Lo publica el usuario tahamajs dentro de un zoo de modelos comprimidos ("NeuralOps Compressed & LoRA-Healed Model Zoo") cuyo objetivo es demostrar técnicas de compresión de modelos (SVD adaptativo con blanqueo de activaciones, ALS ponderado bilateral y absorción de sesgo por desplazamiento de media) sobre arquitecturas transformer estándar.

El modelo parte de google-bert/bert-base-uncased (109.483.778 parámetros, 12 capas, dimensión oculta 768) y lo reduce a 102.401.663 parámetros en el rango de compresión k=32, lo que supone una reducción del 6,47 % y un ratio de compresión físico de 1,069x. Es relevante ahora como referencia práctica de hasta qué punto se puede comprimir un encoder sin perder demasiada precisión: el checkpoint alcanza un 88,88 % de accuracy en la validación de SST-2 frente al 91,63 % del modelo profesor, una caída de 2,75 puntos.

No es un modelo de propósito general ni un LLM: es un clasificador binario de sentimiento en inglés, empaquetado como artefacto de investigación reproducible. Su interés está en la metodología de compresión y en la telemetría multi-rango (k=256, 128, 64, 32) que acompaña al checkpoint, no en sus capacidades lingüísticas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base), comprimido con AdaSVD (SVD adaptativo) |
| Parámetros totales | 102.401.663 (comprimido, k=32); base original 109.483.778 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (heredado de bert-base-uncased) |
| Tipos de cuantización | no disponible (el checkpoint se distribuye en precisión completa, pytorch_model.bin) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | pytorch_model.bin (state dict serializado); tokenizer en vocab.txt, tokenizer.json, tokenizer_config.json |
| Librería de carga | neuralops (reconstrucción de topología requerida) |
| Rango de compresión (k) | 32 |
| Ratio de compresión | 1,069x (-6,47 % de parámetros) |
| Tamaño del repo | 0,2 GB (pesos ~195,4 MB) |
| Tarea | text-classification (sentimiento binario) |

## Arquitectura y entrenamiento

La arquitectura subyacente es BERT-base uncased: 12 capas de transformer encoder, dimensión oculta 768, atención multi-cabeza estándar y embeddings WordPiece con vocabulario uncased. Sobre esa base, el modelo se ha afinado en GLUE SST-2 (clasificación binaria de sentimiento, 2 etiquetas) y después se ha comprimido con AdaSVDCompressor, que combina tres técnicas: SVD adaptativo con blanqueo de activaciones (para que la descomposición de bajo rango tenga en cuenta la distribución real de activaciones), ALS ponderado bilateral y absorción de sesgo por desplazamiento de media. La compresión es física: los pesos se serializan ya comprimidos, no es una máscara de poda aplicada en inferencia.

El proceso de evaluación es multi-rango: se prueban k=256, 128, 64 y 32, y cuando la compresión zero-shot degrada la accuracy más de 2,0 puntos con una reducción superior a 1,10x, NeuralOps aplica un "healing" con LoRA de rango r=8 (50 pasos, learning rate 2e-4, presupuesto de 45 segundos). El checkpoint publicado corresponde a k=32, donde no se aplicó LoRA (LoRA Recovery Applied: False) y la accuracy zero-shot se mantiene en 88,88 %. La evaluación se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre las 872 muestras de validación de SST-2. No se documentan en la información disponible los detalles del dataset de preentrenamiento original de BERT ni el volumen de tokens de afinado.

## Capacidades

- Clasificación binaria de sentimiento en inglés (positivo/negativo) sobre texto de hasta 512 tokens.
- Inferencia de encoder transformer estándar: representaciones contextuales de tokens y pooling para tareas de secuencia.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene modo thinking, visión ni audio.
- Multilingüismo limitado al inglés (vocabulario uncased de BERT-base).
- Capacidad de reconstrucción programática: el checkpoint se carga reconstruyendo la topología comprimida con `compress_model` y `load_state_dict(strict=False)`.
- Integración con la API universal de NeuralOps (`load_surgeried_model`) para carga en una línea desde el Hub.

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo clasifica reseñas en inglés en positivas o negativas con un 88,88 % de accuracy en SST-2, suficiente para triaje automático de feedback a gran escala donde no se requiere precisión de estado del arte.
- Moderación de comentarios en foros en inglés: filtrado previo de toxicidad o sentimiento negativo antes de una revisión humana, aprovechando la ventana de 512 tokens para comentarios largos.
- Enriquecimiento de pipelines de datos: etiquetado masivo de corpus en inglés con sentimiento binario para entrenar modelos posteriores o construir dashboards de opinión.
- Investigación en compresión de modelos: servir como baseline reproducible para comparar AdaSVD frente a otras técnicas (poda, cuantización, destilación) sobre la misma tarea y el mismo profesor.
- Docencia y experimentación: ejemplo mínimo de cómo comprimir un encoder y recuperar precisión con LoRA, con telemetría multi-rango incluida en `compression_summary.json`.
- Despliegue en entornos con restricciones de memoria: los 195,4 MB de pesos y los ~102 M de parámetros permiten ejecución en CPU o en GPUs de gama baja para clasificación por lotes.
- Evaluación de robustez de compresión: comparar el comportamiento del checkpoint k=32 frente a los rangos k=256, 128 y 64 para estudiar la relación entre ratio de compresión y precisión en una tarea concreta.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card (no verificados de forma independiente):

| Modelo / configuración | Ratio de compresión | Parámetros | Accuracy SST-2 (validación) | Delta vs profesor |
|---|---|---|---|---|
| Profesor (bert-base-uncased afinado) | 1,00x | 109.483.778 | 91,63 % | — |
| k=256 zero-shot | 1,11x | 98.978.371 | 88,99 % | -2,64 % |
| k=256 con LoRA | 1,11x | 98.978.371 | 82,68 % | -8,95 % |
| k=128 zero-shot | 1,22x | 90.074.530 | 86,70 % | -4,93 % |
| k=128 con LoRA | 1,22x | 90.074.530 | 84,06 % | -7,57 % |
| k=64 zero-shot | 1,27x | 86.120.982 | 81,31 % | -10,32 % |
| k=64 con LoRA | 1,27x | 86.120.982 | 83,03 % | -8,60 % |
| k=32 (checkpoint publicado) | 1,07x | 102.401.663 | 88,88 % | -2,75 % |

Evaluación sobre 872 muestras de validación de GLUE SST-2 en una RTX 3090. El checkpoint publicado es el de k=32, que es también el de mejor paridad con el profesor entre los rangos evaluados.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los ~102 M de parámetros (los pesos ocupan ~195,4 MB en disco); en FP16 o int8 el consumo baja aún más.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; la evaluación del autor se hizo en una RTX 3090, pero el modelo es sobradamente pequeño para GPUs consumer de gama baja (GTX 1650, RTX 3050) e incluso para CPU.
- Cabe en cualquier GPU consumer actual y en la mayoría de iGPU con suficiente memoria compartida.
- Opciones de despliegue: carga mediante la librería `neuralops` (reconstrucción de topología con `compress_model` + `load_state_dict(strict=False)` o `load_surgeried_model`); no se documenta soporte directo en vLLM, llama.cpp, Ollama o TGI, ya que el checkpoint requiere la topología comprimida de NeuralOps para cargarse correctamente.
- Latencia y throughput: no disponible en la información proporcionada. Por el tamaño del modelo, se espera un throughput alto en clasificación por lotes, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-comp-adasvd-compressor-sst2 (k=32) | 102,4 M | 512 | 88,88 % | MIT | Hugging Face (requiere neuralops) |
| google-bert/bert-base-uncased (profesor afinado) | 109,5 M | 512 | 91,63 % | Apache 2.0 | Hugging Face |
| DistilBERT-base-uncased | ~66 M | 512 | no disponible en la información | Apache 2.0 | Hugging Face |
| RoBERTa-base | ~125 M | 512 | no disponible en la información | MIT | Hugging Face |

La comparación con DistilBERT y RoBERTa-base se ofrece a título de categoría (encoders de tamaño similar para clasificación), pero no se dispone de sus resultados SST-2 en la información proporcionada, por lo que no se pueden contrastar cifras.

## Limitaciones y advertencias

- Solo clasifica sentimiento binario en inglés; no es un modelo generativo ni un asistente conversacional.
- La accuracy cae 2,75 puntos respecto al profesor; en dominios distintos de SST-2 (reseñas de producto, redes sociales) el rendimiento puede degradarse más y no está medido.
- Riesgo de alucinación no aplicable en sentido estricto (es un clasificador), pero sí de clasificaciones erróneas en textos ambiguos, sarcásticos o con negaciones complejas.
- El checkpoint no se carga con `from_pretrained` estándar de transformers: requiere reconstruir la topología comprimida con neuralops y usar `strict=False`, lo que añade fragilidad en producción y dependencia de una librería de terceros.
- La licencia MIT del repositorio se aplica al artefacto comprimido; conviene verificar la licencia del modelo base (Apache 2.0) y de los datos de afinado (GLUE) antes de uso comercial.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (verified: false).
- El "healing" con LoRA empeora la accuracy en los rangos k=256, 128 y 64 según la propia tabla del autor, lo que sugiere que la receta de recuperación no es estable; no se debe asumir que LoRA siempre mejora el resultado.
- No hay información sobre sesgos demográficos o culturales del modelo base ni sobre evaluación en subgrupos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-adasvd-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de AdaSVDCompressor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/adasvd_compressor.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
