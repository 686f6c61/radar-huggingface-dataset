# tahamajs/bert-comp-quarot-sst2

## Resumen

`bert-comp-quarot-sst2` es un checkpoint de `google-bert/bert-base-uncased` afinado para clasificación de sentimiento en GLUE SST-2 y posteriormente pasado por el motor de compresión `QuaRotCompressor` de la librería NeuralOps. Lo publica el usuario tahamajs como parte del "NeuralOps Compressed & LoRA-Healed Model Zoo", un banco de pruebas de técnicas de compresión (cuantización, low-rank, pruning) aplicadas a modelos base conocidos.

El modelo mantiene la arquitectura BERT-base original: transformer encoder de 12 capas, dimensión oculta 768 y 109.483.778 parámetros. La particularidad es que el checkpoint serializado incorpora los buffers de cuantización generados por QuaRot (rotación Walsh-Hadamard aleatorizada previa a la cuantización a 4 bits/FP8), aunque en el rank publicado (`k=32`) el ratio de compresión física declarado es 1.00x, es decir, no se eliminan parámetros.

Es relevante ahora como referencia reproducible de un pipeline de compresión con evaluación Pareto multi-rank y "healing" mediante LoRA: el autor documenta que en los ranks 128, 64 y 32 la precisión se mantiene idéntica al profesor (91,63% en SST-2 validation), y que el rank 256 provoca un fallo de ejecución. Sirve sobre todo para quien quiera inspeccionar el formato de artefactos de NeuralOps o reproducir el flujo de compresión, no como modelo de producción listo para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base), 12 capas, D=768 |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de BERT-base; no se explicita en la model card) |
| Tipos de cuantizacion | QuaRot (4-bit / FP8 con pre-rotación Walsh-Hadamard); buffers serializados en el checkpoint |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado) + `config.json`, `compression_summary.json`, assets de tokenizer BERT-base-uncased |
| Tarea | Clasificación de texto (sentimiento binario, SST-2) |
| Rank de compresión publicado | k=32 |
| Ratio de compresión física | 1.00x (-0.00% de reducción de parámetros) |
| LoRA healing aplicado | False en el checkpoint publicado |
| Tamaño del repo | 0.2 GB |
| Pesos (tamaño) | 208,9 MB |

## Arquitectura y entrenamiento

La base es `bert-base-uncased`, un transformer encoder bidireccional estándar de 12 capas y 768 dimensiones ocultas, preentrenado por Google con objetivos MLM y NSP sobre corpus en inglés. Sobre esa base se realizó un fine-tuning supervisado para clasificación binaria de sentimiento en GLUE SST-2, dando lugar al modelo "profesor" con 91,63% de accuracy en el split de validación.

La capa NeuralOps aplica `QuaRotCompressor`, que implementa la técnica QuaRot: una rotación ortogonal (Walsh-Hadamard aleatorizada) sobre los pesos y activaciones antes de cuantizar a 4 bits o FP8, de modo que los outliers se distribuyen y la cuantización es más estable. En el rank `k=32` publicado, el checkpoint conserva los 109.483.778 parámetros (ratio 1.00x) e incorpora los buffers de cuantización y, si procede, adaptadores LoRA de recuperación. Según la model card, la evaluación multi-rank se hizo físicamente en una RTX 3090 (24 GB) sobre las 872 muestras del split de validación de SST-2, con una política de healing LoRA (`r=8`, 50 pasos, `lr=2e-4`, presupuesto de 45 s) que se activa cuando la compresión zero-shot degrada más de 2,0 puntos con ratio > 1,10x. En los ranks 128, 64 y 32 no fue necesaria (delta +0,00%), y el rank 256 falló en ejecución (`FAIL_CRASH`).

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en inglés sobre textos de hasta 512 tokens.
- Fine-tuning específico para GLUE SST-2; no se declaran capacidades de generación, razonamiento o código.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Multilingüe: no; solo inglés (`en`).
- Sin modo "thinking", visión ni audio.
- La model card menciona etiquetas think en el contexto de otros modelos del zoo, pero este checkpoint no las emplea.

## Casos de uso

- Análisis de sentimiento en reseñas de producto: clasificar opiniones de clientes en inglés en lotes de hasta 512 tokens, aprovechando el fine-tuning específico en SST-2 y la latencia baja de un BERT-base.
- Moderación de comentarios en foros anglófonos: filtrar mensajes con tono negativo agresivo como primera pasada antes de revisión humana, gracias al bajo coste de inferencia del modelo.
- Enrutado de tickets de soporte: etiquetar automáticamente tickets como "cliente satisfecho" o "cliente insatisfecho" para priorizar colas, usando el clasificador como componente de un pipeline mayor.
- Investigación en compresión de modelos: usar el checkpoint como referencia reproducible del flujo `QuaRotCompressor` de NeuralOps y comparar el efecto de distintos ranks (`k=256, 128, 64, 32`) sobre la precisión downstream.
- Benchmarking de tooling de cuantización: medir el impacto de QuaRot frente a otras técnicas (GPTQ, AWQ) sobre una tarea pequeña y bien definida como SST-2, con métricas públicas y verificables.
- Docencia y prototipado: ejemplo mínimo de fine-tuning + compresión + serialización con licencia MIT, útil para cursos o tutoriales sobre eficiencia de modelos.
- Validación de pipelines MLOps: comprobar que el proceso de reconstrucción (`compress_model` + `load_state_dict`) y la carga vía `load_surgeried_model` funcionan en un entorno dado antes de aplicarlo a modelos mayores.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| GLUE SST-2 (validation) | Accuracy | 91,63% |

Evaluación multi-rank reportada por el autor (RTX 3090, 872 muestras de validación):

| Rank (k) | Ratio fisico | Parametros comprimidos | Zero-shot Acc | Acc tras healing | Paridad vs profesor |
|:---:|:---:|---:|---:|---:|---:|
| 256 | — | — | FAIL_CRASH | — | — |
| 128 | 1.00x | 109.483.778 | 91,63% | 91,63% | +0,00% |
| 64 | 1.00x | 109.483.778 | 91,63% | 91,63% | +0,00% |
| 32 (publicado) | 1.00x | 109.483.778 | 91,63% | 91,63% | +0,00% |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5-1 GB en FP32 (208,9 MB de pesos más activaciones y overhead de framework); menos de 500 MB con cuantización a 8 bits o 4 bits.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el autor evaluó en una NVIDIA GeForce RTX 3090 (24 GB), aunque el modelo es sobredimensionado para ese hardware.
- Cabe holgadamente en GPU consumer: RTX 3060, RTX 4060, GTX 1660, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: el flujo oficial requiere `transformers` + `neuralops` (reconstrucción con `compress_model` y `load_state_dict`), o la API `load_surgeried_model` del hub de NeuralOps. Al ser un state dict en `pytorch_model.bin` con buffers de cuantización propios, no es directamente compatible con llama.cpp, Ollama o vLLM sin conversión previa.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño (BERT-base) se espera un throughput alto en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-quarot-sst2` | 109,5 M | 512 | 91,63% | MIT | Hugging Face (requiere NeuralOps) |
| `google-bert/bert-base-uncased` (fine-tuned SST-2) | 109,5 M | 512 | ~92-93% (referencia habitual) | Apache 2.0 | Hugging Face, transformers |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,9 M | 512 | ~91% (referencia habitual) | Apache 2.0 | Hugging Face, transformers |
| `roberta-base` (fine-tuned SST-2) | 124,6 M | 512 | ~94-95% (referencia habitual) | MIT | Hugging Face, transformers |

Nota: las cifras de los modelos comparables son referencias habituales de la literatura y no se han medido en esta ficha; el único dato verificado por el autor es el 91,63% del modelo descrito.

## Limitaciones y advertencias

- Solo clasifica sentimiento binario en inglés; no es un modelo generativo ni un asistente conversacional.
- El checkpoint publicado tiene ratio de compresión 1.00x: no aporta ahorro real de memoria ni de parámetros frente al BERT-base original, pese a la etiqueta de "compressed".
- El rank 256 falla en ejecución (`FAIL_CRASH`) según el propio autor; no usar ese valor en producción.
- Requiere la librería `neuralops` para reconstruir la topología antes de cargar el state dict; no funciona con un `from_pretrained` estándar de `transformers`.
- Riesgo de alucinación no aplica en sentido estricto (es un clasificador), pero sí de clasificaciones erróneas en textos con sarcasmo, negaciones complejas o dominio muy alejado de SST-2.
- Sesgos heredados de `bert-base-uncased` y del corpus SST-2 (reseñas de películas): puede rendir peor en otros dominios (redes sociales, soporte técnico, texto formal).
- Licencia MIT permite uso comercial, pero conviene revisar la licencia de la librería NeuralOps y de los datos de entrenamiento (GLUE SST-2) por separado.
- Métricas declaradas por el autor y marcadas como `verified: false` en el `model-index`; no hay validación independiente.
- Repositorio con 102 descargas y 0 likes en el momento de la consulta: ecosistema pequeño, poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-quarot-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de QuaRotCompressor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/quantization/quarot.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE (SST-2): https://huggingface.co/datasets/nyu-mll/glue
