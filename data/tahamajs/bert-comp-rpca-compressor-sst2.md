# tahamajs/bert-comp-rpca-compressor-sst2

## Resumen

`tahamajs/bert-comp-rpca-compressor-sst2` es un checkpoint de clasificación de sentimiento en inglés obtenido comprimiendo físicamente `google-bert/bert-base-uncased` (109,5 M de parámetros, 12 capas, dimensión oculta 768) mediante el compresor `rpca_compressor` de la librería NeuralOps. El modelo está ajustado sobre GLUE SST-2 y serializado en el rango Pareto `k=128`, lo que reduce el recuento de parámetros a 45,8 M (un 58,2 % menos) con una ratio de compresión física de 2,39x.

La técnica empleada es Robust PCA: cada matriz de pesos se descompone como W = L + S, factorizando la componente de bajo rango L con una capa `SVDLinear`, y posteriormente se aplica un proceso de "LoRA healing" (adaptadores de rango r=8, 50 pasos, lr=2e-4, presupuesto de 45 s) para recuperar parte de la precisión perdida por la compresión. El resultado es un modelo de 87,5 MB de pesos que alcanza un 72,71 % de accuracy en la validación de SST-2, frente al 91,63 % del profesor original.

Es relevante como ejemplo reproducible de compresión estructurada con evaluación Pareto multi-rango (k=256, 128, 64, 32) y telemetría completa en `compression_summary.json`. No es un modelo de propósito general: es un clasificador binario de sentimiento en inglés, con 48 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (12 capas, D=768) con compresión RPCA de bajo rango y adaptadores LoRA de healing |
| Parametros totales | 45.792.002 (comprimido, k=128); profesor original: 109.483.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (herencia de bert-base-uncased) |
| Tipos de cuantizacion | No disponible; el checkpoint se distribuye en `pytorch_model.bin` (float, sin cuantizacion documentada) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), con `config.json` y `compression_summary.json`; tokenizer BERT-base-uncased estandar |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased` y se ajusta a la tarea de clasificación binaria de sentimiento sobre GLUE SST-2. Sobre ese profesor se aplica el compresor `rpca_compressor` (clase `RPCACompressor`, familia `low_rank`), registrado en `COMPRESSOR_REGISTRY` con las claves `rpca`, `rpca_factory` y `rpca_compressor_factory`. El compresor descompone cada matriz de pesos W = L + S mediante Robust PCA y factoriza la componente de bajo rango L con `SVDLinear`.

La evaluación se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de SST-2 (872 muestras). Cuando la compresión zero-shot degradaba la accuracy más de 2,0 puntos con una reducción superior a 1,10x, NeuralOps aplicaba LoRA healing con r=8, 50 pasos, lr=2e-4 y presupuesto de 45 s. El checkpoint publicado corresponde al rango k=128 con LoRA healing activado. Los artefactos incluyen el state dict completo con los factores de bajo rango y los adaptadores de LoRA ya integrados, además de `config.json` etiquetado con `compression_method: "rpca_compressor"` y `compression_rank: 128`.

## Capacidades

- Clasificación binaria de sentimiento en inglés (etiquetas 0 = negativo, 1 = positivo) sobre textos de tipo SST-2.
- Inferencia estándar de `BertForSequenceClassification` con `num_labels=2` una vez reconstruida la topología comprimida.
- Carga directa desde el Hub mediante `neuralops.hub.load_surgeried_model` o reconstrucción manual con `neuralops.core.compression_pipeline.compress_model`.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: es un clasificador de una sola tarea.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Análisis de sentimiento en reseñas de producto en inglés: el modelo clasifica cada reseña en positivo o negativo con un coste de inferencia bajo (45,8 M de parámetros), adecuado para procesar lotes grandes en CPU o GPU modesta.
- Monitorización de redes sociales en inglés: filtrado de menciones y comentarios para detectar quejas o satisfacción, con despliegue en un único contenedor y presupuesto de memoria reducido.
- Clasificación previa en pipelines de atención al cliente: etiquetado rápido de tickets o mensajes para enrutarlos a colas de queja o de satisfacción antes de un modelo mayor.
- Benchmark de técnicas de compresión: el checkpoint sirve como referencia reproducible para comparar `rpca_compressor` frente a otras técnicas de bajo rango o poda, gracias a `compression_summary.json` con los cuatro rangos evaluados.
- Docencia e investigación en eficiencia de modelos: ejemplo de compromiso precisión-compresión con datos completos (profesor 91,63 %, k=128 saneado 72,71 %), útil para estudiar el efecto del LoRA healing.
- Prototipado de clasificadores ligeros: base para fine-tuning adicional sobre dominios específicos en inglés cuando se necesita un modelo de menos de 100 MB y licencia MIT permisiva.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre GLUE SST-2, split de validación (872 muestras), evaluados en RTX 3090:

| Modelo / rango | Ratio fisico | Parametros comprimidos | Zero-Shot Acc | Acc con LoRA healing | Delta vs profesor (91,63 %) |
|---|---|---|---|---|---|
| Profesor `bert-base-uncased` SST-2 | 1,00x | 109.483.778 | 91,63 % | — | 0,00 % |
| k=256 | 1,63x | 67.034.882 (-38,8 %) | 59,75 % | 50,92 % | -40,71 % |
| k=128 (checkpoint publicado) | 2,39x | 45.792.002 (-58,2 %) | 52,87 % | 72,71 % | -18,92 % |
| k=64 | 3,11x | 35.170.562 (-67,9 %) | 51,38 % | 49,08 % | -42,55 % |
| k=32 | 3,67x | 29.859.842 (-72,7 %) | 49,43 % | 66,74 % | -24,89 % |

Métrica oficial declarada en el model-index: `accuracy = 72,71` en GLUE SST-2 validation, con `verified: false`.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en fp32 para el checkpoint comprimido (45,8 M de parámetros, ~183 MB de pesos en fp32; el repo ocupa 0,1 GB). En fp16 rondaría los ~92 MB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor evaluó en RTX 3090 (24 GB), pero el modelo cabe holgadamente en RTX 3060, RTX 4060, GTX 1660 o incluso en CPU.
- Cabe en GPU consumer: sí, en todas las gamas actuales; también en CPU con latencias de milisegundos por muestra.
- Opciones de despliegue: PyTorch + `transformers` con reconstrucción previa mediante NeuralOps (`compress_model` y `load_state_dict`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF ni safetensors, las rutas de despliegue estándar requieren el paso de reconstrucción de la topología comprimida.
- Latencia y throughput: no disponibles en la información proporcionada; el único dato de coste es el presupuesto de 45 s para el LoRA healing durante la evaluación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-rpca-compressor-sst2` (k=128) | 45,8 M | No disponible | 72,71 % | MIT | Hugging Face, requiere NeuralOps para reconstruir |
| `google-bert/bert-base-uncased` ajustado a SST-2 (profesor) | 109,5 M | 512 tokens (estándar BERT) | 91,63 % (declarado por el autor) | Apache 2.0 | Hugging Face, `transformers` estándar |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~66 M | 512 tokens (estándar DistilBERT) | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, `transformers` estándar |

La comparativa se limita a estos tres porque la información proporcionada solo documenta el profesor y el checkpoint comprimido; no se han encontrado en la búsqueda otros modelos comprimidos equivalentes de NeuralOps.

## Limitaciones y advertencias

- Pérdida de precisión notable: 72,71 % frente al 91,63 % del profesor, un delta de -18,92 puntos; no es apto para producción sin validación adicional en el dominio objetivo.
- El LoRA healing no es monótono con el rango: k=256 (50,92 %) y k=64 (49,08 %) rinden peor que k=128 (72,71 %) y k=32 (66,74 %), lo que sugiere inestabilidad del proceso de recuperación.
- Solo inglés y solo clasificación binaria de sentimiento; no generaliza a otras tareas sin fine-tuning.
- Riesgo de alucinación no aplica como tal (es un clasificador), pero sí de clasificaciones erróneas en textos ambiguos, sarcásticos o de dominio distinto a SST-2.
- Licencia MIT permisiva para uso comercial, pero el modelo base `bert-base-uncased` tiene licencia Apache 2.0; conviene revisar ambas.
- El checkpoint no se carga con `AutoModelForSequenceClassification.from_pretrained` directamente: exige reconstruir la topología con `compress_model` de NeuralOps y cargar el state dict con `strict=False`, lo que añade una dependencia de la librería y un riesgo de desajuste silencioso de pesos.
- El repositorio tiene 48 descargas y 0 likes, y la métrica está marcada como no verificada; el soporte de la comunidad es mínimo.
- No hay pesos en safetensors ni GGUF, lo que complica el despliegue con herramientas estándar de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-rpca-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/rpca_compressor.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
