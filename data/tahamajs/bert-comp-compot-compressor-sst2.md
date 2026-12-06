# tahamajs/bert-comp-compot-compressor-sst2

## Resumen

`bert-comp-compot-compressor-sst2` es un checkpoint comprimido y "curado" con LoRA de `google-bert/bert-base-uncased`, ajustado para clasificación de sentimiento binaria en GLUE SST-2. Lo publica el usuario `tahamajs` como parte de la "NeuralOps Compressed & LoRA-Healed Model Zoo", un proyecto que empaqueta variantes comprimidas de modelos BERT con telemetría de evaluación reproducible. El modelo usa el compresor `compot_compressor` (familia `low_rank`) de la librería NeuralOps, aplicado en el rango de compresión Pareto `k=64`.

El interés del checkpoint es sobre todo metodológico: documenta un proceso de compresión física de parámetros (de 109,48 M a 41,06 M, una reducción del 62,5 % y un ratio de 2,67x) seguido de un "healing" con adaptadores LoRA de rango 8 para recuperar precisión tras la pérdida de rendimiento que introduce la compresión. El resultado final es un clasificador SST-2 con 76,15 % de accuracy en validación, frente al 91,63 % del profesor original, lo que sitúa la brecha en -15,48 puntos.

No es un modelo generativo ni un LLM: es un encoder BERT de 12 capas y dimensión oculta 768, con una única cabeza de clasificación binaria, vocabulario `bert-base-uncased` y licencia MIT. Su relevancia práctica es limitada fuera del estudio de técnicas de compresión, ya que el propio autor presenta la evaluación multi-rango (k=256, 128, 64, 32) con resultados irregulares que sugieren que el pipeline de healing no es estable entre rangos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (12 capas, D=768), cabeza de clasificación binaria |
| Parametros totales | 41.064.194 (checkpoint comprimido, k=64); modelo base original: 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de BERT-base; no se indica otro valor en la model card) |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en `pytorch_model.bin` sin cuantización declarada) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`); requiere reconstrucción de topología con NeuralOps y carga con `strict=False` |

## Arquitectura y entrenamiento

La arquitectura subyacente es BERT-base uncased: 12 capas de transformer encoder, 768 dimensiones ocultas y 109,48 M de parámetros en el modelo profesor. Sobre esa base se aplica el compresor `compot_compressor` de NeuralOps, de la familia `low_rank`, que factoriza los pesos en componentes de bajo rango. En el rango seleccionado `k=64`, el checkpoint resultante contiene 41,06 M de parámetros, lo que supone una reducción del 62,49 % y un ratio de compresión físico de 2,666x.

El entrenamiento consta de dos fases: primero una compresión física (zero-shot), que en k=64 degrada la accuracy SST-2 hasta el 50,92 % (equivalente a azar en clasificación binaria), y después un "healing" con LoRA de rango `r=8`, 50 pasos, tasa de aprendizaje `2e-4` y un presupuesto de 45 segundos, que eleva la accuracy al 76,15 %. El modelo se evaluó en la partición de validación de GLUE SST-2 (872 muestras) sobre una NVIDIA RTX 3090 de 24 GB. La model card no detalla la composición del dataset de entrenamiento más allá de GLUE SST-2 ni si hubo etapas adicionales de ajuste fino, RLHF o DPO (no aplicable en un clasificador de este tipo).

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en inglés, con salida de 2 logits.
- Inferencia sobre textos de hasta 512 tokens con el tokenizador `bert-base-uncased`.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión, audio ni generación de texto libre.
- Multilingüismo limitado al inglés; el vocabulario uncased no está adaptado a otros idiomas.
- Reconstrucción reproducible mediante la API de NeuralOps (`compress_model` + carga de `state_dict` con `strict=False`) o mediante `load_surgeried_model` del hub de NeuralOps.

## Casos de uso

- Análisis de sentimiento en reseñas de producto en inglés: el modelo clasifica cada reseña en positiva o negativa; su tamaño reducido (41 M de parámetros) permite desplegarlo en CPU con latencia baja para volúmenes moderados.
- Moderación de comentarios en foros angloparlantes: filtrado previo de tono negativo antes de pasar a un modelo mayor, usando el checkpoint como primera etapa de un pipeline en cascada.
- Clasificación de tickets de soporte por tono: etiquetado automático de quejas frente a consultas neutras para priorizar colas de atención al cliente.
- Investigación sobre compresión de modelos: el checkpoint sirve como referencia reproducible para comparar el compresor `compot_compressor` frente a otras técnicas de poda o factorización de bajo rango, gracias a la telemetría incluida en `compression_summary.json`.
- Docencia y experimentación con LoRA: el par compresión + healing con `r=8` y 50 pasos es un caso de estudio compacto para explicar cómo se recupera precisión tras una pérdida severa de parámetros.
- Benchmarking de pipelines de despliegue: al ser un BERT-base comprimido, es útil para medir throughput y huella de memoria en entornos con recursos limitados (edge, contenedores pequeños) frente al profesor original.
- Pruebas de integración de la librería NeuralOps: validación de la API `load_surgeried_model` y del flujo de reconstrucción de topología en entornos de CI.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente; `verified: false` en el model-index).

| Modelo / variante | Ratio | Params | Zero-shot acc | Healed acc | Paridad vs profesor (91,63 %) |
|---|---:|---:|---:|---:|---:|
| Profesor BERT-base SST-2 | 1,00x | 109.483.778 | — | 91,63 % | — |
| k=256 | 1,21x | 90.609.410 | 83,14 % | 61,58 % (LoRA) | -30,05 % |
| k=128 | 1,90x | 57.579.266 | 53,90 % | 50,92 % (LoRA) | -40,71 % |
| k=64 (checkpoint publicado) | 2,67x | 41.064.194 | 50,92 % | 76,15 % (LoRA) | -15,48 % |
| k=32 | 2,83x | 38.704.898 | 50,92 % | 71,67 % (LoRA) | -19,96 % |

Evaluación sobre GLUE SST-2 validation (872 muestras), RTX 3090 24 GB. El autor no publica MMLU, HumanEval, GSM8K ni otros benchmarks; el modelo es un clasificador y no aplica.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 para el checkpoint comprimido de 41 M de parámetros (el profesor de 109 M ocupa aproximadamente 0,44 GB en fp32).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor usó una RTX 3090 para la evaluación, pero es sobredimensionada para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (GTX 1050 Ti en adelante) e incluso en CPU con latencias de decenas de milisegundos por batch pequeño.
- Opciones de despliegue: PyTorch nativo con `transformers` y la librería NeuralOps para reconstruir la topología; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Params | Contexto | SST-2 acc | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `tahamajs/bert-comp-compot-compressor-sst2` | 41,06 M (comprimido) | 512 | 76,15 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor SST-2) | 109,48 M | 512 | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,96 M | 512 | no disponible en la información | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 109,48 M | 512 | no disponible en la información | Apache 2.0 | Hugging Face |

La comparación con DistilBERT y con el BERT ajustado de TextAttack no puede completarse porque la información proporcionada no incluye sus métricas SST-2. El dato relevante es que el checkpoint comprimido queda 15,48 puntos por debajo del profesor, mientras que un DistilBERT estándar de tamaño similar suele mantener una paridad mucho mayor; conviene verificar esa comparación antes de elegir esta variante en producción.

## Limitaciones y advertencias

- Precisión muy inferior al profesor: 76,15 % frente a 91,63 % en SST-2, con una brecha de 15,48 puntos que en producción puede traducirse en errores de clasificación frecuentes.
- Resultados no verificados: el model-index marca la métrica como `verified: false`; no hay evaluación independiente.
- Inestabilidad del pipeline de healing: en k=256 y k=128 el healing LoRA empeora o no recupera la accuracy zero-shot (61,58 % y 50,92 % respectivamente), lo que sugiere que el proceso no es robusto entre rangos.
- Solo inglés: el tokenizador uncased y el entrenamiento en GLUE SST-2 limitan el uso a textos en inglés.
- Sin cuantización documentada: no se ofrecen versiones GGUF, ONNX ni cuantizadas, lo que complica el despliegue en entornos no PyTorch.
- Carga no estándar: requiere reconstruir la topología con NeuralOps y cargar el `state_dict` con `strict=False`; un `from_pretrained` directo de `transformers` no funcionará.
- Riesgo de alucinación no aplicable (es un clasificador), pero sí riesgo de sesgos heredados de BERT-base uncased y de SST-2 (reseñas de películas), que pueden no generalizar a otros dominios.
- Licencia MIT: permite uso comercial, pero el modelo base BERT tiene licencia Apache 2.0 y conviene revisar la compatibilidad y las atribuciones.
- Tamaño de repo de 0,1 GB y 97 descargas: ecosistema muy pequeño, sin garantías de mantenimiento ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-compot-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/compot_compressor.py
- Dataset GLUE: https://huggingface.co/datasets/nyu-mll/glue
