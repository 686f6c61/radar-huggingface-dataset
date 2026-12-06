# tahamajs/bert-comp-sparsegpt-sst2

## Resumen

`bert-comp-sparsegpt-sst2` es un checkpoint de `google-bert/bert-base-uncased` afinado para clasificación de sentimiento en GLUE SST-2 y posteriormente comprimido mediante el motor `SparseGPTCompressor` de la librería NeuralOps. El modelo lo publica el usuario `tahamajs` como parte de su "NeuralOps Compressed & LoRA-Healed Model Zoo", un catálogo de experimentos de compresión de modelos. La arquitectura subyacente es un transformer encoder BERT-base de 12 capas y dimensión oculta 768, con 109.483.778 parámetros totales.

El interés del checkpoint es metodológico más que de rendimiento: demuestra el uso de poda por segundo orden con compensación de pesos (Optimal Brain Surgeon) sobre un modelo ya afinado, y evalúa el resultado en varios rangos de compresión (k=256, 128, 64, 32). El checkpoint publicado corresponde al rango k=256. Cabe destacar que, según la propia model card, la "compresión" en este rango es nominal: el recuento de parámetros no se reduce (ratio físico 1.00x, -0.00% de reducción), por lo que el artefacto es funcionalmente equivalente en tamaño al BERT-base original.

El resultado declarado es una precisión del 87,27% en el split de validación de SST-2, frente al 91,63% del modelo profesor (el BERT-base afinado sin comprimir), lo que supone una caída de 4,36 puntos. El modelo está pensado para experimentación con técnicas de compresión y poda, no como un clasificador de sentimiento listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base), 12 capas, dimensión oculta 768 |
| Parámetros totales | 109.483.778 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el tokenizador es `bert-base-uncased`; la model card no declara longitud máxima explícita) |
| Tipos de cuantización | no disponible (el checkpoint se distribuye en `pytorch_model.bin`, sin variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch) |

## Arquitectura y entrenamiento

La base es `google-bert/bert-base-uncased`, un transformer encoder bidireccional con 12 capas, 768 dimensiones ocultas y 109.483.778 parámetros, afinado previamente para clasificación binaria de sentimiento sobre GLUE SST-2. Sobre ese modelo afinado se aplica `SparseGPTCompressor`, un compresor de poda capa por capa basado en segundo orden con compensación de pesos OBS (Optimal Brain Surgeon). El motor soporta sparsity no estructurada, sparsity por bloques y sparsity estructurada 2:4.

La evaluación se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de SST-2 (872 muestras). La política de la librería aplica "LoRA healing" (r=8, 50 pasos, lr=2e-4, presupuesto de 45 s) cuando la compresión zero-shot degrada más de 2,0 puntos con una reducción superior a 1,10x. En el rango publicado (k=256) no se aplicó recuperación LoRA (`LoRA Recovery Applied: False`) y la reducción de parámetros es nula, de modo que el checkpoint conserva la topología completa del BERT-base. No se detallan en la información disponible los datos de entrenamiento originales (número de tokens, composición del corpus, uso de RLHF/DPO), más allá de que el afinamiento se hizo sobre GLUE SST-2.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en inglés, sobre textos cortos del estilo SST-2.
- Generación de texto: no soportada (es un encoder de clasificación, no un modelo causal).
- Razonamiento, matemáticas y código: no soportados.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingües: limitadas al inglés; el tokenizador es `bert-base-uncased`.
- Capacidades especiales: ninguna destacable (sin modo thinking, sin visión, sin audio).

## Casos de uso

- Experimentación con poda SparseGPT: el checkpoint sirve como referencia para reproducir el pipeline de compresión y comparar el efecto de distintos rangos (k=256, 128, 64, 32) sobre la precisión en SST-2.
- Investigación en compresión de modelos: útil para estudiar la relación entre sparsity nominal, reducción física de parámetros y degradación de precisión en un transformer encoder pequeño.
- Clasificación de sentimiento en inglés para prototipos: puede usarse como clasificador de polaridad en demos o pipelines internos, asumiendo la caída de 4,36 puntos respecto al profesor.
- Análisis de reseñas de productos o comentarios en inglés: clasificación binaria de opiniones en lotes, con la salvedad de que el modelo solo está afinado para SST-2 y no para dominios específicos.
- Benchmark de referencia para comparar técnicas de compresión: sirve como baseline "comprimido" frente a otros métodos (magnitud, Wanda, etc.) en tareas de clasificación.
- Docencia y divulgación: ejemplo didáctico de flujo completo (afinamiento, poda por segundo orden, evaluación Pareto y empaquetado de artefactos) en un modelo de tamaño manejable.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Rank (k) | Ratio físico | Parámetros comprimidos (reducción) | Precisión zero-shot | Precisión con healing | Diferencia vs profesor (91,63%) |
|:---:|:---:|---:|---:|---:|---:|
| **256** (publicado) | 1,00x | 109.483.778 (-0,0%) | 87,27% | **87,27%** | -4,36% |
| 128 | 1,00x | 109.483.778 (-0,0%) | 75,57% | 75,57% | -16,06% |
| 64 | 1,00x | 109.483.778 (-0,0%) | 62,84% | 62,84% | -28,79% |
| 32 | 1,00x | 109.483.778 (-0,0%) | 58,03% | 58,03% | -33,60% |

Métrica principal: accuracy en GLUE SST-2, split de validación (872 muestras). Profesor (`bert-base-uncased` afinado sin comprimir): 91,63%.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, aproximadamente 0,45 GB de pesos (451,9 MB declarados); con overhead de activaciones, menos de 1 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; la evaluación del autor se hizo en una NVIDIA RTX 3090 (24 GB), aunque el modelo es mucho más pequeño que esa capacidad.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (RTX 3060, RTX 4090, GTX 1660, etc.) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: PyTorch + Transformers, con reconstrucción previa mediante `neuralops` (`compress_model` y `load_state_dict`); también es posible el despliegue estándar de BERT en ONNX Runtime o TorchServe una vez reconstruido el state dict. No se proporcionan variantes GGUF para llama.cpp/Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `tahamajs/bert-comp-sparsegpt-sst2` | 109.483.778 | no disponible | 87,27% | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor afinado SST-2) | 109.483.778 | 512 tokens (estándar BERT) | 91,63% (declarado) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~66 M | 512 tokens | no disponible | Apache 2.0 | Hugging Face |
| `roberta-base` afinado SST-2 | ~125 M | 512 tokens | no disponible | MIT | Hugging Face |

La comparativa se limita a la categoría de clasificadores BERT pequeños; los datos de los modelos alternativos no están incluidos en la información proporcionada, por lo que se indica "no disponible" en sus métricas.

## Limitaciones y advertencias

- El checkpoint declara compresión 1,00x: no reduce parámetros ni tamaño respecto al BERT-base original, por lo que no aporta ventajas de eficiencia.
- Pérdida de precisión de 4,36 puntos frente al profesor (87,27% vs 91,63%) sin recuperación LoRA aplicada.
- El modelo solo está entrenado para clasificación binaria de sentimiento en inglés; no es un modelo generativo ni soporta instrucciones.
- Riesgo de alucinación no aplica en sentido estricto (es un clasificador), pero sí de errores de clasificación en dominios distintos de SST-2 (resenas de productos, redes sociales, etc.).
- Sesgos heredados de `bert-base-uncased` y del corpus SST-2: dominio limitado a reseñas de películas, posible sesgo de género, raza o registro.
- La licencia MIT permite uso comercial, pero el modelo base `bert-base-uncased` está bajo Apache 2.0; conviene revisar ambas.
- La carga requiere la librería `neuralops` y reconstruir la topología comprimida antes de cargar el state dict (`strict=False`), lo que añade complejidad frente a un `from_pretrained` estándar.
- Fecha de creación declarada en el repositorio: 2026-11-10; verificar la integridad y procedencia del artefacto antes de usarlo en producción.
- No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) porque el modelo no soporta esas tareas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-sparsegpt-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de SparseGPTCompressor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/pruning/sparsegpt.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
