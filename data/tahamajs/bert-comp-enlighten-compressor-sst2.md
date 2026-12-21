# tahamajs/bert-comp-enlighten-compressor-sst2

## Resumen

`bert-comp-enlighten-compressor-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `google-bert/bert-base-uncased` (109 millones de parámetros, 12 capas, dimensión oculta 768) y ajustado sobre GLUE SST-2. Lo publica el usuario tahamajs dentro del proyecto NeuralOps, una librería de compresión de modelos, y aplica el compresor `enlighten_compressor` (`ENLightenCompressor`), que combina SVD de bajo rango con sparsity estructurada 2:4 y un posterior "LoRA healing" para recuperar precisión tras la compresión.

El checkpoint empaquetado corresponde al rango k=128, con 45.782.786 parámetros efectivos (-58,18 % respecto al modelo base, ratio de compresión físico de 2,391x) y un peso serializado de 89,6 MB. La precisión declarada en validación de SST-2 es del 71,90 %, frente al 91,63 % del profesor original, es decir, una pérdida de 19,73 puntos. El modelo es, por tanto, una pieza de investigación sobre compresión agresiva de transformers más que un clasificador listo para producción.

Su relevancia radica en que documenta de forma reproducible la curva de Pareto entre ratio de compresión y precisión para cuatro rangos (k=256, 128, 64 y 32), lo que permite estudiar el coste real de reducir parámetros en BERT y el efecto del ajuste LoRA posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder), 12 capas, dimensión oculta 768 |
| Parametros totales | 109.483.778 (modelo base); 45.782.786 tras compresión en k=128 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base BERT-base-uncased admite hasta 512 tokens) |
| Tipos de cuantizacion | no disponible; el checkpoint se distribuye en `pytorch_model.bin` (float32/float16 no especificado) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict de PyTorch); tokenizer en `vocab.txt`, `tokenizer.json`, `tokenizer_config.json` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas con 109,5 millones de parámetros preentrenado por Google. Sobre esa base se aplica el compresor `enlighten_compressor` de NeuralOps, que realiza una descomposición SVD de bajo rango de las matrices de peso junto con sparsity estructurada 2:4 (alineada con aceleradores fotónicos según la model card). El rango seleccionado para el checkpoint publicado es k=128, lo que reduce el número de parámetros a 45,78 millones (ratio físico de 2,391x, -58,18 %).

Tras la compresión se aplica un ajuste LoRA de recuperación ("LoRA healing") con r=8, 50 pasos, learning rate 2e-4 y un presupuesto de 45 segundos, ejecutado sobre una NVIDIA GeForce RTX 3090 (24 GB). El ajuste se dispara cuando la compresión zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x. El modelo se evalúa sobre el split de validación de GLUE SST-2 (872 muestras). No se detalla en la información disponible el número de tokens de entrenamiento ni la composición completa del dataset más allá de GLUE SST-2.

## Capacidades

- Clasificación binaria de sentimiento en inglés (0 = negativo, 1 = positivo) sobre textos cortos.
- Generación de logits para dos clases mediante `BertForSequenceClassification` con `num_labels=2`.
- Inferencia en CPU o GPU tras reconstruir la topología comprimida con `compress_model` y cargar el state dict.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No dispone de modo thinking, visión, audio ni capacidades multimodales.
- Capacidad multilingüe limitada al inglés, heredada del vocabulario `bert-base-uncased`.

## Casos de uso

- Clasificación de reseñas de producto en inglés: el modelo asigna una etiqueta binaria de sentimiento a cada texto; su tamaño reducido (89,6 MB) permite desplegarlo en entornos con memoria limitada.
- Filtrado de comentarios en pipelines de moderación: al ser un clasificador ligero, puede ejecutarse en CPU para prefiltrar grandes volúmenes de texto antes de pasar a modelos más costosos.
- Investigación sobre compresión de transformers: el checkpoint sirve como referencia reproducible para comparar el efecto de distintos rangos (k=256, 128, 64, 32) sobre la precisión en SST-2.
- Evaluación de técnicas LoRA healing: permite medir cuánta precisión se recupera tras aplicar un ajuste LoRA de 50 pasos sobre un modelo comprimido.
- Benchmark de sparsity 2:4 y SVD de bajo rango: útil para validar implementaciones de compresión en entornos de investigación.
- Prototipado de sistemas de análisis de opinión en inglés con requisitos de huella de memoria estrictos, aceptando la pérdida de precisión frente al modelo base.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados):

| Modelo / Rango | Ratio físico | Params comprimidos | Zero-shot Acc | Healed Acc | Delta vs profesor (91,63 %) |
|---|---:|---:|---:|---:|---:|
| Profesor (bert-base-uncased SST-2) | 1,00x | 109.483.778 | — | 91,63 % | 0,00 % |
| k=256 | 1,63x | 67.016.450 (-38,8 %) | 59,52 % | 56,08 % | -35,55 % |
| k=128 (checkpoint publicado) | 2,39x | 45.782.786 (-58,2 %) | 52,41 % | 71,90 % | -19,73 % |
| k=64 | 3,11x | 35.165.954 (-67,9 %) | 51,38 % | 50,92 % | -40,71 % |
| k=32 | 3,67x | 29.857.538 (-72,7 %) | 50,11 % | 69,15 % | -22,48 % |

Evaluado sobre GLUE SST-2 validation split (872 muestras) en una RTX 3090. La métrica del model-index es accuracy = 71,90 (no verificada).

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 89,6 MB en disco; en memoria ocupa aproximadamente 180 MB en float32 (45,78 millones de parámetros). Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier modelo desde una GTX 1050 en adelante es suficiente.
- Cabe en GPU consumer: sí, en todas las GPU consumer actuales (RTX 3060, RTX 4090, etc.) y en CPU.
- Opciones de despliegue: el modelo se carga con `transformers` (`BertForSequenceClassification`) tras reconstruir la topología con `neuralops.core.compression_pipeline.compress_model`. No se mencionan exportaciones a ONNX, GGUF, vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Params | Contexto | SST-2 Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-comp-enlighten-compressor-sst2` (k=128) | 45,78 M | no disponible (base 512) | 71,90 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor SST-2) | 109,48 M | 512 | 91,63 % (declarado) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~66 M | 512 | no disponible en la información | Apache 2.0 | Hugging Face |

La comparativa se limita a los datos disponibles; no se han encontrado resultados de benchmarks de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de precisión severa: 71,90 % frente al 91,63 % del profesor (-19,73 puntos). No es adecuado para producción sin validación adicional.
- Riesgo de alucinación no aplica (clasificador), pero sí de clasificaciones erróneas en textos ambiguos o de dominio distinto a SST-2.
- Solo inglés; el vocabulario `bert-base-uncased` no cubre otros idiomas.
- La compresión con sparsity 2:4 y SVD de bajo rango puede degradar el rendimiento en tareas distintas a SST-2; no se han publicado evaluaciones fuera de ese dataset.
- El checkpoint requiere reconstruir la topología comprimida con la librería NeuralOps antes de cargar los pesos; no es un modelo `transformers` estándar.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).
- Licencia MIT: permite uso comercial, pero el modelo base `bert-base-uncased` está bajo Apache 2.0; conviene revisar la compatibilidad en despliegues comerciales.
- La evaluación se realizó sobre 872 muestras, lo que introduce incertidumbre estadística en las cifras reportadas.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-enlighten-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/enlighten_compressor.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
