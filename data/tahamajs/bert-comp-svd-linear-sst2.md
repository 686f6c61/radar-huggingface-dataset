# tahamajs/bert-comp-svd-linear-sst2

## Resumen

`tahamajs/bert-comp-svd-linear-sst2` es un checkpoint de `google-bert/bert-base-uncased` afinado en GLUE SST-2 y posteriormente comprimido mediante la técnica `svd_linear` (`SVDLinearCompressor`) de la librería NeuralOps. El autor sustituye las capas Linear/Conv1D del transformer por capas de bajo rango obtenidas por descomposición en valores singulares, con rango seleccionado `k=128`, y aplica un proceso de "LoRA healing" (adaptadores LoRA de rango 8, 50 pasos, `lr=2e-4`) para recuperar parte de la precisión perdida tras la compresión física.

El resultado es un modelo de clasificación de sentimiento binario (0=negativo, 1=positivo) con 72.914.690 parámetros frente a los 109.483.778 del BERT-base original, lo que supone una reducción del 33,4 % y un ratio de compresión físico de 1,50x. El checkpoint serializado ocupa 139,5 MB y se distribuye bajo licencia MIT.

Su relevancia es metodológica más que de rendimiento: sirve como referencia reproducible de un pipeline de compresión de modelos con evaluación Pareto multi-rango (k=256, 128, 64, 32) sobre un split de validación de SST-2 de 872 muestras. La precisión final es de 73,51 %, frente al 91,63 % del profesor original, por lo que el modelo no es competitivo en calidad sino útil como caso de estudio de compresión agresiva con recuperación parcial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder, 12 capas, dimensión oculta 768) con capas Linear/Conv1D sustituidas por SVDLinearLayer de rango k=128 |
| Parametros totales | 72.914.690 (comprimido); 109.483.778 en el modelo base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no especificada en la model card; el modelo base BERT-base soporta 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), con `config.json`, `compression_summary.json` y assets del tokenizer `bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased` (12 capas, D=768, 109,48 M de parámetros) y aplica el compresor `svd_linear` de NeuralOps, que reemplaza cada capa Linear/Conv1D por una `SVDLinearLayer` de rango bajo. Con `k=128` se obtiene un ratio de compresión físico de 1,502x y una reducción de parámetros del 33,40 %. Tras la compresión en frío (zero-shot), la precisión en SST-2 cae al 59,17 %; el autor aplica entonces un "LoRA healing" con adaptadores de rango 8, 50 pasos de entrenamiento y `lr=2e-4` en un presupuesto de 45 segundos, lo que eleva la precisión al 73,51 %.

La evaluación se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de GLUE SST-2 (872 muestras). El autor documenta una tabla Pareto multi-rango: k=256 (85,89 M parámetros, 1,27x, 49,08 % tras healing), k=128 (72,91 M, 1,50x, 73,51 %), k=64 (66,43 M, 1,65x, 50,92 %) y k=32 (63,18 M, 1,73x, 50,92 %). El rango k=128 es el empaquetado en este repositorio. No se detallan en la model card los datos de entrenamiento del fine-tuning original de SST-2 ni el proceso de RLHF/DPO (no aplica a un clasificador BERT).

## Capacidades

- Clasificación de sentimiento binario en inglés (0=negativo, 1=positivo) sobre textos cortos tipo reseña.
- Inferencia sobre textos de hasta 512 tokens (límite del BERT-base subyacente; no confirmado explícitamente en la model card).
- Tokenización estándar `bert-base-uncased` (vocabulario original completo).
- No soporta tool calling, function calling, agentes, multi-step reasoning ni generación de texto: es un clasificador, no un modelo generativo.
- No dispone de modo thinking, visión, audio ni capacidades multimodales.
- Capacidad multilingüe: no; solo inglés.

## Casos de uso

- Clasificación de reseñas de producto en inglés como componente de un pipeline de análisis de opinión, aprovechando el tamaño reducido (139,5 MB) para despliegue en entornos con memoria limitada.
- Detección de polaridad en redes sociales o comentarios de usuarios en inglés, donde el coste computacional importa más que la precisión máxima.
- Filtrado previo en un sistema de moderación: usar el modelo como primera etapa para descartar o marcar contenido negativo antes de pasar a un modelo mayor.
- Benchmark de pipelines de compresión: servir como referencia reproducible para validar implementaciones de SVDLinearCompressor y LoRA healing en entornos de investigación.
- Despliegue en CPU o GPU de gama baja para tareas de clasificación en tiempo real con requisitos estrictos de latencia y memoria.
- Educación y experimentación: ejemplo didáctico de cómo la compresión SVD degrada la precisión y cómo el LoRA healing recupera parte del rendimiento, con telemetría completa en `compression_summary.json`.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre GLUE SST-2, split de validación (872 muestras), evaluados en RTX 3090:

| Modelo / Rango | Ratio compresión | Parámetros comprimidos | Zero-shot Acc | Healed Acc | Delta vs profesor (91,63 %) |
|---|---:|---:|---:|---:|---:|
| BERT-base profesor | 1,00x | 109.483.778 | 91,63 % | — | 0,00 % |
| k=256 | 1,27x | 85.890.818 (-21,5 %) | 69,27 % | 49,08 % | -42,55 % |
| k=128 (empaquetado) | 1,50x | 72.914.690 (-33,4 %) | 59,17 % | 73,51 % | -18,12 % |
| k=64 | 1,65x | 66.426.626 (-39,3 %) | 51,38 % | 50,92 % | -40,71 % |
| k=32 | 1,73x | 63.182.594 (-42,3 %) | 50,92 % | 50,92 % | -40,71 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 72,9 M de parámetros en fp32 el modelo ocupa aproximadamente 292 MB de pesos, y el repo serializado es de 139,5 MB (probablemente fp16 o similar).
- GPU recomendadas: el autor evaluó en NVIDIA GeForce RTX 3090 (24 GB), aunque el modelo cabe holgadamente en cualquier GPU consumer moderna (RTX 3060, RTX 4060, etc.) y en CPU.
- Cabe en consumer GPU: sí, en cualquier GPU con al menos ~1 GB de VRAM libre.
- Opciones de despliegue: el modelo requiere la librería NeuralOps para reconstruir la topología comprimida (`neuralops.core.compression_pipeline.compress_model` con `svd_linear` y `rank=128`) antes de cargar el `state_dict`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 Acc | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `tahamajs/bert-comp-svd-linear-sst2` | 72,9 M (comprimido) | no disponible (base 512) | 73,51 % (declarado) | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor) | 109,5 M | 512 | 91,63 % (declarado por el autor) | Apache 2.0 | Hugging Face |
| DistilBERT-base-uncased | ~66 M | 512 | no disponible en la información | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- Precisión muy inferior al profesor: 73,51 % frente a 91,63 % en SST-2, con un delta de -18,12 puntos porcentuales. No es apto para producción que exija alta calidad de clasificación.
- Los resultados son declarados por el autor y figuran como no verificados (`verified: false`).
- El modelo no es cargable con `transformers` de forma directa: requiere reconstruir la topología comprimida con NeuralOps (`compress_model` con `svd_linear` y `rank=128`) antes de aplicar `load_state_dict(..., strict=False)`. Esto introduce dependencia de una librería específica y riesgo de incompatibilidad con versiones.
- Solo inglés; no soporta otros idiomas.
- Riesgo de alucinación no aplica como tal (es un clasificador), pero sí de clasificaciones erróneas por la degradación de precisión.
- Sesgos heredados del BERT-base original y del dataset SST-2 (reseñas de películas), con posible mala generalización a otros dominios.
- Licencia MIT permite uso comercial, pero la dependencia de NeuralOps y la falta de validación en dominios distintos de SST-2 desaconsejan su uso en producción sin re-evaluación.
- No se documentan cuantizaciones soportadas ni formatos GGUF/ONNX, lo que limita opciones de despliegue en entornos no PyTorch.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tahamajs/bert-comp-svd-linear-sst2
- Librería NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del compresor SVD: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/svd_linear.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
