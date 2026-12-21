# tahamajs/bert-comp-compot-compressor-sst2

## Resumen

`bert-comp-compot-compressor-sst2` es un checkpoint de `google-bert/bert-base-uncased` fine-tuneado en GLUE SST-2 (clasificación de sentimiento binaria en inglés) y posteriormente comprimido con el motor `compot_compressor` de la librería NeuralOps, desarrollada por el autor `tahamajs`. El modelo aplica una compresión de bajo rango con rango `k=64` que reduce los parámetros de 109,48 M a 41,06 M (una reducción del 62,49 % y un ratio de compresión físico de 2,666x), seguida de un proceso de "LoRA healing" para recuperar parte de la precisión perdida por la compresión.

El interés de esta ficha es fundamentalmente metodológico: sirve como ejemplo reproducible de un pipeline de compresión de modelos transformer con evaluación multi-rango y telemetría asociada. No es un modelo de propósito general ni compite en capacidad con modelos generativos; es un clasificador binario de sentimiento con una precisión de validación en SST-2 del 76,15 %, muy por debajo del baseline del profesor (91,63 %).

La relevancia práctica radica en que demuestra el compromiso entre tamaño y precisión en un modelo BERT-Base estándar, empaquetado en un repositorio de 0,1 GB con pesos en `pytorch_model.bin` y artefactos de configuración y telemetría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder, 12 capas, dimensión oculta 768) con compresión de bajo rango `compot_compressor` |
| Parametros totales | 41.064.194 (comprimido, rango k=64); base original: 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (BERT-Base estándar: 512 tokens) |
| Tipos de cuantizacion | no disponible (compresión de bajo rango, no cuantización de precisión) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict de PyTorch serializado) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas con dimensión oculta 768 y 109.483.778 parámetros, fine-tuneado para clasificación binaria de sentimiento en GLUE SST-2. Sobre ese checkpoint se aplica el compresor `compot_compressor` (familia `low_rank`, implementado en `neuralops/compression/low_rank/compot_compressor.py`), que factoriza pesos en factores de bajo rango y reduce físicamente el número de parámetros.

La evaluación se realizó sobre el split de validación de GLUE SST-2 (872 muestras) en una NVIDIA GeForce RTX 3090 (24 GB). El autor reporta una evaluación multi-rango (k=256, 128, 64, 32). Cuando la compresión zero-shot degrada la precisión más de 2,0 puntos porcentuales con una reducción superior a 1,10x, NeuralOps aplica "LoRA healing" dirigido con r=8, 50 pasos, lr=2e-4 y un presupuesto de 45 segundos. El checkpoint empaquetado corresponde a k=64 con LoRA healing aplicado.

## Capacidades

- Clasificación binaria de sentimiento en inglés (0 = negativo, 1 = positivo) sobre texto corto tipo SST-2.
- Inferencia de un único paso con logits de dos clases; no genera texto.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de razonamiento multi-paso ni modo de pensamiento.
- No dispone de visión, audio ni otras modalidades.
- Capacidad multilingüe limitada al inglés (vocabulario `bert-base-uncased`).
- Sirve como referencia reproducible para pipelines de compresión de modelos y evaluación de compromisos rango/precisión.

## Casos de uso

- Clasificación de sentimiento en reseñas cortas en inglés: el modelo asigna una etiqueta binaria por secuencia; adecuado para lotes de frases cortas donde el presupuesto de memoria es reducido (41 M parámetros frente a 109 M del BERT-Base original).
- Componente de filtrado en pipelines de datos: preetiquetado rápido de grandes volúmenes de texto en inglés antes de un modelo mayor, aprovechando el menor coste de inferencia del checkpoint comprimido.
- Investigación en compresión de modelos: base reproducible para comparar el efecto de distintos rangos (k=256, 128, 64, 32) sobre la precisión en SST-2, con telemetría incluida en `compression_summary.json`.
- Docencia y experimentación en bajo rango: ejemplo práctico de factorización de pesos y LoRA healing sobre un transformer estándar, con código de reconstrucción publicado en la model card.
- Prototipado en entornos con VRAM limitada: el checkpoint de 78,4 MB de pesos permite cargar el modelo en GPUs de gama baja o incluso en CPU para pruebas de integración.
- Evaluación de pipelines NeuralOps: caso de uso interno para validar la API `load_surgeried_model` y el flujo `compress_model` de la librería NeuralOps.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| GLUE SST-2 (validación, 872 muestras) | Accuracy | 76,15 % |

Evaluación multi-rango reportada en la model card (RTX 3090, 24 GB):

| Rango (k) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy con LoRA healing | Delta vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,21x | 90.609.410 (-17,2 %) | 83,14 % | 61,58 % | -30,05 % |
| 128 | 1,90x | 57.579.266 (-47,4 %) | 53,90 % | 50,92 % | -40,71 % |
| 64 (checkpoint empaquetado) | 2,67x | 41.064.194 (-62,5 %) | 50,92 % | 76,15 % | -15,48 % |
| 32 | 2,83x | 38.704.898 (-64,6 %) | 50,92 % | 71,67 % | -19,96 % |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el checkpoint comprimido de 41 M parámetros (los pesos empaquetados ocupan 78,4 MB).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el autor evaluó en NVIDIA GeForce RTX 3090 (24 GB), aunque el modelo es sobradamente pequeño para GPUs de gama de entrada.
- Cabe en GPU de consumo: sí, en cualquier RTX o GTX moderna; también es viable en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: la carga requiere reconstruir la topología comprimida con `neuralops.core.compression_pipeline.compress_model` antes de cargar el state dict; la model card menciona además la API `neuralops.hub.load_surgeried_model`. No se documenta compatibilidad directa con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-compot-compressor-sst2` (k=64) | 41,06 M | no disponible (BERT-Base: 512) | 76,15 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor fine-tuneado en SST-2) | 109,48 M | 512 | 91,63 % (baseline del autor) | Apache 2.0 | Hugging Face |
| `tahamajs/bert-comp-compot-compressor-sst2` (k=32) | 38,70 M | no disponible | 71,67 % | MIT | No empaquetado en este repo |
| `tahamajs/bert-comp-compot-compressor-sst2` (k=256) | 90,61 M | no disponible | 61,58 % (con LoRA) | MIT | No empaquetado en este repo |

No se dispone de datos de otros modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- La precisión en SST-2 (76,15 %) está 15,48 puntos porcentuales por debajo del baseline del profesor (91,63 %); no es adecuado para producción sin validación adicional.
- El resultado de k=256 con LoRA healing (61,58 %) es inferior al de k=64 (76,15 %), lo que sugiere variabilidad en el proceso de healing y aconseja no extrapolar el comportamiento entre rangos.
- El modelo solo soporta inglés y está especializado en clasificación binaria de sentimiento; no generaliza a otras tareas.
- La carga no es directa con `AutoModelForSequenceClassification.from_pretrained`: requiere reconstruir la topología comprimida con NeuralOps y cargar el state dict con `strict=False`, lo que introduce riesgo de desajustes silenciosos.
- El resultado de benchmark está marcado como `verified: false` en el model-index; no ha sido verificado de forma independiente.
- La licencia MIT permite uso comercial, pero la dependencia de la librería NeuralOps y de su código de reconstrucción debe revisarse para cumplimiento en producción.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas en dominios distintos de SST-2.
- El repositorio tiene 45 descargas y 0 likes; el soporte de la comunidad y la madurez del ecosistema NeuralOps son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-compot-compressor-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/compot_compressor.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset: https://huggingface.co/datasets/nyu-mll/glue
